import json
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
dev = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
f = dev["formulae"]
k0 = next(iter(f))
print("formula entry keys:", list(f[k0].keys()))
print("sample:", json.dumps(f[k0], ensure_ascii=False)[:900])
csc = dev["citation_sweep_constants"]
print("family_members type", type(csc["family_members"]).__name__, json.dumps(csc["family_members"], ensure_ascii=False)[:1500])
print("family_role", json.dumps(csc["family_role"], ensure_ascii=False)[:1200])
print("csc keys:", [k for k in csc.keys() if k.endswith("_PAIRS") and "SBL_ONLY" not in k])
wd = json.load(open(SP + r"\Rev\rev_web_departures.v1.json", encoding="utf-8"))
print("dep provenance_tier:", wd.get("provenance_tier"))
for d in wd["departure_list"]:
    if d.get("ref", "").startswith(("Rev.14.", "Rev.15.", "Rev.16.")):
        print("DEP", json.dumps(d, ensure_ascii=False)[:600])
