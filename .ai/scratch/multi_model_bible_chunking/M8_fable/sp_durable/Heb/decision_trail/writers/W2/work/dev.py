import json,re
H='C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Heb/'
d=json.load(open(H+'heb_device_inventory.json',encoding='utf-8'))
print(list(d.keys()))
def inr(c,v): return c==3 or (c==4 and v<=16) or (c==2 and v>=15)
fk=[k for k in d if 'formul' in k.lower() or 'famil' in k.lower()]
print(fk)
F=d.get('formulae') or d.get(fk[0])
print(type(F),len(F))
it=F.items() if isinstance(F,dict) else enumerate(F)
first=True
for k,e in it:
    if first: print(json.dumps(e,ensure_ascii=False)[:1500]); first=False
