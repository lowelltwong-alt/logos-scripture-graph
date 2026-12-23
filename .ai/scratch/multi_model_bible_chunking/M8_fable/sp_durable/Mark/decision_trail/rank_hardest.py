"""the index's own order of difficulty for Mark's rows, with draft files laid over. usage: rank.py CHECKER QUESTIONS FINAL OUT"""
import importlib.util,sys,json
from pathlib import Path
sys.dont_write_bytecode=True; ck=Path(sys.argv[1]).resolve(); sys.path.insert(0,str(ck.parent)); s=importlib.util.spec_from_file_location("cmt",ck); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); G=m.G
q=json.load(open(sys.argv[2],encoding="utf-8"))["questions"]; M8=Path("..").resolve(); tree=G.Tree(M8); tree.listing["Mark"]=[p for p in tree.files("Mark") if p!="sp_durable/Mark/disputes.json"]
oq=G.Readers.__init__
def init(self,*a,**k):
    oq(self,*a,**k)
    if not self.sent_key: self.questions(Path("draft_questions.json"),q,{})
G.Readers.__init__=init
bk=G.Book(tree,"Mark",final=sys.argv[3],lean=True); rows,_=bk.rows(); G.rank(bk,rows); rows=sorted(rows,key=G.hardest_first)
json.dump([r["decision_id"] for r in rows],open(sys.argv[4],"w",encoding="utf-8",newline="\n")); print([(r["span"],r["difficulty"].get("score")) for r in rows[:10]])
