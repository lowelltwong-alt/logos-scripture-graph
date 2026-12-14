from common import *
p=json.load(open(SP+r'\Heb\pmarks_Heb.json',encoding='utf-8'))
sign=set(p['sbl_variant_sites']); diff=set(p['rp_sbl_differences']); pil=set(p['rp_paragraph_starts'])
def short(v): return v[4:].replace('.',':')
def expand(s):
    # parse "1:8 and 1:12" lists, ranges not expected
    return set(re.findall(r'(\d+:\d+)',s))
res=[]
for r in rows:
    s,e=vs(r['span']); vl=VL[s:e+1]
    S=[short(v) for v in vl if v in sign]; D=[short(v) for v in vl if v in diff]; P=[short(v) for v in vl if v in pil]
    nxt=VL[e+1] if e+1<len(VL) else None
    print(r['decision_id'][-3:],r['span'][4:].replace('Heb.',''),'SIGN',S,'DIFF',D,'PIL',P,'next-pil',nxt and short(nxt) if nxt in pil else '-')
    dn=r['device_notes']
    sents=[x for x in re.split(r'(?<=\))\. ',dn) if re.search(r'sign site|sign verse',x) and not x.startswith('At ')]
    cl=set()
    for x in sents[:1]: cl|=expand(x)
    if sents and cl!=set(S): print('   !! SIGN claim',sorted(cl),'vs',S,'|',sents[0][:160])
    if not sents: print('   ?? no sign sentence; actual',S)
