"""v_k14 fifth step, P10: a confirm reader's note on an edge INSIDE the passage joins its evidence (only edges at the passage's first verse or the next passage's first verse were read). Reader K53 found 086's 'it wrote no note' false: C6/A34 edges[0] at 13:45 lies inside 13:44-13:46.
usage: mk_vk14e.py V_K14D OUT (create-only)"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
o = 'edge_c = [(p, x) for p, x in CA if x["at"] in (a0, nxt[d])]'; assert t.count(o) == 1
t = t.replace(o, 'edge_c = [(p, x) for p, x in CA if x["at"] in (a0, nxt[d]) or k(a0) < k(x["at"]) <= k(b0)]')
o = 'mk_vk14c.py, mk_vk14d.py): P1-P9'; assert t.count(o) == 1; t = t.replace(o, 'mk_vk14c.py, mk_vk14d.py, mk_vk14e.py): P1-P10')
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t); print("ok")
