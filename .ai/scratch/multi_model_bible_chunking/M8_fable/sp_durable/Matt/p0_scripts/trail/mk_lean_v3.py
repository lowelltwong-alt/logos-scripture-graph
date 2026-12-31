"""The v3 kit of the lean record readers, for plan v3 (K50-K68; the orchestrating session's answer (a) of 2026-12-22, after plan v2's hard stop), by exact replacements in the filed v2 kit
and land_lean.py: dump_share.v3.py, measure_lean.v3.py, land_lean.v3.py, review/build_lean_launch.v3.py, review/BRIEF_LEAN.v3.template.md. Only the plan, the lanes and the tool names change.
usage: mk_lean_v3.py SP OUTDIR (create-only)"""
import sys
from pathlib import Path
SP, O = Path(sys.argv[1]), Path(sys.argv[2]); O.mkdir(exist_ok=True); M = SP / "Matt"
def port(src, dst, pairs):
    t = (M / src).read_text(encoding="utf-8")
    for old, new in pairs:
        assert t.count(old) == 1, (src, t.count(old), old[:70]); t = t.replace(old, new)
    (O / dst).open("x", encoding="utf-8", newline="\n").write(t)
V2, V3 = '"decision_trail/readers/lean_reading_plan.v2.json"', '"decision_trail/readers/lean_reading_plan.v3.json"'
port("p0_scripts/trail/dump_share.v2.py", "dump_share.v3.py", [(V2, V3), ("usage: dump_share.v2.py LANE", "usage: dump_share.v3.py LANE"),
     ('"""v2 (mk_lean_v2.py): reads plan v2, lanes K9-K49 (the orchestrating session\'s answer (b)).', '"""v3 (mk_lean_v3.py): reads plan v3, lanes K50-K68 (the orchestrating session\'s answer (a), after plan v2\'s hard stop).')])
port("p0_scripts/trail/measure_lean.v2.py", "measure_lean.v3.py", [(V2, V3), ("(plan v2, lanes K9-K49; made by mk_lean_v2.py)", "(plan v3, lanes K50-K68; made by mk_lean_v3.py)")])
port("p0_scripts/trail/land_lean.py", "land_lean.v3.py", [("lean record reader of plan v2", "lean record reader of plan v3 (land_lean.v3.py, made by mk_lean_v3.py)"),
     ('"Matt/p0_scripts/trail/measure_lean.v2.py"', '"Matt/p0_scripts/trail/measure_lean.v3.py"'), (", plan v2): ", ", plan v3): ")])
port("review/BRIEF_LEAN.v2.template.md", "BRIEF_LEAN.v3.template.md", [("trail\\dump_share.v2.py {{LANE}}", "trail\\dump_share.v3.py {{LANE}}")])
port("review/build_lean_launch.v2.py", "build_lean_launch.v3.py", [
     ('"""The lean record readers K9-K49 of plan v2 (made by mk_lean_v2.py from build_lean_launch.py,', '"""The lean record readers K50-K68 of plan v3 (made by mk_lean_v3.py from build_lean_launch.v2.py, which mk_lean_v2.py made from build_lean_launch.py,'),
     ('choices=["K%d" % n for n in range(9, 50)]', 'choices=["K%d" % n for n in range(50, 69)]'),
     ('lean_reading_plan.v2.json', 'lean_reading_plan.v3.json'),
     ('("Matt/p0_scripts/trail/dump_share.v2.py", ', '("Matt/p0_scripts/trail/dump_share.v3.py", '),
     ('(HERE / "BRIEF_LEAN.v2.template.md")', '(HERE / "BRIEF_LEAN.v3.template.md")')])
print("ok")
