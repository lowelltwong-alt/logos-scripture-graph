import json,re,sys
src=open('sg.py',encoding='utf-8').read().split('# 1 every')[0]; exec(src)
R={}
for l in open(B+'/Rom_rp.txt',encoding='utf-8'):
    if l.startswith('Rom.'): k,t=l.rstrip('\n').split('\t',1); R[k[4:].replace('.',':')]=t
sp=lambda s: re.sub(r'\s+',' ',s)
G=r"[\u0370-\u03ff\u1f00-\u1fff⸀⸁⸂⸃⸄⸅\u0300-\u036f]"
tot=0;lost=[];seen=set()
key=lambda v: tuple(map(int,v.split(':')))
for r in rows:
    for p,s in leaves(r,''):
        for m in re.finditer(G+r"(?:[\s,.;·ʼ’']*"+G+")*[ʼ’']?",s):
            x=m.group(0).rstrip("' ,")
            if not re.search(f'[{SG}]',x): continue
            tot+=1; hit=[v for v,t in S.items() if sp(x) in sp(t)]
            near=re.findall(r'\b(\d+:\d+)',s[max(0,m.start()-160):m.end()+60])+[z.replace('.',':') for z in re.findall(r'sbl:Rom\.(\d+\.\d+)',s[max(0,m.start()-200):m.end()+30])]
            if not hit or not set(hit)&set(near): lost.append((r['decision_id'],p,x,hit[:3],near[-3:]))
print('Greek strings carrying a sign',tot,'; not in the verse named beside them',len(lost))
for x in lost: print('  ',x)
# verses called sign sites / signs that are not, and verses called no-sign that are
print('--- sentences naming a verse as sign site that has none, or the reverse')
for r in rows:
    for p,s in leaves(r,''):
        for x in re.split(r"(?<=[.;])\s+(?=\S)",s):
            if re.search(r"circumcision sign|signs and the extent",x) or not re.search(r"\bsigns?\b|variant_site|variant and",x): continue
            y=re.sub(r"RP [\"'][^\"']*[\"']",'',x)
            V=set(re.findall(r'(?<![\d.])(\d+:\d+)',y))|{z.replace('.',':') for z in re.findall(r'sbl:Rom\.(\d+\.\d+)',y)}
            V={v for v in V if key(v)[0]<=16}
            neg=bool(re.search(r'neither|no sign|without a sign|not a sign|No (SBLGNT )?sign|No verse|holds no|none',y))
            odd={v for v in V if (v not in site)!=neg}
            if odd: print(r['decision_id'],p[1:5],sorted(odd),'NEG' if neg else '',x[:230])
# matcher self-test: move one sign by one word; must be refused
ok=0
for v in sorted(site,key=key)[:40]:
    w=S[v].split(); i=next(i for i,z in enumerate(w) if z[0] in '⸀⸂⸁') if any(z[0] in '⸀⸂⸁' for z in w) else None
    if i is None or i+1>=len(w): continue
    c=w[i][0]; bad=w[i][1:]+' '+c+w[i+1]; ok+= sp(bad) not in sp(S[v])
    if sp(bad) in sp(S[v]): print('SELFTEST FAIL',v)
print('self-test: moved signs refused',ok)
