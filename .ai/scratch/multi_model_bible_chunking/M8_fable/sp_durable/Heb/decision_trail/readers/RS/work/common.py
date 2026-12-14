import json,re,sys
SP=r'C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable'
EX=r'C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb\review\extracts'
rows=[json.loads(l) for l in open(SP+r'\Heb\review\Heb_rows.v1.jsonl',encoding='utf-8')]
def tx(f):
    d={}
    for l in open(SP+r'\Heb'+'\\'+f,encoding='utf-8'):
        l=l.rstrip('\n')
        if '\t' in l:
            k,v=l.split('\t',1); d[k]=v
    return d
def webd():
    d={};ch=None;cur=None
    for l in open(SP+r'\Heb\Heb_web_clean.txt',encoding='utf-8'):
        l=l.rstrip('\n')
        m=re.match(r'===== HEBREWS (\d+) =====',l)
        if m: ch=int(m.group(1)); cur=None; continue
        m=re.match(r'\[v\] (\d+) (.*)',l)
        if m:
            cur='Heb.%d.%s'%(ch,m.group(1)); d[cur]=m.group(2); continue
        t=re.sub(r'^\s*\|\w+\s*','',l).strip()
        if cur and t and t!='\u00b6': d[cur]+=' / '+t
    return d
RP=tx('Heb_rp.txt'); SBL=tx('Heb_sbl.txt'); WEB=webd()
VL=list(RP.keys())
def vs(span):
    a,b=span.split('-'); return VL.index(a),VL.index(b)
import unicodedata
def skel(s):
    s=unicodedata.normalize('NFD',s.lower())
    s=''.join(c for c in s if not unicodedata.combining(c))
    s=s.replace('\u2019',"").replace('\u02bc',"").replace('\u1fbd',"")
    s=re.sub(r'[^\u03b1-\u03c9\s]','',s)
    s=s.replace('ς','σ')
    return re.sub(r'\s+',' ',s).strip()
