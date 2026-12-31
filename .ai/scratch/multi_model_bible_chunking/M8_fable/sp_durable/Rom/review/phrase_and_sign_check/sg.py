import json,sys,re,unicodedata
sys.stdout.reconfigure(encoding='utf-8')
B=sys.argv[1]
SG='⸀⸁⸂⸃⸄⸅'
S={}
for l in open(B+'/Rom_sbl.txt',encoding='utf-8'):
    if l.startswith('Rom.'):
        k,t=l.rstrip('\n').split('\t',1); S[k[4:].replace('.',':')]=t
def n(s): return ''.join(c for c in unicodedata.normalize('NFD',s) if unicodedata.category(c)!='Mn').lower().replace('ς','σ').replace('’',"'").replace('ʼ',"'")
def strip(s): return re.sub(r"\s+",' ',re.sub(r"[^\w' ]",'',re.sub(f"[{SG}]",'',n(s)))).strip()
site={k for k,t in S.items() if any(c in t for c in SG)}
rows=[json.loads(l) for l in open(B+'/rows_v1_final.jsonl',encoding='utf-8')]
def leaves(o,p):
    if isinstance(o,dict):
        for k,v in o.items(): yield from leaves(v,p+'.'+k)
    elif isinstance(o,list):
        for v in o: yield from leaves(v,p)
    elif isinstance(o,str): yield p,o
# 1 every quotation that carries a sign: must stand in the SBL text of the cited verse, sign for sign
q=bad=0; none=[]
for r in rows:
    for p,s in leaves(r,''):
        for m in re.finditer(f"[{SG}]",s): pass
        # cited: quote (sbl:Rom.c.v)  or sbl:Rom.c.v quote
        for m in re.finditer(r"([^()]{3,220}?)\s*\(sbl:Rom\.(\d+)\.(\d+)\)",s):
            seg=m.group(1); v=f"{m.group(2)}:{m.group(3)}"
            g=re.findall(r"[\u0370-\u03ff\u1f00-\u1fff⸀⸁⸂⸃⸄⸅][\u0370-\u03ff\u1f00-\u1fff⸀⸁⸂⸃⸄⸅\s,.;·ʼ’'\u0300-\u036f]*",seg)
            if not g: continue
            x=g[-1].strip(" ,.;·'"); q+=1
            t=re.sub(r'\s+',' ',S.get(v,''))
            if re.sub(r'\s+',' ',x) not in t: bad+=1; none.append((r['decision_id'],v,x,'letters ok, signs/punctuation differ' if strip(x) in strip(t) else 'NOT IN VERSE'))
        for m in re.finditer(r"sbl:Rom\.(\d+)\.(\d+)\s+[\"“']?([\u0370-\u03ff\u1f00-\u1fff⸀⸁⸂⸃⸄⸅][\u0370-\u03ff\u1f00-\u1fff⸀⸁⸂⸃⸄⸅\s,.;·ʼ’'\u0300-\u036f]*)",s):
            v=f"{m.group(1)}:{m.group(2)}"; x=m.group(3).strip(" ,.;·'"); q+=1
            t=re.sub(r'\s+',' ',S.get(v,''))
            if re.sub(r'\s+',' ',x) not in t: bad+=1; none.append((r['decision_id'],v,x,'letters ok, signs/punctuation differ' if strip(x) in strip(t) else 'NOT IN VERSE'))
print('quotations tied to an SBL verse',q,'not found sign for sign',bad)
for x in none: print('  ',x)
# 2 verse lists: sign sites claimed vs actual within the span
def rr(sp):
    a=re.findall(r'(\d+)\.(\d+)',sp); a=[tuple(map(int,z)) for z in a]; return a[0],a[-1]
for r in rows:
    a,b=rr(r['span']); act={k for k in site if a<=tuple(map(int,k.split(':')))<=b}
    L=[s for p,s in leaves(r,'') if re.match(r'SBLGNT (sign|.*signs)',s)]
    cl=set(re.findall(r'\d+:\d+',' '.join(L)))
    dn=[x for x in re.split(r"(?<=[.;])\s+",r['device_notes']) if re.search(r'\bbare|[Ss]ign (sites?|verses?)|critical-sign|SBLGNT signs|sign stands',x)]
    cd=set(re.findall(r'\d+:\d+',' '.join(dn)))
    if (L and cl!=act) or (not L and act) or (cd and not act<=cd):
        print(r['decision_id'],r['span'],'actual',sorted(act),'| signals',sorted(cl) if L else None,'| notes',sorted(cd))
json.dump({k:S[k] for k in sorted(site)},open('sites.json','w',encoding='utf-8'),ensure_ascii=False,indent=0); print('sign verses in book',len(site))
