import json,re
C=json.load(open('cache.json',encoding='utf8'))
def occ(g,ed='rp'):
    g='G'+g.lstrip('G').zfill(4) if not g.startswith('G') else g
    return [(v,w[0]) for v,d in C.items() for w in d[ed] if w[2]==g]
def vv(v,ed='rp'): return [tuple(w) for w in C[v][ed]]
def cnt(g,ed='rp'): return len(occ(g,ed))
def inrange(v,a,b):
    f=lambda x:tuple(map(int,x.split('.')))
    return f(a)<=f(v)<=f(b)
def first1pl_verbs(a,b,ed='rp'):
    return [(v,w[0],w[3]) for v,d in C.items() if inrange(v,a,b) for w in d[ed] if w[3].startswith('V-') and re.search(r'1[SP]$',w[3].split('-')[-1] if False else w[3])]
def persons(a,b,ed='rp'):
    out=[]
    for v,d in C.items():
        if inrange(v,a,b):
            for w in d[ed]:
                c=w[3]; seg=c.split('-')
                p=None
                if c.startswith('V-') and len(seg)>=3 and re.match(r'^[123][SP]$',seg[2]): p=seg[2]
                elif re.match(r'^[PSFR]-?',c) and len(seg)>=2 and re.match(r'^[12][A-Z]{2}',seg[1]): p=seg[1]
                if p and p[0] in '12': out.append((v,w[0],c))
    return out
