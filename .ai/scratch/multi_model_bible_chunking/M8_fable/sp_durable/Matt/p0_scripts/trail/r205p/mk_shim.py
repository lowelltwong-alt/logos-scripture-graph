"""Shim for replaying generator steps older than P16 (v_k13 and v_k14 steps 01-11) on today's story files, which cite source code 'Q' (P16's attached-item facts, added by
step 12). The copy maps a code its entry lacks to a placeholder fact, so a value that needs it differs from step 12 on and is credited to P16. Exact replacements, each must stand
once.  usage: mk_shim.py IN.py OUT.py (create-only)"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
for a, b in (('e["facts"][z]["file"]', 'e["facts"].get(z, {"file": ["<P16 fact %s>" % z], "at": "-"})["file"]'), ('e["facts"][z]["at"]', 'e["facts"].get(z, {"file": ["<P16 fact %s>" % z], "at": "-"})["at"]')):
    assert t.count(a) == 1, (a, t.count(a)); t = t.replace(a, b)
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t); print("ok")
