"""review/BRIEF_FIND.v2.template.md and review/build_find_launch.v3.py (the orchestrating session's order of 2026-12-22, 04:37Z, with show_decision v3.1): the sentence on what a step is,
byte for byte, right after the brief's own sentence on steps; the builder takes the v2 template (it pins show_decision.py and GLOSSARY.v1.md at build time, so it repins itself).
usage: mk_find_v3.py SP OUTDIR (create-only)"""
import sys
from pathlib import Path
SP, O = Path(sys.argv[1]), Path(sys.argv[2]); O.mkdir(exist_ok=True); R = SP / "Matt/review"
NEW = "A step is one run of the lookup script; reading or searching the file that run saved is part of that run. Opening the README or the glossary isn't a step."
t = (R / "BRIEF_FIND.template.md").read_text(encoding="utf-8"); a = "by this tool or in any other way, is one step.** "; assert t.count(a) == 1
(O / "BRIEF_FIND.v2.template.md").open("x", encoding="utf-8", newline="\n").write(t.replace(a, a + NEW + " "))
b = (R / "build_find_launch.v2.py").read_text(encoding="utf-8"); old = '(HERE / "BRIEF_FIND.template.md")'; assert b.count(old) == 1
c1 = " v2 (mk_find_v2.py): the glossary beside the lookup script is also given."; assert b.count(c1) == 1
b = b.replace(old, '(HERE / "BRIEF_FIND.v2.template.md")').replace(c1, c1 + " v3 (mk_find_v3.py): the v2 template, with the orchestrating session's sentence on what a step is.")
(O / "build_find_launch.v3.py").open("x", encoding="utf-8", newline="\n").write(b); print("ok")
