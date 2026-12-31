"""Three fixes after the second writing. usage: p3.py CHECK_STORIES MK_TRAIL_PACKETS GEN_DISPUTES"""
import sys
from pathlib import Path
def patch(f, old, new):
    p = Path(f); t = p.read_text(encoding="utf-8"); assert t.count(old) == 1, (f, old[:60]); p.write_bytes(t.replace(old, new).encode("utf-8"))
patch(sys.argv[1], "            hd = {x[0] for x in q}\n", "            hd = {x[0] for x in q}\n            if any(\"from the judge\" in (X[x].get(\"text\", \"\") if isinstance(X[x], dict) else str(X[x])) for x in q): hd |= {\"J\"}  # a question the judge itself sent on names it\n")
patch(sys.argv[2], """        if i == "N" and not new: s = s.split(" Reason: ")[0] + " Its reason and rival are the writer's, as under W."\n""", "")
patch(sys.argv[3], '''"" if w_ is None else ", filed under the %s passage" % w_''', '''"" if w_ is None else ", filed under %s passage" % ("another" if w_ == "another" else "the " + w_)''')
print("patched 3")
