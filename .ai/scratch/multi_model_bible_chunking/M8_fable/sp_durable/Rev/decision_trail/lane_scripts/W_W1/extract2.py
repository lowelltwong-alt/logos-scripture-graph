import json, sys, re
sys.dont_write_bytecode = True
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
inv = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
csc = inv["citation_sweep_constants"]
role = csc["family_role"]
print("top keys:", list(inv.keys()))
print("attribution:", inv["attribution"])
for f in sorted(role):
    ps = sorted(tuple(x) for x in csc[f + "_PAIRS"])
    ch1 = [x for x in ps if x[0] == 1 or (x[0] == 2 and x[1] <= 1)]
    if ch1:
        print("FAM", f, role[f], "ch1:", ch1, "members:", csc["family_members"][f])
# formulae entries that hit ch1 verses
fm = inv["formulae"]
for k, f in fm.items():
    hits = []
    for wkey in ("rp_verses", "verses_rp", "rp"):
        if wkey in f:
            hits = f[wkey]
            break
    s = json.dumps(f, ensure_ascii=False)
    if re.search(r'"Rev\.1\.\d+"|\[1, \d+\]', s):
        print("FORMULA", k, "keys:", list(f.keys())[:14])
        print("   pattern:", f.get("pattern"), "| rp_count:", f.get("rp_count"))
