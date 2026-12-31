"""review/BRIEF_LEAN.v4.template.md and review/build_lean_launch.v4.py (the orchestrating session's order of 2026-12-22, 04:4xZ, (b)): the v3 brief with one point added, which holds
its sentence byte for byte; the builder takes the v4 template and the lanes not yet launched (K53-K68 of plan v3). Plan, dump, measure and landing tools stay v3.
usage: mk_lean_v4.py SP OUTDIR (create-only)"""
import sys
from pathlib import Path
SP, O = Path(sys.argv[1]), Path(sys.argv[2]); O.mkdir(exist_ok=True); R = SP / "Matt/review"
SENT = "open every extra file you need for checks in one call, after reading your views"
t = (R / "BRIEF_LEAN.v3.template.md").read_text(encoding="utf-8"); a = "does not count as reading a part.\n"; assert t.count(a) == 1
(O / "BRIEF_LEAN.v4.template.md").open("x", encoding="utf-8", newline="\n").write(t.replace(a, a + "6. For checks beyond the viewer: " + SENT + ".\n"))
b = (R / "build_lean_launch.v3.py").read_text(encoding="utf-8")
for old, new in (('(HERE / "BRIEF_LEAN.v3.template.md")', '(HERE / "BRIEF_LEAN.v4.template.md")'), ('choices=["K%d" % n for n in range(50, 69)]', 'choices=["K%d" % n for n in range(53, 69)]'),
                 ('"""The lean record readers K50-K68 of plan v3 (made by mk_lean_v3.py', '"""The lean record readers K53-K68 of plan v3 with the v4 brief (made by mk_lean_v4.py from build_lean_launch.v3.py, which was made by mk_lean_v3.py')):
    assert b.count(old) == 1, old[:60]; b = b.replace(old, new)
(O / "build_lean_launch.v4.py").open("x", encoding="utf-8", newline="\n").write(b); print("ok")
