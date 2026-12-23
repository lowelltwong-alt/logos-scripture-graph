import json,re
B=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb"
p=json.load(open(B+r'\pmarks_Heb.json',encoding='utf-8'))
R={(4,v) for v in range(11,17)}|{(5,v) for v in range(1,15)}|{(6,v) for v in range(1,21)}|{(7,v) for v in range(1,14)}
def ref(x):
    m=re.search(r'(\d+)[.:](\d+)',x if isinstance(x,str) else json.dumps(x)); return (int(m[1]),int(m[2])) if m else None
for k,v in p.items():
    if isinstance(v,list):
        hit=[x for x in v if ref(x) in R]
        print('##',k,len(v)); 
        for h in hit: print('   ',h if isinstance(h,str) else json.dumps(h,ensure_ascii=False)[:400])
    elif isinstance(v,dict):
        print('##',k,'dict',len(v))
        for kk,vv in v.items():
            r=ref(kk)
            if r in R: print('   ',kk,json.dumps(vv,ensure_ascii=False)[:400])
            elif r is None: print('   .',kk,json.dumps(vv,ensure_ascii=False)[:200])
    else: print('##',k,str(v)[:300])
