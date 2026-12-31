"""v_k14 third step: P7 narrowed. Only an item settled in the fix pass (a row's sentence, status settled_in_the_fix_pass) is kept to its own decision_ids; an item settled by the judge stays listed for the passages its words name (W0-F1 under 089 and 210).
usage: mk_vk14c.py V_K14B OUT (create-only)"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
o = 'startswith("settled") and w_ is None]  # P7'; assert t.count(o) == 1
t = t.replace(o, 'startswith("settled") and (w_ is None or not str(x.get("status", "")).startswith("settled_in_the_fix_pass"))]  # P7')
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t); print("ok")
