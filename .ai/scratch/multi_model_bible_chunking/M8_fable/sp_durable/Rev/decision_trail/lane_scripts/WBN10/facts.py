import json, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
def inr(ref):
    m = re.match(r"Rev\.(\d+)\.(\d+)$", ref)
    if not m:
        return False
    c, v = int(m.group(1)), int(m.group(2))
    return (c == 21 and v >= 8) or c == 22
def key(ref):
    m = re.match(r"Rev\.(\d+)\.(\d+)$", ref)
    return (int(m.group(1)), int(m.group(2)))
p = json.load(open(SP + r"\Rev\pmarks_Rev.json", encoding="utf-8"))
print("RP pilcrow starts 21:8-22:21:", [r for r in p["rp_paragraph_starts"] if inr(r)])
print("RP midverse in range:", [r for r in p["rp_paragraph_midverse"] if inr(r)])
print("WEB para starts:", [r for r in p["web_paragraph_starts"] if inr(r)])
print("WEB para midverse:", [r for r in p["web_paragraph_midverse"] if inr(r)])
print("SBL sign verses:", [r for r in p["sbl_variant_sites"] if inr(r)])
print("RP/SBL diff verses:", [r for r in p["rp_sbl_differences"] if inr(r)])
d = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
hits = {}
for k, v in d["formulae"].items():
    refs = sorted(set(r for r in re.findall(r"Rev\.\d+\.\d+", json.dumps(v)) if inr(r)), key=key)
    if refs:
        hits[k] = refs
for k, v in hits.items():
    print("  formula", k, v)
f0 = d["formulae"]["deuro_deixo_soi"] if "deuro_deixo_soi" in d["formulae"] else None
print("entry fields (deuro_deixo_soi):", list(f0.keys()) if isinstance(f0, dict) else type(f0))
w = json.load(open(SP + r"\Rev\rev_web_departures.v1.json", encoding="utf-8"))
print("departures:", [x["ref"] for x in w["departure_list"]])
if "--rp" in sys.argv:
    for l in open(SP + r"\Rev\Rev_rp.txt", encoding="utf-8").read().split("\n"):
        ref = l.split("\t")[0]
        if inr(ref):
            print(l)
