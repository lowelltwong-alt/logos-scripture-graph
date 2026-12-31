"""review/BRIEF_FIND.v3.template.md and review/build_find_launch.v4.py for Matthew's second find test (R244 item 2: only the one older step sentence is removed). The new words are taken from Luke's
passing brief, not typed. usage: mk_find_v4.py SP OUTDIR (create-only)"""
import sys
from pathlib import Path
SP, O = Path(sys.argv[1]), Path(sys.argv[2]); O.mkdir(exist_ok=True); R = SP / "Matt/review"
luke = next(l for l in (SP / "Luke/review/BRIEF_FIND_FT5.md").read_text(encoding="utf-8").split("\n") if l.startswith("After that, count your steps."))
t = (R / "BRIEF_FIND.v2.template.md").read_text(encoding="utf-8"); mine = next(l for l in t.split("\n") if l.startswith("After that,")); old = "**every time you look something up, by this tool or in any other way, is one step.**"
assert t.count(mine) == 1 and mine.replace(old, "count your steps.") == luke, "more than that one sentence differs from Luke's brief"
(O / "BRIEF_FIND.v3.template.md").open("x", encoding="utf-8", newline="\n").write(t.replace(mine, luke))
b = (R / "build_find_launch.v3.py").read_text(encoding="utf-8")
for x, y in (('(HERE / "BRIEF_FIND.v2.template.md")', '(HERE / "BRIEF_FIND.v3.template.md")'), ("orchestrating session's sentence on what a step is.", "orchestrating session's sentence on what a step is. v4 (mk_find_v4.py): the v3 template, without the older sentence on steps (R244).")): assert b.count(x) == 1; b = b.replace(x, y)
(O / "build_find_launch.v4.py").open("x", encoding="utf-8", newline="\n").write(b); print("ok")
