import json,re
H='C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Heb/'
d=json.load(open(H+'heb_device_inventory.json',encoding='utf-8'))
def inr(r):
    _,c,v=r.split('.'); c=int(c); v=int(v)
    return c==3 or (c==4 and v<=16) or (c==2 and v>=16)
for k,e in d['formulae'].items():
    a=[r[4:] for r in e['verses_rp'] if inr(r)]; b=[r[4:] for r in e['verses_sbl'] if inr(r)]
    if a or b: print(k,'|',e['family'],'|',e['gloss'],'| rp',len(e['verses_rp']),a,'' if a==b else 'SBL '+str(b))
