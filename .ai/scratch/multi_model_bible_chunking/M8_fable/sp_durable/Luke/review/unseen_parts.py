"""Name the rows, fields and words of a packet file that a lane's tool results never showed. Companion of read_coverage.py (same measure). usage: unseen_parts.py RECORD.jsonl PACKET_FILE [--words]"""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); import read_coverage as rc
seen = rc.shown(Path(sys.argv[1]).read_bytes().decode("utf-8")); row = part = ""; tot = 0
for n, line in enumerate(Path(sys.argv[2]).read_text(encoding="utf-8").split("\n"), 1):
    m = re.match(r"## (M8-\w+-\d+\s+.*)", line); h = re.match(r"\*\*([^*]+)\*\*", line)
    if m: row, part = m.group(1), ""
    if h: part = h.group(1)
    q = rc.pieces(line); u = [i for i, p in enumerate(q) if p not in seen]
    if u:
        k = sum(len(q[i]) for i in u); tot += k; print("line %d | %s | %s | %d of %d pieces, %d characters" % (n, row, part, len(u), len(q), k))
        if "--words" in sys.argv: print("   ", " ".join(q[i] for i in u)[:1500])
print("characters not shown:", tot)
