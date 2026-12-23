from lib import *
import json,sys
p=json.load(open(SP+'pmarks_Heb.json',encoding='utf-8'))
d=json.load(open(SP+'heb_device_inventory.json',encoding='utf-8'))
c=d['citation_sweep_constants']
fam={k[:-6]:[f"{a}:{b}" for a,b in v] for k,v in c.items() if k.endswith('_PAIRS') and 'SBL_ONLY' not in k}
def pv(s):
    a,b=s.split('.')[1:3];return (int(a),int(b))
def rng(span):
    a,b=span.split('-');return pv(a),pv(b)
R=rows()
ids=[x['decision_id'] for x in json.load(open(SP+'review/changes_for_confirm.v2.json'))['rows_to_check']]
def inr(v,lo,hi):return lo<=pv(v)<=hi
for i in (sys.argv[1:] or ids):
    r=R[i];lo,hi=rng(r['span'])
    nxt=(hi[0],hi[1]+1)
    print(i,r['span'])
    print(' pilcrow(span+next):',[v for v in p['rp_paragraph_starts'] if lo<=pv(v)<=nxt])
    print(' web para:',[v for v in p['web_paragraph_starts'] if lo<=pv(v)<=nxt], 'mid',[v for v in p['web_paragraph_midverse'] if lo<=pv(v)<=hi])
    print(' sign sites:',[v for v in p['sbl_variant_sites'] if lo<=pv(v)<=hi],' diff:',[v for v in p['rp_sbl_differences'] if lo<=pv(v)<=hi],' fn:',[v for v in p['web_footnote_verses'] if lo<=pv(v)<=hi])
    print(' families:',{k:[x for x in v if lo<=tuple(map(int,x.split(':')))<=hi] for k,v in fam.items() if any(lo<=tuple(map(int,x.split(':')))<=hi for x in v)})
