import json,re
SP=r"C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Rom/"
d=json.load(open(SP+"rom_device_inventory.json",encoding="utf-8"))
print("top keys:",list(d.keys()))
def inr(r):
    m=re.match(r'(?:Rom\.)?(\d+)[.:](\d+)',r)
    if not m: return False
    c,v=int(m.group(1)),int(m.group(2))
    return (c==9 and v>=29) or c==10 or (c==11 and v<=33)
# find formulas container
for k,v in d.items():
    if isinstance(v,dict) and len(v)>20 and k!='citation_sweep_constants':
        print("container?",k,len(v)); 
fam=None
for k in ('formulas','formulae','devices','entries'):
    if k in d: fam=d[k]; print('using',k,type(fam)); break
items = fam.items() if isinstance(fam,dict) else [(x.get('key'),x) for x in fam]
for key,e in items:
    vr=e.get('verses_rp') or []
    vs=e.get('verses_sbl') or []
    a=[x for x in vr if inr(x)]; b=[x for x in vs if inr(x)]
    if a or b:
        print(key,'fam=',e.get('family'),'RP:',a,'SBL:',b if b!=a else '=', 'dis:',[x for x in (e.get('witness_disagreements') or []) if inr(str(x.get('ref',x)) if isinstance(x,dict) else str(x))][:5])
