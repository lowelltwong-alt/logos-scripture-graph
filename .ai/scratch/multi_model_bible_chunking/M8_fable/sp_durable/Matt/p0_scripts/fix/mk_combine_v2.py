"""combine_lists.v2.py from combine_lists.py: refuse a list that is already joined (its batch is "joined", or an item already carries 'from'). The first version numbers each
input as a batch by its place among the arguments and writes 'from' over any value there: given the joined b1-b7 list as list 1 for b1-b8, it labelled 147 items 'batch 1 item N'
(86 of 148 wrong, found 2026-12-22 by the rc_view v5 proof). usage: mk_combine_v2.py V1 OUT (create-only)"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
def rep(old, new):
    global t; assert t.count(old) == 1, (old[:60], t.count(old)); t = t.replace(old, new)
rep("""    L, G = j(sys.argv[k]), {x["n"]: x for x in j(sys.argv[k + 1])["items"]};""",
    """    L, G = j(sys.argv[k]), {x["n"]: x for x in j(sys.argv[k + 1])["items"]}
    if L.get("batch") == "joined" or any("from" in x for x in L["items"]): raise SystemExit("REFUSED: %s is already a joined list; give each batch's own list (v2)" % sys.argv[k])
   """)
rep('''"""Join the lists''', '''"""v2 (mk_combine_v2.py): refuses an already joined list as input. Join the lists''')
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t); print("ok")
