"""Which verses of 14:21-14:35 and 26:1-26:6 and 24:32-24:45 carry an RP pilcrow or a WEB paragraph start."""
import json
SP=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
pm=json.load(open(SP+r"\Matt\pmarks_Matt.json",encoding='utf-8'))
def cv(x):
    s=x if isinstance(x,str) else (x.get('ref') or x.get('web') or x.get('verse') or json.dumps(x)) if isinstance(x,dict) else str(x)
    return s.replace('Matt.','').replace('.',':')
rp=[cv(x) for x in pm['rp_paragraph_starts']]; web=[cv(x) for x in pm['web_paragraph_starts']]
print(rp[:3],web[:3],pm['web_paragraph_midverse'][:2])
def rng(c,a,b): return ['%d:%d'%(c,v) for v in range(a,b+1)]
for c,a,b in ((14,21,36),(24,31,46),(26,1,7)):
    print(c,a,b,'RP',[v for v in rng(c,a,b) if v in rp],'WEB',[v for v in rng(c,a,b) if v in web])
