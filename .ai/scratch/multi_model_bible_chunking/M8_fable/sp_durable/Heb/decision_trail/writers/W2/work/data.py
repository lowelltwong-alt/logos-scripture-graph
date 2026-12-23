import json
H='C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Heb/'
def J(f): return json.load(open(H+f,encoding='utf-8'))
p=J('pmarks_Heb.json')
def inr(s):
    import re
    m=re.findall(r'(\d+)[:.](\d+)',str(s))
    return any((int(a),int(b)) in R for a,b in m)
R={(2,17),(2,18)}|{(3,v) for v in range(1,20)}|{(4,v) for v in range(1,17)}
for k,v in p.items():
    if isinstance(v,(str,int)): print(k,'=',v); continue
    it=v.items() if isinstance(v,dict) else enumerate(v)
    print(k,type(v).__name__,len(v),[ (x if isinstance(v,list) else (i,x)) for i,x in it if inr(x) or inr(i)][:60])
for f in ('verse_inventory.json','web_greek_verse_check.json','web_greek_offset_map.json'):
    print(f,open(H+f,encoding='utf-8').read()[:1500])
