import sys,json,re
SP=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
pm=json.load(open(SP+r"\Heb\pmarks_Heb.json",encoding="utf-8"))
di=json.load(open(SP+r"\Heb\heb_device_inventory.json",encoding="utf-8"))
pl=json.load(open(SP+r"\Heb\strategy_plan_Heb.json",encoding="utf-8"))
def inr(x):
    s=json.dumps(x,ensure_ascii=False)
    m=re.search(r"(\d+)[.:](\d+)",s)
    if not m: return False
    c,v=int(m[1]),int(m[2]); return (c==7 and v>=8) or c==8 or (c==9 and v<=3)
for k in ['rp_paragraph_starts','web_paragraph_starts','rp_sbl_differences']:
    print(k,[x for x in pm[k] if inr(x)])
for k in ['sbl_variant_sites','web_footnote_verses']:
    print(k,{a:b for a,b in pm[k].items() if inr(a)})
print(pl.keys())
print('cal',[x for x in pl.get('cal_no_onset',[]) if inr(x)] if isinstance(pl.get('cal_no_onset'),list) else json.dumps(pl.get('cal_no_onset'),ensure_ascii=False)[:800])
print(di.keys())
c=di['citation_sweep_constants']
for k,v in c.items():
    if k.endswith('PAIRS'):
        h=[x for x in v if (x[0]==7 and x[1]>=8) or x[0]==8 or (x[0]==9 and x[1]<=3)] if isinstance(v,list) else v
        if h: print(k,h)
