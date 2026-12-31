import json,re,sys
from collections import Counter
S=json.load(open('sites.json',encoding='utf-8')); c=Counter(); v=Counter()
def leaves(o):
    if isinstance(o,list):
        for x in o: yield from leaves(x)
    elif isinstance(o,str): yield o
for l in open(sys.argv[1]+'/rows_v1_final.jsonl',encoding='utf-8'):
    r=json.loads(l)
    for k,o in r.items():
        for s in leaves(o):
            for x in re.split(r"(?<=[.;])\s+(?=\S)",s):
                if re.search(r"circumcision sign|signs and the extent",x): continue
                if re.search(r"\bsigns?\b|sbl_variant_sites|variant and diff",x):
                    c[k]+=1; v[k]+=len(set(re.findall(r'(?<![\d.])\d+:\d+',x))|{z.replace('.',':') for z in re.findall(r'sbl:Rom\.(\d+\.\d+)',x)})
print(sum(c.values()),dict(c)); print(sum(v.values()),dict(v)); print(len(S), sum(sum(ch in '⸀⸁⸂⸄' for ch in t) for t in S.values()))
