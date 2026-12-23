import json,re
B=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb"
d=json.load(open(B+r'\heb_device_inventory.json',encoding='utf-8'))
def P(s): m=re.match(r'Heb\.(\d+)\.(\d+)$',s); return (int(m[1]),int(m[2]))
IN=lambda s:(4,12)<=P(s)<=(7,13)
for k,f in d['formulae'].items():
    r=[x[4:] for x in f.get('verses_rp',[]) if IN(x)]; s=[x[4:] for x in f.get('verses_sbl',[]) if IN(x)]
    if r or s:
        print(k,'|',f['family'],'|',f.get('gloss'),'| RP',f['count_rp'],' '.join(r), '' if r==s else '| SBL '+' '.join(s))
p=json.load(open(B+r'\strategy_plan_Heb.json',encoding='utf-8'))
print(p.keys())
