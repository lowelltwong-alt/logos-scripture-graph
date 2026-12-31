import json,sys
p=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Matt\pmarks_Matt.json"
d=json.load(open(p,encoding='utf-8'))
rp=set(d['rp_paragraph_starts']);wb=set(d['web_paragraph_starts']);wm=set(d['web_paragraph_midverse']);sv=d['sbl_variant_sites'];df=set(d['rp_sbl_differences']);fn=d['web_footnote_verses']
a,b=sys.argv[1],sys.argv[2]
def key(s):
    c,v=s.split(':');return (int(c),int(v))
import itertools
refs=set(list(rp)+list(wb)+list(wm)+list(sv)+list(df)+list(fn))
out=[]
for r in sorted(refs,key=lambda r:tuple(map(int,r.split('.')[1:]))):
    c,v=map(int,r.split('.')[1:])
    if key(a)<=(c,v)<=key(b):
        out.append("%d:%d rp%s web%s%s sbl%s df%s fn%s"%(c,v,'P' if r in rp else '-','P' if r in wb else '-','m' if r in wm else '',','.join(sv[r]) if r in sv else '-', 'Y' if r in df else '-', fn.get(r,'-')))
print("\n".join(out))
