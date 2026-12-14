from common import *
p=json.load(open(SP+r'\Heb\pmarks_Heb.json',encoding='utf-8'))
pil=set(x[4:].replace('.',':') for x in p['rp_paragraph_starts'])
def rng(a,b):
    A=[int(x) for x in a.split(':')];B=[int(x) for x in b.split(':')]
    out=[]
    for v in VL:
        c,vv=int(v.split('.')[1]),int(v.split('.')[2])
        if (c,vv)>=tuple(A) and (c,vv)<=tuple(B): out.append('%d:%d'%(c,vv))
    return out
for i,r in enumerate(rows):
    s=r['observed_substrate_signals']; s=s if isinstance(s,list) else [s]
    for t in s+[r['boundary_rationale']]:
        for m in re.finditer(r'[Nn]o RP pilcrow (?:at|in|from) ([^()]*?)(?: \(|\.|;|,? and WEB|$)',t):
            q=m.group(1)
            ms=re.findall(r'(\d+:\d+)\s*(?:-|to)\s*(\d+:\d+)',q)
            cs=set(re.findall(r'(\d+:\d+)',q))
            for a,b in ms: cs|=set(rng(a,b))
            bad=[x for x in cs if x in pil]
            if bad: print(i+1,'NEG pilcrow claim contradicted',bad,'|',m.group(0)[:100])
        for m in re.finditer(r'RP pilcrow (?:at|stands at) ([\d:, and]+)',t):
            if not re.search(r'[Nn]o RP pilcrow$',t[:m.start()+0].strip()[-12:]):
                cs=set(re.findall(r'(\d+:\d+)',m.group(1)))
                bad=[x for x in cs if x not in pil]
                pre=t[max(0,m.start()-4):m.start()]
                if bad and 'no' not in pre.lower(): print(i+1,'POS pilcrow claim',bad,'|',t[max(0,m.start()-20):m.end()+20])
print('ok')
