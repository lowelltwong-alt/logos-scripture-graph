"""The v2 kit of the lean record readers, for plan v2 (K9-K49; the orchestrating session's answer (b), 2026-12-22), by exact replacements in the filed v1 kit:
p0_scripts/trail/dump_share.v2.py, p0_scripts/trail/measure_lean.v2.py, review/build_lean_launch.v2.py, review/BRIEF_LEAN.v2.template.md. Only the plan, the lanes and the tool names change.
usage: mk_lean_v2.py SP OUTDIR (create-only)"""
import sys
from pathlib import Path
SP, O = Path(sys.argv[1]), Path(sys.argv[2]); O.mkdir(exist_ok=True); M = SP / "Matt"
def port(src, dst, pairs):
    t = (M / src).read_text(encoding="utf-8")
    for old, new in pairs:
        assert t.count(old) == 1, (src, t.count(old), old[:70]); t = t.replace(old, new)
    (O / dst).open("x", encoding="utf-8", newline="\n").write(t)
V1, V2 = '"decision_trail/readers/lean_reading_plan.v1.json"', '"decision_trail/readers/lean_reading_plan.v2.json"'
port("p0_scripts/trail/dump_share.py", "dump_share.v2.py", [(V1, V2), ("usage: dump_share.py LANE", "usage: dump_share.v2.py LANE"),
     ('"""Save a lean', '"""v2 (mk_lean_v2.py): reads plan v2, lanes K9-K49 (the orchestrating session\'s answer (b)). Save a lean')])
port("p0_scripts/trail/measure_lean.py", "measure_lean.v2.py", [(V1, V2), ("(K6-K17)", "(plan v2, lanes K9-K49; made by mk_lean_v2.py)")])
port("review/BRIEF_LEAN.template.md", "BRIEF_LEAN.v2.template.md", [("trail\\dump_share.py {{LANE}}", "trail\\dump_share.v2.py {{LANE}}")])
port("review/build_lean_launch.py", "build_lean_launch.v2.py", [
     ('"""The lean record readers K6-K29 (made by mk_lean_kit2.py from build_k5_launch.py;', '"""The lean record readers K9-K49 of plan v2 (made by mk_lean_v2.py from build_lean_launch.py, itself made by mk_lean_kit2.py from build_k5_launch.py;'),
     ('choices=["K%d" % n for n in range(6, 30)]', 'choices=["K%d" % n for n in range(9, 50)]'),
     ('lean_reading_plan.v1.json', 'lean_reading_plan.v2.json'),
     ('("Matt/p0_scripts/trail/dump_share.py", ', '("Matt/p0_scripts/trail/dump_share.v2.py", '),
     ('(HERE / "BRIEF_LEAN.template.md")', '(HERE / "BRIEF_LEAN.v2.template.md")')])
print("ok")
