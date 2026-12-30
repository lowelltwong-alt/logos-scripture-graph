import json
p=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Luke\pmarks_Luke.json"
d=json.load(open(p,encoding='utf-8'))
x=d['rp_sbl_differences']
print(type(x), str(x)[:300])
for k in ('Luke.4.14','Luke.4.15','4.14','4.15'):
    if isinstance(x,dict) and k in x: print(k,x[k])
if isinstance(x,list):
    print([i for i in x if '4.14' in str(i) or '4.15' in str(i)][:5])
v=d['sbl_variant_sites']
print(type(v), [k for k in (v if isinstance(v,dict) else []) if k in('Luke.4.14','Luke.4.15')])
