import json,sys
SP=r"C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Rom/"
pm=json.load(open(SP+"pmarks_Rom.json",encoding="utf-8"))
def inr(r):
    s=str(r)
    import re
    m=re.search(r'(\d+)[.:](\d+)$',s.split('-')[0]) if s else None
    if not m: return False
    c,v=int(m.group(1)),int(m.group(2))
    return (c==9 and v>=29) or c==10 or (c==11 and v<=33)
for k,v in pm.items():
    if isinstance(v,list):
        sel=[x for x in v if inr(x if not isinstance(x,dict) else (x.get('ref') or x.get('verse') or x.get('web') or ''))]
        print(k,'LIST',len(v),'inrange:',json.dumps(sel,ensure_ascii=False)[:1500])
    elif isinstance(v,dict):
        print(k,'DICT keys',list(v.keys())[:12])
    else:
        print(k,'=',str(v)[:200])
