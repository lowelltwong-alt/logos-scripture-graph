import json
SP=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Matt"
pm=json.load(open(SP+r"\pmarks_Matt.json",encoding="utf-8"))
def inr(r):
    r=str(r).replace("Matt.","").replace(".",":"); c=int(r.split(":")[0]); v=int(r.split(":")[1].split()[0]); return c<=4 or (c==5 and v<=2)
for k in ("rp_paragraph_starts","web_paragraph_starts","web_paragraph_midverse","rp_sbl_differences"):
    print(k,[x for x in pm[k] if inr(x if isinstance(x,str) else x.get("verse",x.get("ref")))])
print("rp_mid",pm["rp_paragraph_midverse"])
print("sbl_sites",{k:v for k,v in pm["sbl_variant_sites"].items() if inr(k)})
print("fn",{k:v for k,v in pm["web_footnote_verses"].items() if inr(k)})
inv=json.load(open(SP+r"\matt_device_inventory.json",encoding="utf-8"))
print(list(inv.keys()))
print(inv["attribution"])
fk=[k for k in inv if isinstance(inv[k],dict) and "biblos_geneseos" in inv[k]]
print(fk)
forms=inv[fk[0]]
for k,f in forms.items():
    if f["family"] in("rom_control",): continue
    vs=[v for v in f["verses_rp"] if inr(v)]; ss=[v for v in f["verses_sbl"] if inr(v)]
    if vs or ss: print(f["family"],k,f["count_rp"],f["count_sbl"],vs, "" if vs==ss else ("SBL",ss), f["pattern"] if "pattern" in f else "")
