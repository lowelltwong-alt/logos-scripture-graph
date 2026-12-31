import json,re,hashlib
SP=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT=r"C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\fix"
WK=OUT+r"\work"
def loadv(p):
    d={}
    for l in open(p,encoding='utf-8',newline=''):
        l=l.rstrip('\n')
        if '\t' in l:
            k,t=l.split('\t',1); _,c,v=k.split('.'); d[(int(c),int(v))]=t
    return d
RP=loadv(SP+r"\Matt\Matt_rp.txt"); SB=loadv(SP+r"\Matt\Matt_sbl.txt")
def loadweb():
    d={};c=0;cur=None
    for l in open(SP+r"\Matt\Matt_web_clean.txt",encoding='utf-8',newline=''):
        l=l.rstrip('\n')
        m=re.match(r"===== MATTHEW (\d+) =====",l)
        if m: c=int(m.group(1));cur=None;continue
        m=re.match(r"\[v\] (\d+)\s?(.*)",l)
        if m: cur=(c,int(m.group(1)));d[cur]=m.group(2);continue
        if l.strip() in('','¶'):continue
        if cur: d[cur]+=' '+l.replace('¶','').strip()
    return d
WEB=loadweb()
ORDER=list(RP)
IDX={k:i for i,k in enumerate(ORDER)}
def rows(p=SP+r"\Matt\review\r1\reviewed_rows.jsonl"):
    return [json.loads(l) for l in open(p,encoding='utf-8',newline='') if l.strip()]
def span(s):
    a,b=s.split('-');f=lambda x:tuple(int(i) for i in x.split('.')[1:]);return f(a),f(b)
PM=json.load(open(SP+r"\Matt\pmarks_Matt.json",encoding='utf-8'))
