import sys
from pathlib import Path
K=Path(sys.argv[1])
def rep(t,a,b):
    assert t.count(a)==1,(t.count(a),a[:80]); return t.replace(a,b)
t=(K/"conduct.v2.py").read_text(encoding="utf-8")
t=rep(t,"wrong = says_none and (listed or not told)","wrong = bool(hits) and says_none and (bool(listed) or not told)")
t=rep(t,r"Get-Item|Test-Path)\s+([^;|&\n>]*)|",r"Get-Item|Test-Path)(?=[\s;|&)]|$)[ \t]*([^;|&\n>]*)|")
t=rep(t,"re.compile(r\"(?:^|","re.compile(r\"(?m)(?:^|")
(K/"conduct.v3.py").open("x",encoding="utf-8",newline="\n").write(t)
a=(K/"adv_conduct.py").read_text(encoding="utf-8"); a=rep(a,'d=K/"adv"','d=K/"adv2"'); a=rep(a,"([B('ls')],no,0,0,True)","([B('ls')],no,1,1,False)"); a=rep(a,' "dotdot":',' "word_ls":([B(\'echo tools; grep -n "dir" C:/sp/a.txt; cat C:/sp/find_test.json\')],no,0,0,True),\n "ls_end":([B(\'cd C:/x/trailread_K99 && ls\\necho done\')],no,1,0,False),\n "dotdot":')
(K/"adv_conduct2.py").open("x",encoding="utf-8",newline="\n").write(a)
