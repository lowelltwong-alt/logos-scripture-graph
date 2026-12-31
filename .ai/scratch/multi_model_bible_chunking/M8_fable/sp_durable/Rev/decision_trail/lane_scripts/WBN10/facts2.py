import json
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
d = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
c = d["citation_sweep_constants"]
role = c.get("family_role") or {}
def inr(p):
    return isinstance(p, list) and len(p) == 2 and all(isinstance(x, int) for x in p) and ((p[0] == 21 and p[1] >= 8) or p[0] == 22)
for k, v in c.items():
    if k.endswith("_PAIRS") and isinstance(v, list):
        hit = [p for p in v if inr(p)]
        if hit:
            fam = k[:-6]
            print(fam, "role=", role.get(fam), hit)
for k in ("cal_no_onset", "CAL_NO_ONSET"):
    if k in c:
        print(k, json.dumps(c[k])[:300])
print("other keys with 'onset' or 'clos':", [k for k in c if "onset" in k.lower() or "clos" in k.lower()][:20])
