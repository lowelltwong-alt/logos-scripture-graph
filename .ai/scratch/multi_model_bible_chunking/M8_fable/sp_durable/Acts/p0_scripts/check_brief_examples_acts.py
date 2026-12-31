"""Every example fact a writer brief states about Acts' own files, checked against those files (an example in a brief is a
claim; parent, 2026-12-21): paragraph marks (through check_mark_claims_acts), quotations with their references (through
check_all_quotes_acts), "G<n> occurs <k> times in RP's Acts", and the totals of marks. Exit 1 on any false one.
usage: check_brief_examples_acts.py [--lemmas FILE] BRIEF [BRIEF ...]   |   [--lemmas FILE] --selftest"""
import json, re, sys
from pathlib import Path
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import check_mark_claims_acts as M  # noqa: E402
import check_all_quotes_acts as Q  # noqa: E402
a = sys.argv[1:]
LEM = HERE.parent / "lexical/acts_lemmas.v1.jsonl"
if "--lemmas" in a:
    i = a.index("--lemmas"); LEM = Path(a[i + 1]); del a[i:i + 2]
CNT = {r["key"]: r["book_occurrences"]["rp"]["count"] for r in map(json.loads, LEM.read_text(encoding="utf-8").splitlines())}
TOT = {"RP start": len(M.P["rp_paragraph_starts"]), "RP mid": len(M.P["rp_paragraph_midverse"]), "WEB start": len(M.P["web_paragraph_starts"]), "WEB mid": len(M.P["web_paragraph_midverse"])}


def check(t):
    n, bad, t = 0, [], re.sub(r"[ \t]*\n[ \t]*(?=\S)", " ", t)
    for w, v, neg, ok, cl in M.claims(t):
        if not re.search("pilcrow|paragraph", cl, re.I):   # "marks" as a verb is no claim about a paragraph
            continue
        n += 1; bad += [] if ok else ["%s %s %s: %s" % (w, v, "said absent" if neg else "said present", cl[:120])]
    for kind, q, v, bound in Q.check(t):
        if kind == "greek" or bound:
            n += 1; bad += [] if v == "ok" else ["%s: %s" % (v, q[:60])]
    for m in re.finditer(r"(G\d{1,4}) occurs (\d+) times in RP's Acts", t):
        n += 1; bad += [] if CNT.get(m[1]) == int(m[2]) else [m[0] + " (file: %s)" % CNT.get(m[1])]
    for pat, k in ((r"RP pilcrows \((\d+) at a verse start", "RP start"), (r"RP pilcrows \(\d+ at a verse start, (\d+) mid-verse", "RP mid"), (r"WEB paragraph starts \((\d+), plus", "WEB start"),
                   (r"WEB paragraph starts \(\d+, plus (\d+)", "WEB mid")):
        for m in re.finditer(pat, t):
            n += 1; bad += [] if TOT[k] == int(m[1]) else ["%s (file: %d)" % (m[0], TOT[k])]
    return n, bad


def main():
    if "--selftest" in a:
        g = CNT["G1096"]
        good = "RP pilcrow 6:8 on Stephen. G1096 occurs %d times in RP's Acts. RP pilcrows (%d at a verse start, %d mid-verse), WEB paragraph starts (%d, plus %d" % (g, *TOT.values())
        cases = [(good, 0), (good.replace("6:8", "6:9"), 1), (good.replace(str(g) + " times", str(g + 1) + " times"), 1), (good.replace("(%d, plus" % TOT["WEB start"], "(%d, plus" % (TOT["WEB start"] + 1)), 1),
                 ("«ξξξ ἐποιησάμην» (rp:Acts.1.1)", 1), ("«ἐποιησάμην» (rp:Acts.1.1)", 0), ("«ἐποιησάμην» (rp:Acts.1.2)", 1)]
        bad = [(t[:60], check(t)) for t, k in cases if len(check(t)[1]) != k or not check(t)[0]]
        print("selftest", "FAIL" if bad else "PASS", bad); return bool(bad)
    rc = 0
    for f in a:
        n, bad = check(Path(f).read_text(encoding="utf-8")); rc |= bool(bad) or not n
        print(json.dumps({"file": Path(f).name, "examples": n, "false": bad}, ensure_ascii=False, indent=1))
    return rc


if __name__ == "__main__":
    sys.exit(main())
