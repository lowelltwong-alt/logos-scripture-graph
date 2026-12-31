import json
B = r"C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Rom/"
def k(r):
    _, c, v = r.split("."); return (int(c), int(v))
inr = lambda r: (2,16) <= k(r) <= (4,1)
d = json.load(open(B+"rom_device_inventory.json", encoding="utf-8"))
for name, e in d["formulae"].items():
    rp = [r for r in e.get("verses_rp", []) if inr(r)]
    sb = [r for r in e.get("verses_sbl", []) if inr(r)]
    if rp or sb:
        print(name, "|", e["family"], "| rp", [r[4:] for r in rp], "| sbl", [r[4:] for r in sb], "| pos", {r[4:]: e.get("positions_rp", {}).get(r) for r in rp})
csc = d["citation_sweep_constants"]
for kk in csc:
    if kk.endswith("_PAIRS"):
        hits = [tuple(x) for x in csc[kk] if (2,16) <= tuple(x) <= (4,1)]
        if hits: print(kk, hits)
print("family_role:", json.dumps(csc["family_role"])[:900])
