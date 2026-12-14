from common import *
import sys
b={x['decision_id']:x for x in rows(2)}
ids=[x['decision_id'] for x in ch()['rows_to_check']]
rp=verses('Heb_rp.txt'); sb=verses('Heb_sbl.txt')
def span(sp):
    m=re.match(r'Heb\.(\d+)\.(\d+)-Heb\.(\d+)\.(\d+)',sp); return [int(x) for x in m.groups()]
def vlist(sp):
    c1,v1,c2,v2=span(sp); out=[]
    for k in rp:
        c,v=[int(x) for x in k.split('.')[1:]]
        if (c,v)>=(c1,v1) and (c,v)<=(c2,v2): out.append(k)
    return out
F=['boundary_rationale','boundary_evidence_refs','strongest_rejected_alternative','observed_substrate_signals','device_notes','lxx_vs_mt','confidence_reason']
if __name__=='__main__':
    for i in sys.argv[1:]:
        r=b[i]
        print('=====',i,r['span'],r['unit_type'],r['confidence'],r['parent_collection'][:3],'|',r['literature_type_guess'])
        for f in F:
            v=r[f]
            if isinstance(v,list):
                print('['+f+']'); [print('  -',s) for s in v]
            else: print('['+f+']',v)
        print('tags',r['strong_or_hebrew_tags_used'])
