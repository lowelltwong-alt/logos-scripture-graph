# Every Greek run in every string field must be a byte substring of the rp or sbl verse text; LF-only, NFC-unchanged, 25 fields, constant key order.
import json,re,sys,hashlib
W,F=sys.argv[1:3]; sys.path.insert(0,W)
import rowlib as L
rp='\n'.join(L.RP.values()); sb='\n'.join(L.SBL.values())
raw=open(F,'rb').read(); rows=[json.loads(x) for x in raw.decode('utf-8').splitlines()]
n=bad=0
G=re.compile(r'[\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e0d\u2019\u02bc]+(?: [\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e0d\u2019\u02bc,·]+)*')
def walk(o):
    if isinstance(o,str): yield o
    elif isinstance(o,list):
        for x in o: yield from walk(x)
    elif isinstance(o,dict):
        for x in o.values(): yield from walk(x)
for d in rows:
    for s in walk(d):
        for m in re.finditer(r'((?:[\u0370-\u03ff\u1f00-\u1fff\u2e02\u2e00\u2e03\u02bc\u2019]+[,·]? ?)+)\((rp|sbl):(Heb\.\d+\.\d+)\)',s):
            n+=1; g=m[1].strip(); src=(L.RP if m[2]=='rp' else L.SBL)[m[3]]
            if g not in src: bad+=1; print('BAD',d['decision_id'],m[2],m[3],g)
        for m in G.finditer(s):
            if not(m[0].strip() in rp or m[0].strip() in sb): bad+=1; print('UNBOUND',d['decision_id'],m[0])
print('rows',len(rows),'fields',{len(d) for d in rows},'same keys',len({tuple(d) for d in rows})==1,'bound quotes',n,'bad',bad,'CR',raw.count(b'\r'),'ends LF',raw.endswith(b'\n'),'bytes',len(raw),'sha256',hashlib.sha256(raw).hexdigest())
