"""rc_view.v3.py, the lean viewer of the orchestrating session's ruling (option 2, 2026-12-22), made from rc_view.v2.py by exact replacements:
1. `reasons` leaves out ONLY the bookkeeping fields of the ruling: book, model_id, chunk_index*, review_status, language, parent_collection, writer_*, non_authorizing*, strong_or_hebrew_tags_used, wj_or*.
2. Every printed line longer than WRAP characters goes on in continuation lines that begin "    ... ", so no tool cuts it: nothing is dropped.
Everything else prints as in v2. usage: mk_rc_view_v3.py V2 OUT (create-only)"""
import sys
t = open(sys.argv[1], encoding="utf-8").read()
def rep(old, new):
    global t; assert t.count(old) == 1, (t.count(old), old[:60]); t = t.replace(old, new)
rep('usage: rc_view.py list', 'usage: rc_view.v3.py list')
rep('Use it before you accept or make any claim that something is absent."""',
    'Use it before you accept or make any claim that something is absent.\n'
    'v3 (the lean viewer, by the orchestrating session\'s ruling of 2026-12-22): `reasons` leaves out only the bookkeeping fields book, model_id, chunk_index*, review_status, language,\n'
    'parent_collection, writer_*, non_authorizing*, strong_or_hebrew_tags_used and wj_or*; and a line longer than %d characters goes on in lines that begin "    ... ", so that nothing is cut."""' % 1000)
rep('F = {"rows": R1 /', '''WRAP = 1000
class _Wrap:
    """Every line out whole: a long line goes on in continuation lines."""
    def __init__(s, o): s.o, s.buf = o, ""
    def write(s, x):
        s.buf += x; *done, s.buf = s.buf.split("\\n")
        for l in done: s.emit(l)
        return len(x)
    def emit(s, l):
        while len(l) > WRAP: s.o.write(l[:WRAP] + "\\n"); l = "    ... " + l[WRAP:]
        s.o.write(l + "\\n")
    def flush(s):
        if s.buf: s.emit(s.buf); s.buf = ""
        s.o.flush()
import atexit  # noqa: E402
sys.stdout = _Wrap(sys.stdout); atexit.register(sys.stdout.flush)
BOOKKEEPING = re.compile(r"(book|model_id|chunk_index\\w*|review_status|language|parent_collection|writer_\\w*|non_authorizing\\w*|strong_or_hebrew_tags_used|wj_or\\w*)")
F = {"rows": R1 /''')
rep('elif cmd == "reasons": show({f: v for f, v in r.items() if f not in ("decision_id",)})', 'elif cmd == "reasons": show({f: v for f, v in r.items() if f != "decision_id" and not BOOKKEEPING.fullmatch(f)})')
open(sys.argv[2], "x", encoding="utf-8", newline="\n").write(t); print("ok")
