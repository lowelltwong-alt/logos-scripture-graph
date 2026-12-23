import json,sys
d=json.load(open(sys.argv[1],encoding='utf-8'))
print(json.dumps(d['summary'],ensure_ascii=False)[:1500])
def walk(x,p):
    if isinstance(x,dict):
        for k,v in x.items():
            if k in('flags','red','reds','worklist','hits','problems','failures','warns') and v: print('>>',p,k,len(v)); [print('   ',json.dumps(y,ensure_ascii=False)[:330]) for y in (v if isinstance(v,list) else [v])[:14]]
            else: walk(v,p+'/'+k)
    elif isinstance(x,list):
        for i,y in enumerate(x): walk(y,p+'[%d]'%i)
for k,v in d.items():
    if k!='summary': walk(v,k)
print(list(d.keys()))
