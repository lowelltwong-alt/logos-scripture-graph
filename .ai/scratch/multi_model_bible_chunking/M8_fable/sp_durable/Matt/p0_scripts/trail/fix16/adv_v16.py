"""adv_v16.py FIX16DIR STORIES : bad correction files must be refused by build_stories_c16 (with apply_corrections.v3); the good one must pass. Works in a fresh folder beside this script."""
import sys,json,copy,subprocess,tempfile
from pathlib import Path
X,TW=Path(sys.argv[1]),sys.argv[2]; good=json.load(open(X/"corrections.v16.json",encoding="utf-8")); D=Path(tempfile.mkdtemp(prefix="adv_",dir=X))
def case(name,f,ok=False):
    c=copy.deepcopy(good); f(c["corrections"]); p=D/(name+".json"); p.write_text(json.dumps(c,ensure_ascii=False),encoding="utf-8",newline="\n")
    return name,ok,subprocess.Popen([sys.executable,str(X/"build_stories_c16.py"),str(X/"apply_corrections.v3.py"),str(p),TW,str(D/(name+"_out"))],stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
own=lambda cs:next(c for c in cs if c.get("own_words")); then=lambda cs:next(c for c in cs if c.get("then"))
def s(k,v,w): return lambda cs:w(cs).__setitem__(k,v)
runs=[case("good",lambda cs:None,True),case("own_sources_changed",s("sources",["W"],own)),case("own_with_then",s("then",[{"new":"One more sentence.","sources":["W"]}],own)),
 case("then_without_sources",s("then",[{"new":"One more sentence.","sources":[]}],then)),case("old_not_there",s("old","No such sentence.",then)),
 case("unknown_field",s("field","ruling",then)),case("no_sources",s("sources",[],then)),
 case("same_twice",lambda cs:cs.append(copy.deepcopy(then(cs)))),
 case("two_kinds_one_story",lambda cs:cs.append({"decision":own(cs)["decision"],"field":"story","after_last":True,"new":"One more sentence.","sources":["W"],"reason":"x","finding":"x"}))]
bad=0
for n,ok,p in runs:
    o=p.communicate()[0].decode("utf-8","replace").strip().splitlines(); good_=(p.returncode==0)==ok; bad+=not good_
    print("as wanted" if good_ else "WRONG",n,"exit",p.returncode,(o[-1] if o else "")[:140])
print("failures",bad)
