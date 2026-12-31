"""rc_view.v5.py from rc_view.v4.py: the record viewer reads the final rows b8 and the change list and log b1-b8 (b8 changed row 181's observed_substrate_signals only:
'the named garden' became 'the named place', fix item 148). Nothing else changes. usage: mk_rc_view_v5.py V4 OUT (create-only)"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
def rep(old, new):
    global t; assert t.count(old) == 1, (old[:60], t.count(old)); t = t.replace(old, new)
rep('R1 / "rows_fixed.b7.jsonl"', 'R1 / "rows_fixed.b8.jsonl"')
rep('R1 / "FIX_LIST.b1-b7.json"', 'R1 / "FIX_LIST.b1-b8.json"')
rep('R1 / "FIX_LOG.b1-b7.json"', 'R1 / "FIX_LOG.b1-b8.json"')
rep('"""v4 (mk_rc_view_v4.py): rows b7, change list and log b1-b7,', '"""v5 (mk_rc_view_v5.py): rows b8, change list and log b1-b8 (v4: b7),')
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t); print("ok")
