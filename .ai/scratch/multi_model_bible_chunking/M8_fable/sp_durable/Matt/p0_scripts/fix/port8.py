"""Eighth step: the packet can hold rows back for a later sitting, and a note on a place stands only in the part that holds its row. usage: port8.py KIT_DIR"""
import sys
from pathlib import Path
p = Path(sys.argv[1]) / "mk_confirm_packet.py"; t = p.read_text(encoding="utf-8")
def one(a, b):
    global t
    if t.count(a) != 1: raise SystemExit("REFUSED: %d of %r" % (t.count(a), a[:70]))
    t = t.replace(a, b)
one('ap.add_argument("--rows-note", help="a file whose text stands at the head of every rows file");', 'ap.add_argument("--rows-note", help="JSON {row id: text}: the text stands at the head of the rows file that holds the row, and in no other"); ap.add_argument("--hold", default="", help="row ids kept for a later sitting, with a comma between them; their items are held too");')
one(' or k in rep["open_rows"]]\n', ' or k in rep["open_rows"]]\nH = {x for x in a.hold.split(",") if x}; heldi = [i["n"] for i in lst["items"] if set(i["rows"]) <= H]\nif H - set(A): sys.exit("REFUSED: --hold names rows that do not exist: %s" % sorted(H - set(A)))\nif any(set(i["rows"]) & H for i in lst["items"] if i["n"] not in heldi): sys.exit("REFUSED: an item names a held row and another")\nlst["items"] = [i for i in lst["items"] if i["n"] not in heldi]; full = [k for k in full if k not in H]\n')
one('ren = [k for k in rep["closer_needs"] if k not in full]', 'ren = [k for k in rep["closer_needs"] if k not in full and k not in H]')
one('note = Path(a.rows_note).read_text(encoding="utf-8").rstrip("\\n").split("\\n") + [""] if a.rows_note else []', 'NOTE = j(a.rows_note) if a.rows_note else {}')
one('""] + note + ["## Part 1.', '""] + [x for k in g if k in NOTE for x in ("**About row %s.** %s" % (k, NOTE[k]), "")] + ["## Part 1.')
one('"not_made": sorted(declined', '"held_back": {"rows": sorted(H), "items": heldi}, "not_made": sorted(declined')
p.write_bytes(t.encode("utf-8")); print("ok")
