from common import *
from wdb import W,LM
import unicodedata
rp=verses('Heb_rp.txt'); sb=verses('Heb_sbl.txt')
def skel(s):
    s=unicodedata.normalize('NFD',s)
    s=''.join(c for c in s if not unicodedata.combining(c))
    s=s.lower().replace('ς','σ')
    s=re.sub(r'[^α-ω\s]',' ',s)
    return s.split()
def lcr(a,b):
    A=skel(a);B=skel(b);best=0;bi=None
    for i in range(len(A)):
        for j in range(len(B)):
            k=0
            while i+k<len(A) and j+k<len(B) and A[i+k]==B[j+k]: k+=1
            if k>best: best=k;bi=(i,A[i:i+k])
    return best,' '.join(bi[1]) if bi else ''
def words(ref,wit='rp'):
    out=[w for w in W.values() if w['ref']==ref and w['witness']==wit]
    out.sort(key=lambda w:w['index']); return out
def pc(w): return w['parse_code']['value'] if w.get('parse_code') else None
def st(w): return w['strongs']['value'] if w.get('strongs') else None
def show(ref,wit='rp'):
    return [(w['token'],st(w),pc(w)) for w in words(ref,wit)]
def vr(a,b):
    ka=tuple(map(int,a.split('.')[1:]));kb=tuple(map(int,b.split('.')[1:]))
    return [k for k in rp if ka<=tuple(map(int,k.split('.')[1:]))<=kb]
def ref(cv): return 'Heb.'+cv.replace(':','.')
def gkey(k): return LM[k]['book_occurrences']['rp']
def lex(k,n=900,kind='abbott_smith',pat=None):
    e=LM[k]['lexicon'].get(kind) or []
    out=[]
    for x in e:
        t=re.sub(r'<[^>]+>',' ',x['text']); t=re.sub(r'\s+',' ',t)
        if pat:
            for m in re.finditer(pat,t): out.append(t[max(0,m.start()-n//2):m.end()+n//2])
        else: out.append(t[:n])
    return out
