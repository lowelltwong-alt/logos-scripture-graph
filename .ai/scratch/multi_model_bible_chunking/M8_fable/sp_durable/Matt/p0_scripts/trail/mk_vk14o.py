"""v_k14 fifteenth step. P19: items THIN-* (a record reader's grade of one passage's reasons) and WEBHEAD-01 (a class list) attach to entries only by their own decision_ids: their texts cite verses as evidence (word counts, paragraph marks), not as places asked about, and the text rule attached them to 71 other entries (MEASURED by q_added.py on facts k14o -> k14p).
usage: mk_vk14o.py V_K14N OUT (create-only)"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
def rep(old, new, n=1):
    global t; assert t.count(old) == n, (old[:70], t.count(old)); t = t.replace(old, new)
rep('        if d in x["decision_ids"] or set(x["decision_ids"]) & set(S) and', '        if d not in x["decision_ids"] and x["id"].startswith(("THIN-", "WEBHEAD-")): continue  # P19\n        if d in x["decision_ids"] or set(x["decision_ids"]) & set(S) and')
rep('mk_vk14m.py, mk_vk14n.py): P1-P18', 'mk_vk14m.py, mk_vk14n.py, mk_vk14o.py): P1-P19')
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t); print("ok")
