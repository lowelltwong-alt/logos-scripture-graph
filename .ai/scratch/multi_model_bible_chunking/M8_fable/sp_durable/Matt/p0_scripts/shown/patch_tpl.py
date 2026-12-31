"""The confirm brief, version for C5 and C6: the reader divides ALL its texts before it reads the plan's witness section or opens any rows. usage: patch_tpl.py OLD NEW"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
def r(a, b):
    global t
    if t.count(a) != 1: raise SystemExit("REFUSED: %d of %r" % (t.count(a), a[:80]))
    t = t.replace(a, b)
r('''evidence licenses a boundary. Then read §3 of `SP\\Matt\\book_strategy_Matt.md`, the witness rules, and no other part of it.

**Then work through your {{N_PARTS}} parts of the packet, {{FIRST}} to {{LAST}}, in order.** In every part the text comes first and our
rows come second. The steps for part {{FIRST}}, and the same for each part after it:

''', '''evidence licenses a boundary.

**Then divide all your texts, before anything else.** Your {{N_PARTS}} parts of the packet are {{FIRST}} to {{LAST}}. Steps 1 and 2 for part {{FIRST}}, and the same
for each part after it, in order:

''')
r("   once you have seen them, a judgement of your own is no longer possible.\n3. **Open the rows** with", '''   once you have seen them, a judgement of your own is no longer possible.

**Only when all {{N_PARTS}} divisions are saved**, read §3 of `SP\\Matt\\book_strategy_Matt.md`, the witness rules, and no other part of it: it says how our rows treat a few
of these places, so it comes after your own division. Then steps 3 to 5 for part {{FIRST}}, and the same for each part after it, in order:

3. **Open the rows** with''')
r('Only then open the text of the next part.', 'Only then open the rows of the next part.')
r('''At 23:13 and 23:14 the numbers do not
   match the words: RP and the WEB have the woe about widows' houses at 23:13 and the woe about the shut kingdom at 23:14; SBLGNT
   prints only the second, under 23:13. The praise''', '''At one place in chapter 23 the verse numbers of SBLGNT do not
   match its words; §3 of the plan, which you read after your own division, says where and how. The praise''')
r("(run `rules` once, first)", "(run `rules` once, before your first lookup)")
r("with `verse 5:12`, `word G3014` or `rules`", "with `verse C:V` (chapter and verse), `word G0000` (the word's number) or `rules`")
r("Judge every passage from its own words. Do it before", "In these files both Greek texts are set in small letters, and the WEB has an opening quotation mark only where a speech opens; neither says anything about the units. Judge every passage from its own words. Do it before")
r("the same\nfor each part after it, in order:\n", "the same\nfor each part after it, in order. Until all your divisions are saved, open neither the files that hold a whole edition (`Matt_rp.txt`, `Matt_sbl.txt`, `Matt_web_clean.txt`) nor the plan nor any rows, and look no word up.\n")
open(sys.argv[2], "xb").write(t.encode("utf-8"))
