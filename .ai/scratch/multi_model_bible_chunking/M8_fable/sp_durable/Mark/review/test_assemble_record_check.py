"""synthetic test of assemble_record_check.py on the real packet: all true, then one fault of each kind"""
import json,subprocess,sys,shutil,copy
from pathlib import Path
A,P,W=Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]); M="claude-sonnet-5-5"
def run(k,mut=None):
    T=json.loads((P/("todo_%s.json"%k)).read_text(encoding="utf-8")); O=W/k; shutil.rmtree(O,ignore_errors=True); O.mkdir(parents=True); J={}
    for p in T["parts"]:
        t=(P/p["files"][0]).read_text(encoding="utf-8"); r=(P/p["files"][1]).read_text(encoding="utf-8")
        J["G%02d"%p["part"]]={"part":p["part"],"reviewer_model":M,"grades":[{"decision_id":i,"grade":"real","why":"the words at both edges are named and the rival is beaten here","seam_words":["Robinson-Pierpont"],"finding":None} for i in p["ids"]]}
        J["E%02d"%p["part"]]={"part":p["part"],"reviewer_model":M,"records":[{"decision_id":i,"entry":"true","story":"true","statements_checked":3,"findings":[],"note":""} for i in p["ids"] if i not in p["no_entry"]],"findings":[],"row_statements_false":[],"boundary_wrong":[]}
    if T["last_part"]: J["L"]={"reviewer_model":M,"words":[{"n":i,"verdict":"true","why":"the row does not quote it"} for i in range(1,T["words"]+1)],"missing_from_list":[],"page_faults":[]}
    if T.get("others"): J["L"]={"reviewer_model":M,"others":[{"n":i,"verdict":"true","why":"the new wording agrees with the table"} for i in range(1,T["others"]+1)]}
    if mut: mut(J,T,P)
    for n,d in J.items(): (O/(n+".json")).write_text(json.dumps(d,ensure_ascii=False),encoding="utf-8")
    x=subprocess.run([sys.executable,"-B",str(A),"--todo",str(P/("todo_%s.json"%k)),"--packet",str(P),"--dir",str(O),"--attempt","mark_record_%s_a1"%k,"--out",str(O/"r.json")],capture_output=True,text=True,encoding="utf-8"); return x.returncode,(x.stdout+x.stderr).strip()[:230]
def story(P,T,i):
    r=(P/T["parts"][0]["files"][1]).read_text(encoding="utf-8"); b=r.split("## "+i+",")[1]; return b.split("### The story")[1].strip().split("\n")[0]
def one(J,T,P,grade=None,verd="false",old=None,where="story",text=None,fid=None):
    i=T["parts"][0]["ids"][0]; n="%02d"%T["parts"][0]["part"]; s=story(P,T,i)[:60]; f={"id":fid or T["reader"]+"-01","decision_id":i,"where":where,"kind":"thin" if grade else "false","text":s if text is None else text,"record":"the Sonnet reader's note","why":"the note says something else than that","fixes":[{"old":s if old is None else old,"new":"other words"}]}
    J["E"+n]["findings"]=[f]
    if grade: J["G"+n]["grades"][0].update(grade=grade,finding=f["id"])
    elif verd: J["E"+n]["records"][0]["story"]=verd
if len(sys.argv)>4 and sys.argv[4]=="--corrected":     # the packet of K3 and K4, who read the corrected record
    def oldword(J,T,P):
        i=T["parts"][0]["ids"][0]; r=(P/T["parts"][0]["files"][1]).read_text(encoding="utf-8").split("## "+i+",")[1]; w=r.split("### What was changed since")[1].split(", was: ")[1].split("\n")[0]; new=r.split("### What was changed since")[0]
        t=next(x for x in w.split(". ") if len(x)>20 and x not in new); one(J,T,P,text=t)
    C=[("all true K3",run("K3"),0,"pass"),("all true K4",run("K4"),0,"pass"),("a false story",run("K3",lambda J,T,P:one(J,T,P)),0,"fail"),("words of the old story quoted as if they stood now",run("K3",oldword),1,"word for word"),
       ("a correction answered false",run("K4",lambda J,T,P:J["L"]["others"][1].update(verdict="false")),0,"fail"),("one of the three corrections left out",run("K4",lambda J,T,P:J["L"]["others"].pop()),1,"others must hold"),
       ("a passage without an answer",run("K4",lambda J,T,P:J["E%02d"%T["parts"][0]["part"]]["records"].pop()),1,"not one for each")]
else: C=[("all true K1",run("K1"),0,"pass"),("all true K2",run("K2"),0,"pass"),("a false story",run("K1",lambda J,T,P:one(J,T,P)),0,"fail"),("a thin grade",run("K1",lambda J,T,P:one(J,T,P,grade="thin",where="reasons",old="")),0,"fail"),
 ("old not in the story",run("K1",lambda J,T,P:one(J,T,P,old="words that stand nowhere")),1,"old does not"),("text not in the record",run("K1",lambda J,T,P:one(J,T,P,text="words that stand nowhere")),1,"word for word"),("a finding but the story is true",run("K1",lambda J,T,P:one(J,T,P,verd=None)),1,"but it has 1"),
 ("a thin grade with no finding",run("K1",lambda J,T,P:J["G01"]["grades"][0].update(grade="thin")),1,"needs a finding"),("a wrong id",run("K1",lambda J,T,P:one(J,T,P,fid="K2-01")),1,"the id must be"),("a missing passage",run("K1",lambda J,T,P:J["G01"]["grades"].pop()),1,"one for each"),
 ("a missing word",run("K2",lambda J,T,P:J["L"]["words"].pop()),1,"words must hold"),("seam words not printed",run("K1",lambda J,T,P:J["G01"]["grades"][0].update(seam_words=["xyzzy"])),1,"seam words"),("a missing file",run("K2",lambda J,T,P:J.pop("L")),1,"is missing")]
for n,(rc,o),w,s in C: print("ok  " if rc==w and s in o else "BAD ",n,"|",rc,o[:150].replace("\n"," / ") if not (rc==w and s in o) else "")
print(sum(rc==w and s in o for _,(rc,o),w,s in C),"of",len(C))
