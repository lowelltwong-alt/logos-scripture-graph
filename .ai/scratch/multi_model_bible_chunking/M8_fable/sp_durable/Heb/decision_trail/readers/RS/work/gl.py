from common import *
import subprocess,json,os
gs=set()
for r in rows:
    for t in r['strong_or_hebrew_tags_used']: gs.add(t)
    for k,v in r.items():
        if isinstance(v,str): gs.update(re.findall(r'\b([GH]\d{4})\b',v))
gs=sorted(gs); print(len(gs))
out={}
L=SP+r'\Heb\lexical\lexical_layer.py'
for g in gs:
    p=subprocess.run(['python','-B',L,'--book','Heb','lemma',g],capture_output=True,text=True,encoding='utf-8')
    ls=p.stdout.split('\n')
    keep=[l for l in ls[:2]]+[l for l in ls if l.startswith('rp occurrences') or l.startswith('NT set A')]
    out[g]=keep
json.dump(out,open('glcache.json','w',encoding='utf-8'),ensure_ascii=False)
