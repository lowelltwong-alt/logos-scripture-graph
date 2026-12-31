"""check_r181_marks.v2.py from the first draft: claim (2) states the first round's WEB starts (26:36, 26:39, 26:40: checked complete within 26:36-26:41) and a new start at 26:42; it says nothing
of other starts in the second round, so those (26:43 in pmarks) are reported for information, not counted against it. usage: fix_r181.py IN OUT"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
def rep(old, new):
    global t; assert t.count(old) == 1, old[:60]; t = t.replace(old, new)
rep(''' (2) 'WEB paragraph starts 26:36, 26:39 and 26:40 in the first prayer round, and a new one at 26:42': those four in web_paragraph_starts, and the others of 26:36..26:46 not (mid-verse WEB marks reported).''',
    ''' (2) 'WEB paragraph starts 26:36, 26:39 and 26:40 in the first prayer round, and a new one at 26:42': within 26:36-26:41 the WEB starts are exactly 26:36, 26:39, 26:40, and 26:42 is one;
     other starts in 26:43-26:46 are reported for information (the claim says nothing of them); mid-verse WEB marks reported. (v2; the first draft counted 26:43 against the claim.)''')
rep('''"equals the four claimed": got == want,''', '''"first round 26:36-26:41 exactly 26:36, 26:39, 26:40": {n for n in got if n <= 41} == {36, 39, 40}, "26:42 a start": 42 in got, "other starts in 26:43-26:46 (information)": sorted("26:%d" % n for n in got if n > 42),''')
rep('''r2["equals the four claimed"]''', '''r2["first round 26:36-26:41 exactly 26:36, 26:39, 26:40"] and r2["26:42 a start"]''')
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t); print("ok")
