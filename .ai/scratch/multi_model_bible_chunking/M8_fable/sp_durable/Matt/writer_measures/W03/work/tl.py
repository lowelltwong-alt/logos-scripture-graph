from lib import *
M=dict(zip("αβγδεζηικλμνοπρσςτυω",["a","b","g","d","e","z","e","i","k","l","m","n","o","p","r","s","s","t","u","o"])); M.update({"θ":"th","χ":"ch","φ":"ph","ψ":"ps","ξ":"x"})
def lat(w): return "".join(M.get(c,"?") for c in "".join(R.skeleton(w).split()))
EDGE=" ,.·;—-"
def find(wit,k,phrase):
    """byte slice of the witness verse whose words transliterate to the phrase; exactly one hit or an error"""
    raw=wit[k].split(" "); L=[lat(x) for x in raw]; q=phrase.split(); h=[i for i in range(len(L)-len(q)+1) if L[i:i+len(q)]==q]
    if len(h)!=1: raise SystemExit("SLICE %s %r: %d hits in %s"%(k,phrase,len(h)," ".join(L)))
    s=" ".join(raw[h[0]:h[0]+len(q)]).strip(EDGE)
    assert s in wit[k]
    return s
_C={}
def _index():
    if not _C:
        for n,w in (("rp",rp),("sbl",sbl)):
            _C[n]={k:" "+" ".join(x for x in (lat(y) for y in t.split()) if x)+" " for k,t in w.items()}
    return _C
def sweep(phrase):
    """verses holding the phrase as whole words, per witness"""
    return {n:["%d:%d"%k for k,t in sorted(d.items()) if " "+phrase+" " in t] for n,d in _index().items()}
