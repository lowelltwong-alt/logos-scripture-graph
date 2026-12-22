import sys
from src import V, order, k
from oshbsrc import load
O=load('Zech')
def tokwords(c):
    # map each space token to the OSHB words it contains (maqqef joins)
    ws=O[V[c]['mt']]['words']; out=[]; i=0
    for t in V[c]['tok']:
        if t=='׀': out.append([]); continue
        n=t.count('־')+1 if not t.endswith('־') else t.count('־')
        out.append(ws[i:i+n]); i+=n
    return out
if __name__=='__main__':
    a,b=k(sys.argv[1]),k(sys.argv[2] if len(sys.argv)>2 else sys.argv[1])
    for c in order[order.index(a):order.index(b)+1]:
        print(f"== {c[0]}:{c[1]} (MT {V[c]['mt'][0]}:{V[c]['mt'][1]}) {V[c]['mark'] or ''} | {V[c]['web']}")
        tw=tokwords(c)
        print('   '+'  '.join(f"{i}:{t}[{'|'.join((w['lemma'] or '')+' '+w['morph'] for w in tw[i])}]" for i,t in enumerate(V[c]['tok'])))
