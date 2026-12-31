"""Step 5: (a) the packet maker finds open sentence ends with the continuation flag and the prose that names it taken away, as finalize_rows does, so
a flagged row is still shown to the readers; (b) mk_reader_words.py takes --sp, so it can be tried outside Matt/review."""
from pathlib import Path
H = Path(__file__).resolve().parent
def edit(name, pairs):
    p = H / name; t = p.read_text(encoding="utf-8")
    for old, new in pairs:
        if t.count(old) != 1: raise SystemExit("REFUSED: %s: %d of: %s" % (name, t.count(old), old[:90]))
        t = t.replace(old, new)
    p.write_bytes(t.encode("utf-8")); print("edited", name)
edit("mk_reader_packets.py", [
    ('ends = {o["span"] for o in lqc.check_rows("Matt", rows)["open_ends"]}',
     '# the checker drops a row that says it is a continuation; the readers must still see it (Matt 5:1-2), so the flag and the prose are taken away first\n'
     'ends = {o["span"] for o in lqc.check_rows("Matt", [dict({k: v for k, v in r.items() if k != "continuation"}, boundary_rationale="", device_notes="") for r in rows])["open_ends"]}'),
    ("  Pnn_rows.md  the part's rows, in order, every prose field whole. A row that ends on an open WEB sentence says so.",
     "  Pnn_rows.md  the part's rows, in order, every prose field whole. A row that ends on an open WEB sentence says so, flagged or not.")])
edit("mk_reader_words.py", [
    ('ap.add_argument("--out", required=True); a = ap.parse_args(); out = Path(a.out)', 'ap.add_argument("--out", required=True); ap.add_argument("--sp"); a = ap.parse_args(); out = Path(a.out)\nif a.sp: SP = Path(a.sp); TOOL = SP / "Luke/reader_extract/make_reader_extract.v2.py"'),
    ("usage: mk_reader_words.py --out DIR", "usage: mk_reader_words.py --out DIR [--sp SP]")])
