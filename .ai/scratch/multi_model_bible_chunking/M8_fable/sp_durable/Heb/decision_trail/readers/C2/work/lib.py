import json,glob,re
E="C:/Users/lowel/AppData/Local/Temp/claude/s/768519703158/scratchpad/heb/review/extracts/"
SP="C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Heb/"
def words():
    seen={};order=[]
    for p in range(1,9):
        for l in open(E+f"Heb_extract_P{p}.v1.jsonl",encoding='utf-8'):
            d=json.loads(l)
            if 'witness' in d and 'token' in d and d['id'] not in seen:
                seen[d['id']]=d;order.append(d['id'])
    return seen,order
def verses(f):
    out={}
    for l in open(SP+f,encoding='utf-8'):
        l=l.rstrip('\n')
        if '\t' in l:
            a,b=l.split('\t',1);out[a]=b
    return out
def vkey(r):
    c,v=r.split('.')[1:3];return (int(c),int(v))
def rows(f='review/Heb_rows.v3.jsonl'):
    return {json.loads(l)['decision_id']:json.loads(l) for l in open(SP+f,encoding='utf-8')}
def web():
    out={};ch=0
    for l in open(SP+'Heb_web_clean.txt',encoding='utf-8'):
        l=l.rstrip('\n')
        m=re.match(r'===== HEBREWS (\d+) =====',l)
        if m: ch=int(m.group(1));continue
        m=re.match(r'\[v\] (\d+) (.*)',l)
        if m: out[f'Heb.{ch}.{m.group(1)}']=m.group(2)
    return out
def lemmas():
    out={}
    for p in range(1,9):
        for l in open(E+f"Heb_extract_P{p}.v1.jsonl",encoding='utf-8'):
            d=json.loads(l)
            if 'kind' in d and 'key' in d and d['key'] not in out: out[d['key']]=d
    return out
def gloss(g,n=700):
    L=lemmas();o=L[g]
    out=[]
    for a in o['lexicon'].get('abbott_smith',[]):
        t=re.sub(r'<[^>]+>','',a['text']);t=re.sub(r'\s+',' ',t)
        out.append(('AS',t[:n]))
    for k in o['lexicon']:
        if k!='abbott_smith':
            out.append((k,str(o['lexicon'][k])[:n]))
    return out
import unicodedata
def skel(s):
    s=unicodedata.normalize('NFD',s.lower())
    s=''.join(c for c in s if unicodedata.category(c)[0]=='L')
    return s.replace('ς','σ') if False else s.replace('\u03c2','\u03c3')
def sk(s):
    return [skel(w) for w in re.split(r'[\s\u2010-\u2015-]+',s) if skel(w)]
def ngrams(ws,n): return {tuple(ws[i:i+n]) for i in range(len(ws)-n+1)}
def shared(a,b,n):
    return ngrams(sk(a),n)&ngrams(sk(b),n)
def longest(a,b):
    a=sk(a);b=sk(b);best=0;at=None
    for i in range(len(a)):
        for j in range(len(b)):
            k=0
            while i+k<len(a) and j+k<len(b) and a[i+k]==b[j+k]: k+=1
            if k>best: best=k;at=a[i:i+k]
    return best,at
