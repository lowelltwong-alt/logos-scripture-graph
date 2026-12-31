"""Every value of the record that names a record reader (K + digits), by field shape, and every asked_by whose reader is not the one its own finding text names."""
import json,re,sys
from collections import Counter,defaultdict
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
d=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")); shape=defaultdict(Counter); bad=[]; n=0
def walk(v,p):
    if isinstance(v,dict):
        if "asked_by" in v:
            a=set(re.findall(r"\bK\d+\b",str(v["asked_by"]))); t=" ".join(str(x) for k,x in v.items() if k!="asked_by"); b=set(re.findall(r"\bK\d+\b",t)); global n; n+=1
            if a and b and not a<=b or (a and not b): bad.append((p,sorted(a),sorted(b),v))
        for k,x in v.items(): walk(x,p+"/"+k)
    elif isinstance(v,list): [walk(x,p+"/%d"%i) for i,x in enumerate(v)]
    elif isinstance(v,str):
        for k in re.findall(r"\bK\d+\b",v): shape[re.sub(r"/\d+","/#",re.sub(r"M8-Matt-\d+","*",p))][k]+=1
for x in d["entries"]: walk(x,x["decision_id"])
for k in d:
    if k!="entries": walk(d[k],"TOP/"+k)
for s,c in shape.items(): print(s,dict(sorted(c.items(),key=lambda z:int(z[0][1:]))))
print("asked_by seen",n,"suspect",len(bad))
for p,a,b,v in bad: print(p,a,b,"|",str(v.get("asked_by"))[:80],"| item",v.get("item") or v.get("fix_item") or v.get("id"), "|", (str(v.get("what_was_wrong") or v))[:150])
