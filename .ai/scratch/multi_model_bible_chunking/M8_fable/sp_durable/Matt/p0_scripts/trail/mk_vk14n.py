"""v_k14 fourteenth step. P18: the judge's own first division joins its position and its fact where it was asked about a place beside or next to this passage, as P15 did where it was asked about the passage itself. Reader K58 (127) found the judge's own first division of 19:27-20:16 left out.
usage: mk_vk14n.py V_K14M OUT (create-only)"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
def rep(old, new, n):
    global t; assert t.count(old) == n, (old[:70], t.count(old)); t = t.replace(old, new)
rep('Against it: %s What would change it: %s" % (', 'Against it: %s Its own first division: %s What would change it: %s" % (', 2)
rep('q["against"], q["would_change"])}', 'q["against"], q["own_first"], q["would_change"])}', 2)
rep('"evidence": q["why"] + " Against it: " + q["against"]})', '"evidence": q["why"] + " Against it: " + q["against"] + " Its own first division: " + q["own_first"]})  # P18', t.count('"evidence": q["why"] + " Against it: " + q["against"]})'))
rep('mk_vk14l.py, mk_vk14m.py): P1-P17', 'mk_vk14l.py, mk_vk14m.py, mk_vk14n.py): P1-P18', 1)
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t); print("ok; positions changed:", t.count("# P18"))
