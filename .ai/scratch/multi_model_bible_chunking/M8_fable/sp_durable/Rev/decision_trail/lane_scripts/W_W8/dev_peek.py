import json
SP=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
d=json.load(open(SP+r"\Rev\rev_device_inventory.json",encoding="utf-8"))
print("TOP", list(d.keys()))
print("ATTR", json.dumps(d["attribution"],ensure_ascii=False))
csc=d["citation_sweep_constants"]
role=csc["family_role"]
print("FAMILIES", sorted(role))
rng=[(16,v) for v in range(17,22)]+[(17,v) for v in range(1,19)]+[(18,v) for v in range(1,25)]+[(19,v) for v in range(1,13)]
hits={}
for f in role:
    for x in csc[f+"_PAIRS"]:
        if tuple(x) in rng: hits.setdefault(tuple(x),[]).append(f)
    for x in csc.get(f+"_SBL_ONLY_PAIRS",[]):
        if tuple(x) in rng: hits.setdefault(tuple(x),[]).append(f+"(SBL_ONLY)")
for x in rng:
    if x in hits: print("%d:%d"%x, hits[x])
print("family_members for hit families:")
fams=set(f.split("(")[0] for v in hits.values() for f in v)
for f in sorted(fams):
    mems=csc["family_members"][f]
    print(f, role[f], mems)
    for m in mems:
        fm=d["formulae"][m]
        print("   ",m, fm.get("pattern_kind"), json.dumps(fm.get("pattern"),ensure_ascii=False)[:200])
