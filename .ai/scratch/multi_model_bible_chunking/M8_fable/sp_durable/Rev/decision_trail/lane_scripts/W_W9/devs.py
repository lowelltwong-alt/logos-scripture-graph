import sys, json, re
sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
d = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
csc = d["citation_sweep_constants"]
role = csc["family_role"]
lo, hi = (19, 9), (21, 10)
print("attribution:", json.dumps(d["attribution"], ensure_ascii=False))
print("top keys:", sorted(d.keys()))
print("csc keys sample:", [k for k in csc if not k.endswith("_PAIRS")])
for f in sorted(role):
    ps = sorted(tuple(x) for x in csc.get(f + "_PAIRS", []))
    sb = sorted(tuple(x) for x in csc.get(f + "_SBL_ONLY_PAIRS", []))
    inr = [p for p in ps if lo <= p <= hi]
    sbr = [p for p in sb if lo <= p <= hi]
    if inr or sbr:
        print(f, role[f], "RP:", " ".join("%d:%d" % p for p in inr), "| SBLonly:", " ".join("%d:%d" % p for p in sbr),
              "| members:", csc["family_members"].get(f))
