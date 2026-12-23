import sys,re
from src import V,order
from oshbsrc import load
O=load('Zech'); W={c:O[V[c]['mt']]['words'] for c in order}
def ref(c): return f"{c[0]}:{c[1]}"
def haslem(w,*ls): return bool(w['lemma']) and any(l in re.split(r'[/ ]',w['lemma']) for l in ls)
def lem(*ls): return {ref(c):n for c in order if (n:=sum(1 for w in W[c] if haslem(w,*ls)))}
def seq(a,b): return [ref(c) for c in order if any(haslem(W[c][i],a) and haslem(W[c][i+1],b) for i in range(len(W[c])-1))]
def mor(p): return {ref(c):n for c in order if (n:=sum(1 for w in W[c] if re.search(p,w['morph'])))}
if __name__=='__main__':
    for a in sys.argv[1:]:
        if '+' in a: x,y=a.split('+'); print(a,seq(x,y))
        elif a.startswith('m:'): print(a,mor(a[2:]))
        else: print(a,lem(a))
