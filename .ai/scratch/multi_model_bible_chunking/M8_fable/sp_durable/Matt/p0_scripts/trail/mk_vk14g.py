"""v_k14 seventh step, P2 widened: a confirm reader's doubt also joins the entry when it stands at the verse just before the passage, or when its own words name a verse of the passage (the generator's hits()).
Readers K58 and K64 found doubts at 19:30 (128), 26:21 (177) and 26:31 (180) left out. usage: mk_vk14g.py V_K14F OUT (create-only)"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
def rep(old, new):
    global t; assert t.count(old) == 1, old[:70]; t = t.replace(old, new)
rep('if k(a0) <= k(q_["at"]) <= k(b0) or q_["at"] == nxt[d]]; said_c =', 'if k(a0) <= k(q_["at"]) <= k(b0) or q_["at"] in (nxt[d], prev(a0) if a0 != "1:1" else None) or hits(q_["why"], a0, b0)]; said_c =')
rep('mk_vk14e.py, mk_vk14f.py): P1-P11', 'mk_vk14e.py, mk_vk14f.py, mk_vk14g.py): P1-P11, P2 widened')
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t); print("ok")
