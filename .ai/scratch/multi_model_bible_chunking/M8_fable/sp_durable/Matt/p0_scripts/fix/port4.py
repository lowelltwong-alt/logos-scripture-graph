"""Fourth step of the port: the confirm brief's facts for Matthew, and two more of Luke's tools. usage: port4.py SP KIT_DIR"""
import re, sys
from pathlib import Path
SP, K = Path(sys.argv[1]), Path(sys.argv[2]); p = K / "BRIEF_CONFIRM.template.md"; t = p.read_text(encoding="utf-8")
a, b = t.index("## LUKE'S FACTS YOU NEED"), t.index("4. A row's reasons argue from Matthew's own text.")
FACTS = '''## MATTHEW'S FACTS YOU NEED

1. RP (Robinson-Pierpont, Byzantine) is the primary Greek witness. SBLGNT is the second and must be disclosed where the two
   differ and the difference bears on an edge. Verse numbers follow the World English Bible. Paragraph marks of any
   edition inform and never decide. A sign in SBLGNT marks a place where editions vary, not a difference by itself.
2. SBLGNT does not print {{ABSENT}}. That alone is no reason for or against a seam. At 23:13 and 23:14 the numbers do not
   match the words: RP and the WEB have the woe about widows' houses at 23:13 and the woe about the shut kingdom at 23:14; SBLGNT
   prints only the second, under 23:13. The praise at the end of 6:13 stands in RP and the WEB and not in SBLGNT.
3. **The five closing sentences** (7:28-29, 11:1, 13:53, 19:1-2, 26:1-2), where the narrator says that Jesus finished these words.
   The strategy lets such a sentence end a row and never open one. At 7:28-29, 11:1 and 26:1-2 that rule has given way, and the
   sentence stands as a row of its own inside its speech's parent. At 13:53 and 19:1-2 {{FORMULA_REST}} Judge these edges by the text, as every other:
   neither the rule nor the exception is a reason by itself.
'''
t = t[:a] + FACTS + t[b:]
if re.search(r"\bLuke|LUKE", t): raise SystemExit("REFUSED: Luke is left")
p.write_bytes(t.encode("utf-8"))
for f in ("split_confirm_todo.py", "text_shares.py"):
    (K / f).write_bytes((SP / "Luke/review" / f).read_text(encoding="utf-8").replace("luke_text_shares", "matt_text_shares").encode("utf-8"))
f = K / "build_fix_confirm_launch.py"; s = f.read_text(encoding="utf-8"); x = 'fill = {"{{N_PARTS}}": str(len(T["parts"])),'; assert s.count(x) == 1
s = s.replace(x, 'fill = {"{{FORMULA_REST}}": a.formula_rest or sys.exit("REFUSED: say how 13:53 and 19:1-2 stand (--formula-rest)"), "{{N_PARTS}}": str(len(T["parts"])),'); y = 'ap.add_argument("--sitting", type=int);'; assert s.count(y) == 1; f.write_bytes(s.replace(y, y + ' ap.add_argument("--formula-rest");').encode("utf-8"))
print("ok", len(t))
