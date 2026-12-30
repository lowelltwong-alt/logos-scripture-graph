"""What one reader of Luke's decision record was shown, from the harness record (R48, R53): each packet file alone, with the text lines, the rows' reasons and the records measured apart; and whether each part's grades were saved before its records were opened.
Exit 1 if a share is under 99% or the order was not kept. usage, from SP: measure_record.py RECORD.jsonl PACKET_DIR TODO.json REPORT.json"""
import json, re, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8"); sys.path[:0] = [str(Path(__file__).resolve().parent), "Luke/review"]
import read_coverage as rc, record_order as ro  # noqa: E402
raw = Path(sys.argv[1]).read_text(encoding="utf-8"); seen = rc.shown(raw); D = Path(sys.argv[2]); T = json.loads(Path(sys.argv[3]).read_text(encoding="utf-8")); R = {}; kind = lambda l: "Greek" if re.match(r"    (RP|SBL): ", l) else "WEB" if re.match(r"\d+:\d+( \(outside\))? WEB: ", l) else "reasons and records"  # noqa: E731
for f in T["files"]:
    S, miss = {}, []
    for m, line in enumerate((D / f).read_text(encoding="utf-8").split("\n"), 1):
        g = S.setdefault(kind(line), [0, 0])
        for x in rc.pieces(line): ok = x in seen; g[0] += len(x); g[1] += len(x) if ok else 0; miss += [] if ok else [m]
    R[f] = {"shares_shown": {k: round(v[1] / v[0], 4) for k, v in S.items() if v[0]}, "lines_not_shown": sorted(set(miss))[:20]}
low = min(s for x in R.values() for s in x["shares_shown"].values()); O = ro.judge(ro.calls(raw), T["parts"][0]["part"], T["parts"][-1]["part"]); first = all(x["grades_first"] for x in O); ok = low >= 0.99 and first
o = {"schema": "m8_luke_record_measured.v1", "reader": T["reader"], "files": R, "least_share": low, "order": O, "all_grades_before_the_records": first, "accepted": ok, "limit": "It shows what was displayed and in what order files were opened, never whether it was weighed. Q_marks.md and Q_sources.md, with the first lists, were open to the reader before the first part."}
with open(sys.argv[4], "xb") as h: h.write((json.dumps(o, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
print("accepted" if ok else "REFUSED", "least share", low, "grades first", first, {f: x for f, x in R.items() if min(x["shares_shown"].values()) < 0.99}); sys.exit(0 if ok else 1)
