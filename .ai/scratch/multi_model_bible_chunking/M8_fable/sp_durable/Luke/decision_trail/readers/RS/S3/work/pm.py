import json,sys
p=json.load(open(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Luke\pmarks_Luke.json",encoding="utf-8"))
print(type(p), list(p.keys())[:20] if isinstance(p,dict) else len(p))
for k,v in (p.items() if isinstance(p,dict) else []):
    s=json.dumps(v,ensure_ascii=False)
    print(k, len(s), s[:300])
