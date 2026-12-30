import json,sys
p=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Luke\pmarks_Luke.json"
d=json.load(open(p,encoding='utf-8'))
def show(o,depth=0,maxd=2):
    if isinstance(o,dict):
        for k,v in list(o.items())[:12]:
            t=type(v).__name__
            print('  '*depth+k,t, (len(v) if hasattr(v,'__len__') else v) if t!='str' else v[:80])
            if depth<maxd and isinstance(v,(dict,)): show(v,depth+1,maxd)
show(d)
