# id | what | regex over single normalised tokens (T) or over the joined verse text (P) | scope | claimed RP set | claimed SBL set or = | kind
import re,sys,unicodedata
sys.stdout.reconfigure(encoding='utf-8')
B=sys.argv[1]
def norm(s):
    s=unicodedata.normalize('NFD',s); s=''.join(c for c in s if unicodedata.category(c)!='Mn').lower().replace('ς','σ')
    return re.sub(r"[^\u0370-\u03ff\u1f00-\u1fff]+"," ",s).strip()
def load(f):
    D={}
    for l in open(B+'/'+f,encoding='utf-8'):
        if l.startswith('Rom.'):
            k,t=l.rstrip('\n').split('\t',1); _,c,v=k.split('.'); D[(int(c),int(v))]=(norm(t),t)
    return D
ED={'RP':load('Rom_rp.txt'),'SBL':load('Rom_sbl.txt')}
def pv(x,c=None):
    a=x.split(':'); return (int(a[0]),int(a[1]))
def rng(s):
    if s=='ALL': return ((1,1),(16,99))
    a,b=s.split('-'); return pv(a),pv(b)
def vs(s):
    return {pv(x) for x in s.split()} if s.strip() not in('','-') else set()
F=lambda S:' '.join(f"{c}:{v}" for c,v in sorted(S)) or '-'
bad=n=0
for ln in open('claims.txt',encoding='utf-8'):
    ln=ln.rstrip('\n')
    if not ln.strip() or ln[0]=='#': continue
    q=ln.split('|'); cid,what=q[0].strip(),q[1].strip(); sc,rp,sb=[x.strip() for x in q[-3:]]; rx='|'.join(q[2:-3])
    n+=1; a,b=rng(sc); r=re.compile(rx)
    out=[]
    for e,cl in(('RP',vs(rp)),('SBL',vs(rp) if sb=='=' else vs(sb))):
        D=ED[e]; hit={}
        for k,(t,_) in D.items():
            m=[x.group(0) for x in r.finditer(' '+t.replace(' ','  ')+' ')]
            if m: hit[k]=[re.sub(' +',' ',x).strip() for x in m]
        ins={k for k in hit if a<=k<=b}
        ex=ins-cl; mi=cl-set(hit)
        rest=set(hit)-ins-cl
        if ex or mi or '-v' in sys.argv:
            out.append(f"   {e}: extra {', '.join(f'{c}:{v} '+'/'.join(hit[(c,v)]) for c,v in sorted(ex)) or '-'}; missing {F(mi)}")
        if e=='RP': R=rest
    print(('DIFF ' if out else 'ok   ')+cid,what,'['+sc+']','| elsewhere in book (RP):',F(R)if len(R)<16 else f"{len(R)} verses")
    for o in out: print(o)
    bad+=bool(out)
print(n,'claims;',bad,'differ')
