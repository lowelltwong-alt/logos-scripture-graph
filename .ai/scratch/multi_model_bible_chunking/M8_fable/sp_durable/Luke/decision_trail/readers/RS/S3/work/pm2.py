import json
p=json.load(open(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Luke\pmarks_Luke.json",encoding="utf-8"))
def inr(r):
    c,v=map(int,r.split(".")[1:])
    return (c,v)>=(18,29) and (c,v)<=(24,53)
def f(l): return " ".join(x.replace("Luke.","") for x in l if inr(x))
print("RP:",f(p["rp_paragraph_starts"]))
print("WEB:",f(p["web_paragraph_starts"]))
print("WEBmid:",f(p["web_paragraph_midverse"]))
print("RPmid:",{k:v for k,v in p["rp_paragraph_midverse"].items()})
print("footWEB:",{k:v for k,v in p["web_footnote_verses"].items() if inr(k)})
print("diffverses:",f(p["rp_sbl_differences"]))
