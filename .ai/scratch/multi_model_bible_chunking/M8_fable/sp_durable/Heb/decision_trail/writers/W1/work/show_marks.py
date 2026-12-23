import json
SP=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb"
p=json.load(open(SP+r"\pmarks_Heb.json",encoding="utf-8"))
def f(x):
    s=json.dumps(x,ensure_ascii=False)
    return s
for k,v in p.items():
    s=f(v)
    if isinstance(v,(list,dict)) and len(s)>700:
        it=v if isinstance(v,list) else list(v.items())
        keep=[e for e in it if any(t in f(e) for t in ('"1:','"2:','"3:1"','Heb.1.','Heb.2.'))]
        print(k,type(v).__name__,len(it),'KEEP',f(keep)[:2500])
    else: print(k,s)
