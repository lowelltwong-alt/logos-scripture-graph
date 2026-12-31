"""What the last reader was shown, from the harness record (R48, R53). Shares for the row and for each of the three texts.
Exit 1 if a share is under 99%. usage: measure_last.py RECORD.jsonl PACKET_DIR TODO.json REPORT.json"""
import json, re, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8"); sys.path[:0] = [str(Path(__file__).resolve().parent), "Luke/review"]
import read_coverage as rc  # noqa: E402
seen = rc.shown(Path(sys.argv[1]).read_text(encoding="utf-8")); D = Path(sys.argv[2]); T = json.loads(Path(sys.argv[3]).read_text(encoding="utf-8")); R = {}
for p in T["parts"]:
    S = {k: [0, 0] for k in ("RP", "SBL", "WEB", "row")}; miss = []
    for m, line in enumerate((D / p["file"]).read_text(encoding="utf-8").split("\n"), 1):
        g = next((k for k in ("RP", "SBL", "WEB") if line.startswith(k + ": ")), "row")
        for x in rc.pieces(line): ok = x in seen; S[g][0] += len(x); S[g][1] += len(x) if ok else 0; miss += [] if ok else [m]
    R["%02d" % p["part"]] = {"shares_shown": {g: round(v[1] / v[0], 4) for g, v in S.items() if v[0]}, "lines_not_shown": sorted(set(miss))[:20]}
low = min(s for x in R.values() for s in x["shares_shown"].values()); o = {"schema": "m8_luke_last_measured.v1", "sitting": T["sitting"], "parts": R, "least_share": low, "accepted": low >= 0.99, "limit": "It shows what was displayed, never whether it was weighed."}
with open(sys.argv[4], "xb") as h: h.write((json.dumps(o, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
print("accepted" if o["accepted"] else "REFUSED", "least share", low); sys.exit(0 if o["accepted"] else 1)
