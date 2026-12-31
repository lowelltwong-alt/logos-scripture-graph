#!/usr/bin/env python3
"""Test of sweep.py --web: a query with an apostrophe, a curly quote or a dash must count the WEB verses that hold it.

The WEB text prints typographic marks (U+2019 and others). sweep.py folds the query with norm_english, so it must fold
the text the same way. Each case compares sweep.py's count with a count made here, independently, by replacing the
typographic marks in the text. A plain word is checked too, so the fold changes nothing it should not.
usage: python -B _test_sweep_web.py [SWEEP_PY]   (exit 0 = all cases pass; SWEEP_PY defaults to the sweep.py beside it)
"""
import json, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True
from rom_lib import load_verse_maps  # noqa: E402

FOLD = {"\u201c": '"', "\u201d": '"', "\u2018": "'", "\u2019": "'", "\u2014": "-", "\u2013": "-"}


def fold(s):
    for a, b in FOLD.items():
        s = s.replace(a, b)
    return " ".join(s.split()).lower()


def main():
    sweep = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "sweep.py"
    web, _ = load_verse_maps()
    typographic = sum(1 for d in web.values() if "\u2019" in d["clean"])
    ok = typographic > 0
    out = {"verses_with_U+2019": typographic, "cases": []}
    for q in ("God's", "God\u2019s", "don't", "law", "you in"):
        want = sum(1 for d in web.values() if fold(q) in fold(d["clean"]))
        r = subprocess.run([sys.executable, "-B", str(sweep), "--web", q], capture_output=True, text=True,
                           encoding="utf-8")
        got = json.loads(r.stdout)["count"] if r.returncode == 0 else None
        want_tok = sum(fold(d["clean"]).count(fold(q)) for d in web.values())
        r = subprocess.run([sys.executable, "-B", str(sweep), "--web", q, "--tokens"], capture_output=True, text=True,
                           encoding="utf-8")
        got_tok = json.loads(r.stdout).get("token_occurrences") if r.returncode == 0 else None
        out["cases"].append({"query": q, "want": want, "got": got, "want_tokens": want_tok, "got_tokens": got_tok})
        ok = ok and got == want and got_tok == want_tok
    ok = ok and out["cases"][0]["want"] > 0 and out["cases"][0]["got"] == out["cases"][1]["got"]
    out["result"] = "PASS" if ok else "FAIL"
    print(json.dumps(out, ensure_ascii=True))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
