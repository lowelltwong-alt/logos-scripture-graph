"""gen_addendum_5.v2.py from the first draft: drops the two 'answered only by a pointer' notes (076, 141), which a search of every field of the entries showed false (076: the Sonnet position folds
12:31-12:32 in and says what it loses on; 141: the story gives the Fable reader's answer to 21:33-21:46), and quotes that story sentence for 141. usage: fix_add5.py IN OUT"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
def rep(old, new):
    global t; assert t.count(old) == 1, old[:60]; t = t.replace(old, new)
rep('''EXTRA = {"141": " The rival 21:33-21:46 is answered in this entry only by a pointer to M8-Matt-140.", "076": " The rival with no break at 12:32/12:33 is answered in this entry only by a pointer to M8-Matt-075.",
         "171"''', '''EXTRA = {"171"''')
rep('''("positions[2].evidence", "Strongest rival: 21:33-21:46 (see M8-Matt-140)", "looks back.")],''', '''("positions[2].evidence", "Strongest rival: 21:33-21:46 (see M8-Matt-140)", "looks back."), ("story", "On the near seam the Fable reader had first read 21:33-21:46 as one", "another image, the stone.")],''')
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t); print("ok")
