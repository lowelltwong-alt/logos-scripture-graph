from common import *
from show import vlist
R=rows(2)
pm=json.load(open(SP+r'\Heb\pmarks_Heb.json',encoding='utf-8'))
sites=set(pm['sbl_variant_sites']); dif=set(pm['rp_sbl_differences']); pil=set(pm['rp_paragraph_starts']); webp=set(pm['web_paragraph_starts'])
def cv(ref): return ref.replace('Heb.','').replace('.',':')
def expand(txt):
    # parse list like "1:2 and 1:3" or "2:7, 2:8 and 2:9" -> set
    return re.findall(r'\d+:\d+',txt)
out=[]
for r in R:
    vs=vlist(r['span'])
    exp=[cv(v) for v in vs if v in sites]
    dn=r['device_notes']
    m=re.search(r'sign sites? in the span:? ([^()]*?)\(',dn)
    if m:
        got=expand(m.group(1))
        ok = got==exp
        out.append((r['decision_id'][-3:],r['span'],'SIGN', 'OK' if ok else 'DIFF', got if not ok else '', exp if not ok else ''))
    else:
        out.append((r['decision_id'][-3:],r['span'],'SIGN','no-sentence', dn[:0], exp))
for o in out:
    if o[3]!='OK': print(o)
print(sum(1 for o in out if o[3]=='OK'),'ok of',len(out))
