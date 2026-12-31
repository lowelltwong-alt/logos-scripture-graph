import sys, json
sys.dont_write_bytecode=True
sys.stdout.reconfigure(encoding="utf-8")
SP=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
sys.path.insert(0, SP+r"\Rom\tools")
import rom_lib as R
w=R.load_witnesses(); pm=R.load_pmarks()
order=[(c,v) for c in sorted(R.LAST_VERSE) for v in range(1,R.LAST_VERSE[c]+1)]
rng=order[order.index((11,32)):order.index((14,1))+1]
def k(x): return "Rom.%d.%d"%x
for x in rng:
    print("==",x, "DIFF" if k(x) in pm["rp_sbl_differences"] else "", "SIGN" if k(x) in pm["sbl_variant_sites"] else "")
    print(" RP ",w["rp"][x]); print(" SB ",w["sbl"].get(x)); print(" WEB",w["web"][x])
print("keys",list(pm.keys()))
for key in pm:
    v=pm[key]
    if isinstance(v,list):
        hits=[e for e in v if any((k(x) in json.dumps(e,ensure_ascii=False)) for x in rng)]
        if hits: print(key, json.dumps(hits,ensure_ascii=False)[:1500])
    elif isinstance(v,dict):
        hits={a:b for a,b in v.items() if any(k(x)==a for x in rng)}
        if hits: print(key, json.dumps(hits,ensure_ascii=False)[:1500])
