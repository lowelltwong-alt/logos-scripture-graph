import json
B = r"C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Rom/"
pm = json.load(open(B+"pmarks_Rom.json", encoding="utf-8"))
def k(r):
    _, c, v = r.split("."); return (int(c), int(v))
inr = lambda r: (2,16) <= k(r) <= (4,1)
print("signs:", {r: v for r, v in pm["sbl_variant_sites"].items() if inr(r)})
d = json.load(open(B+"rom_device_inventory.json", encoding="utf-8"))
f = d["formulae"]
print("formulae type", type(f), len(f))
first = next(iter(f.items())) if isinstance(f, dict) else f[0]
print("sample:", json.dumps(first, ensure_ascii=False)[:600])
csc = d["citation_sweep_constants"]
print("csc keys:", list(csc.keys())[:60])
print("attribution:", json.dumps(d["attribution"], ensure_ascii=False))
