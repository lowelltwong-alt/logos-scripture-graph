"""Seventh step: the fix builder takes a later batch (--before, --attempt, --template), and an addendum has a shorter brief. usage: port7.py KIT_DIR"""
import sys
from pathlib import Path
K = Path(sys.argv[1])
def one(t, a, b, n=1):
    if t.count(a) != n: raise SystemExit("REFUSED: %d of %r" % (t.count(a), a[:70]))
    return t.replace(a, b)
p = K / "build_fix_confirm_launch.py"; s = p.read_text(encoding="utf-8")
s = one(s, 'ap.add_argument("--dry-run", action="store_true"); a = ap.parse_args()', 'ap.add_argument("--dry-run", action="store_true"); ap.add_argument("--attempt", type=int, default=1); ap.add_argument("--before"); ap.add_argument("--template"); a = ap.parse_args(); ROWS = a.before or globals()["ROWS"]')
s = one(s, 'att = "matt_%s%s_a1" % (a.role, C); tag = C if a.execution == 1 else C + "_e%d" % a.execution', 'att = "matt_%s%s_a%d" % (a.role, C, a.attempt); tag = C + ("" if a.attempt == 1 else "_a%d" % a.attempt) + ("" if a.execution == 1 else "_e%d" % a.execution)')
s = one(s, '"{{N_ROWS}}": str(n), ', '"{{N_ROWS}}": str(n), "{{BEFORE}}": win(ROWS), ')
s = one(s, 'body = (HERE / ("BRIEF_%s.template.md" % up)).read_text(encoding="utf-8")', 'body = (HERE / (a.template or "BRIEF_%s.template.md" % up)).read_text(encoding="utf-8")')
p.write_bytes(s.encode("utf-8"))
p = K / "BRIEF_FIX.template.md"; t = p.read_text(encoding="utf-8"); t = one(t, "SP\\Matt\\review\\r1\\reviewed_rows.jsonl", "{{BEFORE}}"); p.write_bytes(t.encode("utf-8"))
a, b = t.index("- **Rows you may not change:**"), t.index("- **What a row may say.**")
t = t[:a] + '''- **Rows you may not change:** 087, 088, 089, 120, 121 and 122. They wait for a decision. If a correction elsewhere makes one of
  them stale, say so in `stale_neighbours`.
- **This list is an addendum** to a pass that is done. No edge, id, type or grade changes here. Most items correct one sentence.
- **An item whose `finding` is "place"** is about a sentence that says where or how often words stand. Such a sentence must hold for the
  words in every grammatical form, or say plainly which form is counted. Look up each word by its dictionary number with
  the word lookup, read the verses it gives in both editions, and write only what you saw there. Keep the tier honest: name the tool
  that gives the places. If the argument of the row leaned on the short list, weigh it again and say what is left of it.
''' + t[b:]
t = one(t, "# FIX BRIEF: the one fix pass over Matthew's rows", "# FIX BRIEF: the addendum to the one fix pass over Matthew's rows")
(K / "BRIEF_FIX_ADD.template.md").write_bytes(t.encode("utf-8")); print("ok")
