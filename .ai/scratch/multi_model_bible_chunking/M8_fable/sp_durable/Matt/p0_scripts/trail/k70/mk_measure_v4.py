"""measure_lean.v4.py from measure_lean.v3.py: the lean record reader K70 (plan k70, viewer v5 on rows b8). Only the viewer and the plan change.
usage: mk_measure_v4.py V3 OUT (create-only)"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
def rep(old, new, n):
    global t; assert t.count(old) == n, (old[:60], t.count(old), n); t = t.replace(old, new)
rep("rc_view.v3.py", "rc_view.v5.py", t.count("rc_view.v3.py")); rep("lean_reading_plan.v3.json", "lean_reading_plan.k70.v1.json", 1)
rep('"""Measure one lean record reader (plan v3, lanes K50-K68; made by mk_lean_v3.py)', '"""v4 (mk_measure_v4.py): plan k70 and the viewer v5, lane K70. Measure one lean record reader (v3: plan v3, lanes K50-K68; made by mk_lean_v3.py)', 1)
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t); print("ok")
