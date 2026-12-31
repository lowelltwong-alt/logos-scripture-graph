"""Twelfth step: the hold rule looks at the rows of an item that still stand, and at the rows it made. usage: port12.py KIT_DIR"""
import sys
from pathlib import Path
p = Path(sys.argv[1]) / "mk_confirm_packet.py"; t = p.read_text(encoding="utf-8")
def one(a, b):
    global t
    if t.count(a) != 1: raise SystemExit("REFUSED: %d of %r" % (t.count(a), a[:70]))
    t = t.replace(a, b)
one('heldi = [i["n"] for i in lst["items"] if set(i["rows"]) <= H]', 'stand = lambda i: {k for k in i["rows"] + [q["decision_id"] for q in i.get("new_rows") or []] if k in A}; heldi = [i["n"] for i in lst["items"] if H and stand(i) <= H]')
one('if any(set(i["rows"]) & H for i in lst["items"]', 'if any(not stand(i) for i in lst["items"]): sys.exit("REFUSED: none of an item\'s rows stands")\nif any(stand(i) & H for i in lst["items"]')
p.write_bytes(t.encode("utf-8")); print("ok")
