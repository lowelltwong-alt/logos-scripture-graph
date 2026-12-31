"""Marks, signs, differences, device hits for Acts 1:1-3:1. Inputs: pmarks_Acts.json, acts_device_inventory.json, strategy_plan_Acts.json"""
import json
from wit import *
def kr(r):
    if isinstance(r,dict): r=r.get("ref") or r.get("verse")
    if isinstance(r,(list,tuple)): return tuple(r)
    return tuple(int(x) for x in (r.split(":") if ":" in r else r.split(".")[1:3]))
lo,hi=(1,1),(3,1)
def pick(l): return ["%d:%d"%kr(x) for x in l if lo<=kr(x)<=hi]
out={}
for k in ("rp_paragraph_starts","rp_paragraph_midverse","web_paragraph_starts","web_paragraph_midverse","sbl_variant_sites","rp_sbl_differences"):
    out[k]=pick(PM[k])
fn=[k for k in PM if "foot" in k.lower()]
for k in fn: out[k]=pick(PM[k])
d=set(out["rp_sbl_differences"]); s=set(out["sbl_variant_sites"])
out["no_diff"]=[ "%d:%d"%k for k in sorted(A.WEB_VERSES) if lo<=k<=hi and "%d:%d"%k not in d]
out["no_sign"]=[ "%d:%d"%k for k in sorted(A.WEB_VERSES) if lo<=k<=hi and "%d:%d"%k not in s]
del out["rp_sbl_differences"]; del out["sbl_variant_sites"]
inv=json.load(open(SP+r"\Acts\acts_device_inventory.json",encoding="utf-8"))
csc=inv["citation_sweep_constants"]
dev={}
for k,v in csc.items():
    if k.endswith("_PAIRS"):
        p=pick(v)
        if p: dev[k]=p
out["dev"]=dev; out["attr"]=inv["attribution"]
plan=json.load(open(SP+r"\Acts\strategy_plan_Acts.json",encoding="utf-8"))
out["part"]=[p for p in plan["parts"] if p["id"]=="W01"]; out["parents"]=[p for p in plan["parents"] if p["id"] in("P01","P02","P03")]
out["cal"]=plan["cal_no_onset"]
out["scr"]=[t for t in plan["scrutiny_targets"] if json.dumps(t).find("1:1")>=0 or json.dumps(t).find("2:1")>=0][:2]
out["dri"]=[(x if isinstance(x,str) else {k:str(v)[:200] for k,v in x.items()}) for x in plan["device_review_items"]]
json.dump(out,open("facts.json","w",encoding="utf-8",newline="\n"),ensure_ascii=False,indent=1)
for k,v in out.items(): print(k,":",json.dumps(v,ensure_ascii=False)[:1100])
