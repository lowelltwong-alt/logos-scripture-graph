"""Third step of the port: Matthew's writer builder has other names than Luke's, and Matthew stands in OW-36's list. usage: port3.py KIT_DIR"""
import sys
from pathlib import Path
p = Path(sys.argv[1]) / "build_fix_confirm_launch.py"; t = p.read_text(encoding="utf-8")
E = [("w.PINS_BOOK", "w.PINS", 2), ('for g in ("OW-48", "OW-49")]', 'for g in ("OW-36", "OW-49")]', 1), ('    auth = lmc.authority_paragraph("Matt", w.M8, role=a.role, model=model)\n', '    lane = lmc.lane_sentence("Matt", a.role, model)\n', 1), ("w.MESSAGE.format(authority=auth, ", "w.MESSAGE.format(ledger=str(w.LEDGER), lane=lane, ", 1)]
for a, b, n in E:
    if t.count(a) != n: raise SystemExit("REFUSED: %d of %r" % (t.count(a), a[:60]))
    t = t.replace(a, b)
p.write_bytes(t.encode("utf-8")); print("ok")
