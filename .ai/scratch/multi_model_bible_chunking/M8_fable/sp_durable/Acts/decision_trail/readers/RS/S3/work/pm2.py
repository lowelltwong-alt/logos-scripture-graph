import json
p="C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Acts/pmarks_Acts.json"
d=json.load(open(p,encoding="utf-8"))
def inr(r):
    c,v=map(int,r.split('.')[1:])
    return (c,v)>=(19,31)
def f(k):
    return [r[5:] for r in d[k] if inr(r)]
print("RP starts",f("rp_paragraph_starts"))
print("RP mid",{r[5:]:v for r,v in d["rp_paragraph_midverse"].items() if inr(r)})
print("WEB starts",f("web_paragraph_starts"))
print("WEB mid",f("web_paragraph_midverse"))
print("RP-SBL diff",f("rp_sbl_differences"))
sv=d["sbl_variant_sites"]
print("SBL sign verses",[r[5:] for r in sv if inr(r)])
print("WEB fn",{r[5:]:v for r,v in d["web_footnote_verses"].items() if inr(r)})
