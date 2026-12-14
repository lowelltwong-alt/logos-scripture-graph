import json,sys,os
W=os.path.dirname(os.path.abspath(__file__))
d=json.load(open(os.path.join(W,"copy.jsonl.validator_report.json"),encoding="utf-8"))
def walk(x,p=""):
    if isinstance(x,dict):
        if any(k in x for k in("flags","warns","worklist","problems","orphan_ref_warns","unmirrored")) :
            for k in ("flags","warns","worklist","problems","unmirrored","orphan_ref_warns"):
                v=x.get(k)
                if isinstance(v,list) and v:
                    print("##",p,k,len(v))
                    for i in v: print("  ",json.dumps(i,ensure_ascii=False)[:330])
                elif isinstance(v,dict) and v:
                    print("##",p,k); print("  ",json.dumps(v,ensure_ascii=False)[:1500])
        for k,v in x.items():
            if isinstance(v,dict): walk(v,p+"/"+k)
walk(d)
