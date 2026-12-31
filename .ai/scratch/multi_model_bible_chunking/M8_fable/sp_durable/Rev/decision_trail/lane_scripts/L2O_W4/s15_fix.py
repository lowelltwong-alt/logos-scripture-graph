p='C:/Users/lowel/AppData/Local/Temp/claude/s/436798171448/scratchpad/rev_r/lane_L2O_W4/work/s10_build.py'
s=open(p,encoding='utf-8').read()
a="    nxt = (b[0], b[1] + 1)"
assert s.count(a)==1
s=s.replace(a,"    two = two.replace(\"stand at no verse, and SBLGNT\\'s wording is disclosed at each (s06_an.py)\", 'stand at no verse of the row (s06_an.py).')\n"+a)
open(p,'wb').write(s.encode('utf-8'))
