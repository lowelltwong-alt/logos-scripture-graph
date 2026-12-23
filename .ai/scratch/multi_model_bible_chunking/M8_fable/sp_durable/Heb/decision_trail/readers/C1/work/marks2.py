from marks import *
import sys
def rng(s):
    # expand c:v and ranges like 2:10-2:13 ; return set of "c:v" mentions as list
    return re.findall(r'\d+:\d+',s)
def allv():
    return [cv(k) for k in json.load(open(SP+r'\Heb\Heb_rp.txt.json')) ] if False else None
only=set(sys.argv[1:])
for r in R:
    if only and r['decision_id'][-3:] not in only: continue
    vs=[cv(v) for v in vlist(r['span'])]
    S=[cv(v) for v in vs if 'Heb.'+v.replace(':','.') in sites]
    D=[v for v in vs if 'Heb.'+v.replace(':','.') in dif]
    P=[v for v in vs if 'Heb.'+v.replace(':','.') in pil]
    txt=' '.join(str(x) if not isinstance(x,list) else ' '.join(x) for k,x in r.items() if k in ('boundary_rationale','boundary_evidence_refs','strongest_rejected_alternative','observed_substrate_signals','device_notes','confidence_reason'))
    sents=re.split(r'(?<=[\.\)])\s+(?=[A-Z"])',txt)
    print('###',r['decision_id'][-3:],r['span'],'| signs',S,'| diff',D,'| pilcrow in span',P)
    for s in sents:
        if re.search(r'\bsigns?\b|sign sites?|difference verses?|pilcrow',s) and not re.search(r'signal',s.replace('signs','')) :
            print('   -',s[:300])
