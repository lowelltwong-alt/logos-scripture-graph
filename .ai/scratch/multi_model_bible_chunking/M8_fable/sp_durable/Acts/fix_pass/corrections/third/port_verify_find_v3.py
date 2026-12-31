"""Makes verify_find_acts_v3.py from version 2: a variable's name is matched whole ($S no longer matches the start of $SP). Usage: port_v3.py V2 OUT"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
def once(a, b, n):
    global t
    if t.count(a) != n: sys.exit("REFUSED: %r stands %d times" % (a, t.count(a)))
    t = t.replace(a, b)
once(r'''\$\{?%s\}?[\"']?''', r'''\$\{?%s(?!\w)\}?[\"']?''', 2)
once("are listed under `to_judge`.\n", "are listed under `to_judge`.\nVersion 3: version 2 took $SP for the variable $S when both were set, and so counted the lines S=\"$SP/...show_decision.py\" and I=\"$SP/...\" of run FT2 as two more runs (6 where 4 were run). A variable's name is now matched whole.\n", 1)
Path(sys.argv[2]).write_text(t, encoding="utf-8", newline="\n"); print("ok")
