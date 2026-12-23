import re,sys
W=sys.argv[1]
KEY=('case','gender','number')
for v in sys.argv[2:]:
    t=open(f'{W}/v_{v}.txt',encoding='utf-8').read().splitlines(); wit=None; o={'rp':[],'sbl':[]}
    for l in t:
        m=re.match(r'== (\w+)',l)
        if m: wit=m[1]; continue
        m=re.match(r'\[(\d+)\] (\S+) \| ',l)
        if m and wit in o:
            d={k:re.search(k+r'=(\w+)',l)[1].lower() for k in KEY if re.search(k+r'=(\w+)',l)}
            mood=re.search(r'(?:mood|form)=(\w+)',l)
            o[wit].append((re.sub('[\u2e00-\u2e0f.,;·]','',m[2]),d,mood[1].lower() if mood else ''))
    import difflib
    a=[x[0] for x in o['rp']]; b=[x[0] for x in o['sbl']]
    for tg,i,j,m_,n in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
        if tg=='equal':
            for k in range(j-i):
                if o['rp'][i+k][1:]!=o['sbl'][m_+k][1:]: print(v,a[i+k],o['rp'][i+k][1:],'| SBL',o['sbl'][m_+k][1:])
        else: print(v,'TEXT',o['rp'][i:j],'| SBL',o['sbl'][m_:n])
