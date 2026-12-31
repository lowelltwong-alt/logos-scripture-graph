import json,sys
p="C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Acts/pmarks_Acts.json"
d=json.load(open(p,encoding="utf-8"))
for k,v in d.items():
    t=type(v).__name__
    s=str(v)[:150].replace("\n"," ")
    print(k,t,len(v) if hasattr(v,'__len__') else '',s)
