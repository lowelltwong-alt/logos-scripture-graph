"""rc_view.v4.py from rc_view.v3.py: the record viewer reads the final rows b7 and the change list and log b1-b7, every routed_items file (v1 and every addendum, by glob, newest last), and the newest greek_disagreements.v*.json. Nothing else changes.
usage: mk_rc_view_v4.py V3 OUT (create-only)"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
def rep(old, new):
    global t; assert t.count(old) == 1, (old[:60], t.count(old)); t = t.replace(old, new)
rep('R1 / "rows_fixed.b6.jsonl"', 'R1 / "rows_fixed.b7.jsonl"')
rep('R1 / "FIX_LIST.b1-b6.json"', 'R1 / "FIX_LIST.b1-b7.json"')
rep('R1 / "FIX_LOG.b1-b6.json"', 'R1 / "FIX_LOG.b1-b7.json"')
rep('"endreview": [B / "fable_end_review" / n for n in ("routed_items.v1.jsonl", "routed_items.addendum_1.jsonl", "routed_items.addendum_2.jsonl")], "words": T / "greek_disagreements.v2.json"}',
    '"endreview": [B / "fable_end_review" / "routed_items.v1.jsonl"] + sorted((B / "fable_end_review").glob("routed_items.addendum_*.jsonl"), key=lambda p: int(p.name.split("_")[-1].split(".")[0])), "words": max(T.glob("greek_disagreements.v*.json"), key=lambda p: int(p.name.split(".v")[1].split(".")[0]))}  # v4')
rep('"""Print the saved record of one Matthew decision,', '"""v4 (mk_rc_view_v4.py): rows b7, change list and log b1-b7, every routed_items addendum by glob, the newest greek_disagreements. Print the saved record of one Matthew decision,')
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t); print("ok")
