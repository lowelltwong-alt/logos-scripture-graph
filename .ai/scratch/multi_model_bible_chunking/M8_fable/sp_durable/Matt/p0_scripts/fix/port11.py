"""Eleventh step: a later packet goes on with the part numbers, so its answers can join the earlier ones. usage: port11.py KIT_DIR"""
import sys
from pathlib import Path
p = Path(sys.argv[1]) / "mk_confirm_packet.py"; t = p.read_text(encoding="utf-8")
def one(a, b, n=1):
    global t
    if t.count(a) != n: raise SystemExit("REFUSED: %d of %r" % (t.count(a), a[:70]))
    t = t.replace(a, b)
one('ap.add_argument("--rows-note"', 'ap.add_argument("--first-part", type=int, default=1, help="the number of the first part, for a packet that follows an earlier one"); ap.add_argument("--rows-note"')
one("PASS[len(PASS) + 1] = ", "PASS[len(PASS) + a.first_part] = "); one("for i, g in enumerate(G, 1):", "for i, g in enumerate(G, a.first_part):")
one('" %d of %d" % (i, len(G))', '" %d of %d" % (i, len(G) + a.first_part - 1)'); one("(table if i == len(G) else [])", "(table if i == len(G) + a.first_part - 1 else [])")
p.write_bytes(t.encode("utf-8")); print("ok")
