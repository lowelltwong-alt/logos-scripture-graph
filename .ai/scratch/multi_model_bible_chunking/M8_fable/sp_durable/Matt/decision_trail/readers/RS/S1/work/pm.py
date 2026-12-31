import json,sys,re
p=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Matt\pmarks_Matt.json"
d=json.load(open(p,encoding='utf-8'))
print(list(d.keys()))
for k in ['rp_paragraph_starts','rp_paragraph_midverse','web_paragraph_starts','web_paragraph_midverse']:
    v=d.get(k)
    print(k,type(v).__name__,len(v) if v is not None else None)
    if v is not None:
        items=list(v) if not isinstance(v,dict) else list(v.keys())
        print(items[:5])
