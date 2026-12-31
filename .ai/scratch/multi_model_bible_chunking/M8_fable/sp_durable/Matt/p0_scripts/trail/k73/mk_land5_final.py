import sys
from pathlib import Path
K,S=Path(sys.argv[1]),Path(sys.argv[2])
def rep(t,a,b):
    assert t.count(a)==1,(t.count(a),a[:80]); return t.replace(a,b)
t=(S/"matt_w/save_final.py").read_text(encoding="utf-8")
t=rep(t,"from the harness output file.","from the harness output file (v2: the message of its last SubagentHandback call when it made one, else its last text).")
t=rep(t,"usage: save_final.py","usage: save_final.v2.py"); t=rep(t,"last = None\n","last, back = None, None\n")
t=rep(t,"            last = t\n","            last = t\n        for c in m[\"content\"]:\n            if c.get(\"type\") == \"tool_use\" and c.get(\"name\") == \"SubagentHandback\":\n                back = c[\"input\"][\"message\"]\nlast = back or last\nif not last:\n    raise SystemExit(\"REFUSED: no final message in the transcript\")\n")
(K/"save_final.v2.py").open("x",encoding="utf-8",newline="\n").write(t)
l=(K/"land_lean.v5.py").read_text(encoding="utf-8")
l=rep(l,'str(S / "matt_w/save_final.py")','str(SP / "Matt/p0_scripts/trail/save_final.v2.py")')
l=rep(l,'"""v5 (mk73a.py): also','"""v5 (mk73a.py, mk73c.py): takes the final message from the hand-back call (save_final.v2.py); also')
(K/"land_lean.v5r2.py").open("x",encoding="utf-8",newline="\n").write(l)
