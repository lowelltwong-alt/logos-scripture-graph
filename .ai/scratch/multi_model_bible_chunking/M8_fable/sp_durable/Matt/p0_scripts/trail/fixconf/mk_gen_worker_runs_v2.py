"""gen_worker_runs.v2.py from gen_worker_runs.py: one more role, the confirm lane FC of the changed parts of the record (execution ids matt_fixconf_*). Nothing else changes.
usage: mk_gen_worker_runs_v2.py IN OUT (create-only)"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
def rep(old, new):
    global t; assert t.count(old) == 1, (old[:60], t.count(old)); t = t.replace(old, new)
rep('(r"_find_", "find test"),', '(r"_find_", "find test"), (r"_fixconf_", "confirm reader (Sonnet) of the changed parts of the record, one sitting"),')
rep('"""Every worker run of Matthew,', '"""v2 (mk_gen_worker_runs_v2.py): adds the role of the confirm lane FC. Every worker run of Matthew,')
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t); print("ok")
