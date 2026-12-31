"""Where the record-check packet's characters go (counts only). usage: rcpk_measure.py DIR"""
import collections, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); C = collections.Counter(); d = Path(sys.argv[1])
for f in sorted(d.glob("Q*.md")):
    kind = "reasons" if f.name.endswith("_reasons.md") else "records" if f.name.endswith("_records.md") else f.name
    for l in f.read_text(encoding="utf-8").split("\n"):
        n = len(l) + 1
        if kind == "reasons": C["reasons: verse lines" if re.match(r"(RP|SBL|WEB): |\*\*\d", l) else "reasons: row reasons"] += n
        elif kind == "records":
            k = "own review row" if ", its own review row: " in l else "confirm rows" if l.startswith("- The confirm reader") else "positions" if l.startswith("  - the ") else "judge" if l.startswith("The judge") else "marks table" if l.startswith("|") else "entry fields" if l.startswith("- ") else "other (story, headings)"
            C["records: " + k] += n
        else: C[kind] += n
for k, v in sorted(C.items(), key=lambda x: -x[1]): print("%-34s %9d" % (k, v))
print("total", sum(C.values()))
