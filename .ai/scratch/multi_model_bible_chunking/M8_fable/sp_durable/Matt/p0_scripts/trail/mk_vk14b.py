"""v_k14 second step, two more class changes (exact replacements, each must stand once):
 P7 an item settled in the fix pass is listed only for the passages in its own decision_ids (five entries listed a neighbour's settled item: 108, 109, 160, 162, 178).
 P8 a neighbour's item is filed under this passage's seam only where it names the next passage's first verse on its own, not as the first verse of a range that runs on (072 listed JUDGE-07 for '12:22-37').
usage: mk_vk14b.py V_K14 OUT (create-only)"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
def rep(old, new):
    global t; assert t.count(old) == 1, old[:70]; t = t.replace(old, new)
rep('qs = [x for x, w_ in qn.values() if str(x.get("status", "")).startswith("settled")]', 'qs = [x for x, w_ in qn.values() if str(x.get("status", "")).startswith("settled") and w_ is None]  # P7')
rep('re.search(r"(?<![\\d:])%s(?![\\d])" % re.escape(nxt[d]), tx)', 're.search(r"(?<![\\d:])%s(?![\\d]|-)" % re.escape(nxt[d]), tx)')
rep('"""v_k14 (mk_gen_disputes_vk14.py): P1-P6, see that script.', '"""v_k14 (mk_gen_disputes_vk14.py, mk_vk14b.py): P1-P8, see those scripts.')
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t); print("ok")
