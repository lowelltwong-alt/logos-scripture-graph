import json,re
B=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb"
d=json.load(open(B+r'\heb_device_inventory.json',encoding='utf-8'))
print(list(d.keys()))
R=lambda c,v:(c,v)>=(4,12) and (c,v)<=(7,13)
def refs(x):
    out=[]
    for e in x or []:
        s=e if isinstance(e,str) else json.dumps(e)
        m=re.search(r'(\d+)[.:](\d+)',s)
        if m: out.append((int(m[1]),int(m[2])))
        elif isinstance(e,list) and len(e)==2: out.append(tuple(e))
    return out
fm=d.get('formulae') or d.get('families')
k0=next(iter(fm)); print(k0,json.dumps(fm[k0],ensure_ascii=False)[:1200])
