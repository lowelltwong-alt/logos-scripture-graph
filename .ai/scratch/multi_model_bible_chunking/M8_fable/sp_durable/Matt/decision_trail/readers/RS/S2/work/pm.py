import json,sys
p=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Matt\pmarks_Matt.json"
d=json.load(open(p,encoding='utf-8'))
for k,v in d.items():
    if isinstance(v,(list,dict)):
        print(k,type(v).__name__,len(v), (str(v)[:150]))
    else: print(k,str(v)[:100])
