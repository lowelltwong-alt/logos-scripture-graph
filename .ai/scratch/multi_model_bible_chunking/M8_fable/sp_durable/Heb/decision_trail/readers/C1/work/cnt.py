from wdb import *
from common import *
import sys
R=rows(2)
def info(k):
    e=LM.get(k)
    if not e: return None
    bo=e['book_occurrences']['rp']; nt=e['nt_occurrences']['A']['total']
    return bo['count'],[r.replace('Heb.','') for r in bo['refs']],nt
def sents(v):
    return re.split(r'(?<=\))\s*[.;]\s+|(?<=\)\.)\s+',v)
ids=None
if len(sys.argv)>1: ids=set(sys.argv[1:])
for r in R:
    if ids and r['decision_id'] not in ids: continue
    for f,v in r.items():
        if isinstance(v,list): v=' || '.join(v)
        if not isinstance(v,str): continue
        for s in re.split(r'(?<=[\)\.])\s+(?=[A-Z"])',v):
            if re.search(r'\b(times?|stands once|only)\b',s) and re.search(r'G\d{4}',s) or re.search(r'\b\d+ times?\b|\b1 time\b',s):
                ks=re.findall(r'G\d{4}',s)
                print(r['decision_id'][-3:],f[:8],'|',s[:330])
                for k in dict.fromkeys(ks):
                    print('      ',k,info(k))
