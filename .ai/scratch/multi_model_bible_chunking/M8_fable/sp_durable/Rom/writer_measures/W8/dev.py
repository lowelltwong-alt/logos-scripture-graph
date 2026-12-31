import json,re
SP=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rom"
pm=json.load(open(SP+r"\pmarks_Rom.json",encoding="utf-8"))
def inr(s):
    m=re.search(r"Rom\.(\d+)\.(\d+)",str(s))
    if not m: return False
    c,v=int(m.group(1)),int(m.group(2)); return (c==13 and v==14) or c==14 or (c==15 and v<=22)
print("SIGNS:",{k:v for k,v in pm["sbl_variant_sites"].items() if inr(k)})
print("FN:",{k:v for k,v in pm["web_footnote_verses"].items() if inr(k)})
di=json.load(open(SP+r"\rom_device_inventory.json",encoding="utf-8"))
print("DI keys:",list(di.keys()))
fk=di.get("formulae") or di.get("formula_keys") or {}
print(type(fk), len(fk))
def walk(name,e):
    vr=e.get("verses_rp") or []; vs=e.get("verses_sbl") or []
    hits=[x for x in vr if inr(x if str(x).startswith("Rom") else "Rom."+str(x).replace(":","."))]
    hs=[x for x in vs if inr(x if str(x).startswith("Rom") else "Rom."+str(x).replace(":","."))]
    if hits or hs: print(name, e.get("family"), "RP:",hits,"SBL:",hs, "| pattern:", str(e.get("pattern"))[:80])
if isinstance(fk,dict):
    for n,e in fk.items(): walk(n,e)
else:
    for e in fk: walk(e.get("key") or e.get("name"),e)
