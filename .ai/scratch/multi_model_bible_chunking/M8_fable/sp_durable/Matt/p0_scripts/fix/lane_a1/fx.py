"""Edit framework: apply group files to the reviewed rows; Greek and WEB quotations are spliced from the pinned files."""
import sys,unicodedata,copy
sys.path.insert(0,sys.path[0])
from lib import *
GL={'α':'a','β':'b','γ':'g','δ':'d','ε':'e','ζ':'z','η':'h','θ':'q','ι':'i','κ':'k','λ':'l','μ':'m','ν':'n','ξ':'c','ο':'o','π':'p','ρ':'r','σ':'s','ς':'s','τ':'t','υ':'u','φ':'f','χ':'x','ψ':'y','ω':'w'}
def beta(w):
    return ''.join(GL.get(c,'') for c in unicodedata.normalize('NFD',w).lower())
def greek(ed,cv,pat):
    t=(RP if ed=='rp' else SB)[cv]; W=t.split(' ')
    toks=[(i,beta(w)) for i,w in enumerate(W)]
    seq=[x for x in toks if x[1]]
    p=pat.split()
    def find(ws,start=0):
        for k in range(start,len(seq)-len(ws)+1):
            if [s[1] for s in seq[k:k+len(ws)]]==ws: return k,k+len(ws)-1
        raise SystemExit("NOMATCH %s %s %r in %s"%(ed,cv,ws,[s[1] for s in seq]))
    if '..' in pat:
        l,r=[x.split() for x in pat.split('..')]
        a,b=find(l); c,d=find(r,b+1); 
    else: a,d=find(p)
    s=' '.join(W[seq[a][0]:seq[d][0]+1])
    s=re.sub(r"[,.;·:\u037e]+$","",s)
    assert s in t,(ed,cv,pat,s)
    return s
def webclean(cv):
    s=WEB[cv]; s=s.replace('[fn]',''); s=re.sub(r"\s*\|q\d\s*"," ",s); return re.sub(r"\s+"," ",s).strip()
def web(cv,q):
    t=webclean(cv)
    if q not in t: raise SystemExit("NOWEB %s %r in %r"%(cv,q,t))
    return q
def cvp(s): c,v=s.split(':'); return int(c),int(v)
USED=[]
def T(s):
    s=re.sub(r"\s*\n\s*"," ",s.strip())
    def f(m):
        x=m.group(1); notag=False
        if x.startswith('-'): notag=True; x=x[1:]
        ed,cv,q=x.split(' ',2); c=cvp(cv); tag="(%s:Matt.%d.%d)"%(ed,c[0],c[1])
        if ed=='web': o='“'+web(c,q)+'”'
        else: g=greek(ed,c,q); USED.append((ed,c,g)); o='"'+g+'"'
        return o if notag else o+' '+tag
    s=re.sub(r"\{\{(.+?)\}\}",f,s)
    assert '{{' not in s and '}}' not in s,s
    return s
ATTR=json.load(open(SP+r"\Matt\matt_device_inventory.json",encoding='utf-8'))['attribution']
ATT=ATTR['greek']+" (EXTRACTED). "+ATTR['english']+" (EXTRACTED)."
RAW=[l for l in open(SP+r"\Matt\review\r1\reviewed_rows.jsonl",encoding='utf-8',newline='').read().split('\n') if l]
class Book:
    def __init__(s):
        s.old={};s.seq=[]
        for l in RAW:
            r=json.loads(l); s.old[r['decision_id']]=r; s.seq.append(copy.deepcopy(r))
        s.log={}; s.stale=[]
    def row(s,i):
        i=i if i.startswith('M8') else 'M8-Matt-'+i
        return next(r for r in s.seq if r['decision_id']==i)
    def claim(s,n,i,f): 
        i=i if i.startswith('M8') else 'M8-Matt-'+i
        d=s.log.setdefault(n,{'n':n,'status':'done','rows':{},'note':''})['rows'].setdefault(i,[])
        if f not in d: d.append(f)
    def sub(s,n,i,f,a,b,new):
        """replace from anchor a through anchor b (inclusive) with T(new); f = field or (field,index)"""
        r=s.row(i); fn,ix=(f if isinstance(f,tuple) else (f,None))
        t=r[fn] if ix is None else r[fn][ix]
        if t.count(a)!=1: raise SystemExit("ANCHOR A n%s %s %s count %d: %r"%(n,i,f,t.count(a),a))
        p=t.index(a); q=t.find(b,p)
        if q<0: raise SystemExit("ANCHOR B n%s %s %s: %r"%(n,i,f,b))
        t2=t[:p]+T(new)+t[q+len(b):]; t2=re.sub(r"  +"," ",t2).strip()
        assert t2!=t
        if ix is None: r[fn]=t2
        else: r[fn][ix]=t2
        for m in (n if isinstance(n,(list,tuple)) else [n]): s.claim(m,i,fn)
    def lst(s,n,i,f,ix,new):
        r=s.row(i); assert r[f][ix]!=T(new); r[f][ix]=T(new); s.claim(n,i,f)
    def setf(s,n,i,f,v):
        r=s.row(i); assert r[f]!=v,(i,f); r[f]=v; s.claim(n,i,f)
    def boundary(s,n,olds,news):
        """news: list of full dict overrides (decision_id, base, fields...)"""
        olds=['M8-Matt-'+o for o in olds]; at=[k for k,r in enumerate(s.seq) if r['decision_id'] in olds]
        assert at==list(range(at[0],at[0]+len(at))) and len(at)==len(olds)
        out=[]
        for d in news:
            base=copy.deepcopy(s.old['M8-Matt-'+d['base']]); r={}
            nid='M8-Matt-'+d['id']
            for k in base:
                if k=='decision_id': r[k]=nid
                elif k in d:
                    v=d[k]
                    if k in('boundary_rationale','strongest_rejected_alternative'): v=T(v)
                    elif k=='device_notes': v=T(v)+' '+ATT
                    elif k in('boundary_evidence_refs','observed_substrate_signals'): v=[T(x) for x in v]
                    r[k]=v
                else: r[k]=base[k]
            unk=set(d)-set(base)-{'id','base'}; assert not unk,unk
            out.append(r)
            if nid in s.old:
                for k in r:
                    if k not in('chunk_index_in_book','decision_id') and r[k]!=s.old[nid][k]: s.claim(n,nid,k)
            else:
                for k in d:
                    if k not in('id','base'): s.claim(n,nid,k)
        s.seq[at[0]:at[-1]+1]=out
    def nothing(s,n,why): s.log[n]={'n':n,'status':'nothing_to_change','rows':{},'note':why}
    def notdone(s,n,why): s.log[n]={'n':n,'status':'not_done','rows':{},'note':why}
    def write(s,expect=None):
        for k,r in enumerate(s.seq): r['chunk_index_in_book']=k+1
        import io
        raw={json.loads(l)['decision_id']:l for l in RAW}
        with open(OUT+r"\rows_fixed.jsonl",'w',encoding='utf-8',newline='\n') as f:
            for r in s.seq:
                o=s.old.get(r['decision_id']); f.write((raw[r['decision_id']] if o==r else json.dumps(r,ensure_ascii=False))+'\n')
        with open(OUT+r"\FIX_LOG.json",'w',encoding='utf-8',newline='\n') as f:
            json.dump({'items':[s.log[k] for k in sorted(s.log)]},f,ensure_ascii=False,indent=1); f.write('\n')
