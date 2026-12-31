"""In-memory mutation run for Acts/tools/acts_lib.py (2026-12-09). Each mutant is the real source with one exact,
count-asserted change, compiled under the real file name (so its paths resolve to SP/Acts) and run in a fresh module
namespace. Nothing is written; the Acts/tools tree is fingerprinted before and after. A mutant is KILLED when the
selftest returns non-zero without crashing."""
import contextlib
import hashlib
import io
import json
import sys
import types
from pathlib import Path

LIB = Path(__file__).resolve().parents[1] / "tools" / "acts_lib.py"
SRC = LIB.read_text(encoding="utf-8")
MUTANTS = {
    "LAST_VERSE = count (the rom_lib line)":
        ("LAST_VERSE = {c: max(v for cc, v in WEB_VERSES if cc == c) for c in VERSE_COUNT}",
         "LAST_VERSE = dict(VERSE_COUNT)"),
    "range keeps WEB empty markers":
        ("out.extend((c, v) for v in range(lo, hi + 1) if (c, v) in WEB_VERSES)",
         "out.extend((c, v) for v in range(lo, hi + 1))"),
    "web_to_greek is identity in range":
        ("    return (ch, v) if (ch, v) in WEB_VERSES else None\n\n\ndef greek_to_web",
         "    return (ch, v) if 1 <= v <= LAST_VERSE.get(ch, 0) else None\n\n\ndef greek_to_web"),
    "greek_to_web maps 24:7":
        ("return (ch, v) if (ch, v) in RP_VERSES and (ch, v) in WEB_VERSES else None",
         "return (ch, v) if (ch, v) in RP_VERSES else None"),
    "sbl_ref ignores the renumbering":
        ("    if (ch, v) in SBL_RENUMBERED:\n        return SBL_RENUMBERED[(ch, v)]\n", ""),
    "load_web_clean keeps empty markers":
        ("            if (ch, int(n)) in WEB_EMPTY:\n                last = None\n                continue\n", ""),
    "WEB face includes RP 24:7":
        ('WEB_VERSES = frozenset(_read_tsv("Acts_rp.txt")) - RP_SEPARATE_ONLY',
         'WEB_VERSES = frozenset(_read_tsv("Acts_rp.txt"))'),
    "REF admits a prefixed token":
        (r'REF = re.compile(r"(?<![\w.])', r'REF = re.compile(r"(?<![.])'),
    # (a 'tally not checked' mutant was dropped 2026-12-09: replacing a data check by a tautology cannot fail on
    # correct data, so it tests no library code)
}


def fingerprint():
    return {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(LIB.parent.iterdir()) if p.is_file()}


def run(src):
    mod = types.ModuleType("acts_lib_mutant")
    mod.__file__ = str(LIB)
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            exec(compile(src, str(LIB), "exec"), mod.__dict__)
            rc = mod._selftest()
        return ("KILLED" if rc else "SURVIVED"), buf.getvalue().strip()[-200:]
    except Exception as e:  # noqa: BLE001
        return "CRASH", "%s: %s" % (type(e).__name__, str(e)[:160])


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    before = fingerprint()
    out = {"control": run(SRC)}
    for name, (a, b) in MUTANTS.items():
        assert SRC.count(a) == 1, name
        out[name] = run(SRC.replace(a, b))
    assert fingerprint() == before, "the tools tree changed"
    killed = sum(1 for k, v in out.items() if k != "control" and v[0] == "KILLED")
    print(json.dumps({"control": out["control"][0], "killed": killed, "of": len(MUTANTS),
                      "results": {k: v for k, v in out.items()}}, ensure_ascii=False, indent=1))
    return 0 if out["control"][0] == "SURVIVED" and killed == len(MUTANTS) else 1


if __name__ == "__main__":
    raise SystemExit(main())
