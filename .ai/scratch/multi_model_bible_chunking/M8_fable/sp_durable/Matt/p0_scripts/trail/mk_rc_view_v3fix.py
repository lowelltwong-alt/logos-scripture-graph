"""The guarded fix of p0_scripts/trail/rc_view.v3.py (the orchestrating session's answer (b), 2026-12-22): in the text part, when a decision's first or last verse is missing from an edition
(113: SBLGNT has no 17:21), take the edition's own verses inside the span and print "(not in <edition>: v)" under its heading, instead of failing. Any decision whose first and last
verses stand in every edition goes through the old code unchanged. Writes CANDIDATE (the file to install) and RUNCOPY (the same, with its root pinned to Matt, to run from scratch).
usage: mk_rc_view_v3fix.py VIEWER CANDIDATE RUNCOPY MATT_DIR (create-only)"""
import sys
from pathlib import Path
src, cand, run, matt = sys.argv[1:5]; t = Path(src).read_text(encoding="utf-8")
old = 'ids = [v for v, _ in V]; i, j = ids.index(s), ids.index(e); print("--", name)\n'
new = ('ids = [v for v, _ in V]; miss = [v for v in (s, e) if v not in ids]; ins = [n for n, v in enumerate(ids) if s <= v <= e]\n'
       '        i, j = (ids.index(s), ids.index(e)) if not miss else (ins[0], ins[-1]); print("--", name)\n'
       '        if miss: print("  (not in %s: %s)" % (name, ", ".join("%d:%d" % v for v in miss)))\n')
assert t.count(old) == 1; c = t.replace(old, new); Path(cand).open("x", encoding="utf-8", newline="\n").write(c)
rb = 'B = Path(__file__).resolve().parents[2];'; assert c.count(rb) == 1
Path(run).open("x", encoding="utf-8", newline="\n").write(c.replace(rb, 'B = Path(r"%s");' % matt)); print("ok")
