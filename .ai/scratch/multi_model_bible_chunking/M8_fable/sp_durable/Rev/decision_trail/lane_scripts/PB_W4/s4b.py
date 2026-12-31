import os, json
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
pm = json.load(open(os.path.join(SP, "Rev", "pmarks_Rev.json"), encoding="utf-8"))
print(str(pm["sbl_variant_note"])[:600])
for ln in open(os.path.join(SP, "Rev", "Rev_sbl.txt"), encoding="utf-8").read().split("\n"):
    if ln.startswith("Rev.6.2\t"):
        print(ln); print(sorted({hex(ord(c)) for c in ln if ord(c) >= 0x2000}))
print(pm["sbl_variant_sites"].get("Rev.6.2"))
