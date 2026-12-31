"""rowfalse2.py : every 'false' finding whose text does NOT stand whole in the row, with the longest run of its words that does; and every row_statements_false entry of every report"""
import json,glob,os,sys,re
sys.stdout.reconfigure(encoding="utf-8"); Z=os.environ["Z"]
src=open(Z+"/rowfalse.py",encoding="utf-8").read().split("seen=set()")[0]; exec(src)
from difflib import SequenceMatcher
from collections import Counter
c=Counter(); n=0
for p in sorted(glob.glob("Acts/decision_trail/readers/*/record_check_*.json"))+sorted(glob.glob("Acts/decision_trail/readers/*/prose_check_*.json")):
    x=json.load(open(p,encoding="utf-8")); who=p.replace("\\","/").split("/")[-2]
    c[who]=len(x.get("row_statements_false") or [])
    for f in x.get("findings",[]):
        if f.get("kind")!="false": continue
        n+=1; r=rows[f["decision_id"]]; t=N(f["text"]).split(); best=(0,"")
        for q,s in leaves(r):
            w=N(s).split(); m=SequenceMatcher(None,t,w,autojunk=False).find_longest_match(0,len(t),0,len(w))
            if m.size>best[0]: best=(m.size,q+": "+" ".join(t[m.a:m.a+m.size]))
        if best[0]>=min(5,len(t)) and best[0]<len(t): print(who,f["id"],f["decision_id"][-3:],f["where"],"%d/%d"%(best[0],len(t)),best[1][:150],"|",f["text"][:150])
print("false findings",n,"| row_statements_false per report",dict(c),sum(c.values()))
