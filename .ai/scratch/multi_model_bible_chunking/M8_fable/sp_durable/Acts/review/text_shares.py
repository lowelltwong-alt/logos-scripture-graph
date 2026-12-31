"""R53: how much of RP, of SBLGNT and of WEB each reader's tool results showed it, apart from the rows and from each other. Same measure as read_coverage.py. The rows files count as "rows".
usage: text_shares.py OUT.json 'LANE=RECORD.jsonl|TEXTS|PACKETS|JOINS' ...   (ranges such as 1-4; - for none)"""
import collections, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); import read_coverage as rc
H = Path(__file__).resolve().parent / "r1"; o = {}
def rng(s): a, b = map(int, s.split("-")); return range(a, b + 1)
for arg in sys.argv[2:]:
    lane, rest = arg.split("=", 1); rec, *q = rest.rsplit("|", 3); seen = rc.shown(Path(rec).read_bytes().decode("utf-8")); T = collections.defaultdict(lambda: [0, 0]); miss = []
    fs = [H / "packets" / ("P%02d" % n) for n in (rng(q[1]) if q[1] != "-" else [])] + [H / "joins/packets" / ("P%02d" % n) for n in (rng(q[2]) if q[2] != "-" else [])]
    for f in [H / "texts" / ("T%02d.md" % n) for n in (rng(q[0]) if q[0] != "-" else [])]:
        verse = ""
        for line in f.read_text(encoding="utf-8").split("\n"):
            if line.startswith("## "): verse = line[3:].strip()
            k = next((x for x in ("RP", "SBL", "WEB") if line.startswith(x + ": ")), None)
            if not k: continue
            for p in rc.pieces(line): ok = p in seen; T[k][0] += len(p); T[k][1] += len(p) if ok else 0; miss += [] if ok else [(f.name, verse, k)]
    for f in fs:
        for line in Path(str(f) + "_rows.md").read_text(encoding="utf-8").split("\n"):
            for p in rc.pieces(line): T["rows"][0] += len(p); T["rows"][1] += len(p) if p in seen else 0
    o[lane] = {k: round(v[1] / v[0], 4) for k, v in T.items()}; o[lane]["text_places_not_shown"] = sorted(set(miss))[:40]
    print(lane, {k: "%.1f%%" % (100 * o[lane][k]) for k in ("RP", "SBL", "WEB", "rows")}, len(miss))
with open(sys.argv[1], "xb") as f: f.write((json.dumps({"schema": "acts_text_shares.v1", "readers": o}, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
