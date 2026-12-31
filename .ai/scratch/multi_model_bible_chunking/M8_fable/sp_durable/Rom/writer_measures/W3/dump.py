import sys, json, importlib.util
from pathlib import Path
sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
T = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rom\tools")
spec = importlib.util.spec_from_file_location("rom_lib", T / "rom_lib.py"); R = importlib.util.module_from_spec(spec); sys.modules["rom_lib"]=R; spec.loader.exec_module(R)
B = T.parent
pm = R.load_pmarks(); w = R.load_witnesses()
dinv = json.loads((B/"rom_device_inventory.json").read_text(encoding="utf-8"))
csc = dinv["citation_sweep_constants"]
print("csc keys:", [k for k in csc if not k.endswith("_SBL_ONLY_PAIRS")][:60])
print("inv top keys:", list(dinv.keys()))
fams = {}
for k, v in csc.items():
    if k.endswith("_PAIRS") and not k.endswith("_SBL_ONLY_PAIRS"):
        for p in v: fams.setdefault(tuple(p), []).append(k[:-6])
# formulae-level hits
form_hits = {}
F = dinv.get("formulae") or dinv.get("formula_keys") or {}
if isinstance(F, dict):
    for key, ent in F.items():
        for vr in ent.get("verses_rp", []) if isinstance(ent, dict) else []:
            c, v = (int(x) for x in str(vr).replace("Rom.","").replace(":",".").split("."))
            form_hits.setdefault((c, v), []).append(key)
def k(r): return tuple(int(n) for n in r.split(".")[1:])
rpp = set(k(x) if isinstance(x,str) else k(x["ref"]) for x in pm["rp_paragraph_starts"])
webp = set(k(x) if isinstance(x,str) else k(x["ref"]) for x in pm["web_paragraph_starts"])
sv = pm["sbl_variant_sites"]
signs = {k(x if isinstance(x,str) else x.get("ref")) for x in (sv if isinstance(sv,list) else sv.keys())}
diff = {k(x if isinstance(x,str) else x.get("ref")) for x in pm["rp_sbl_differences"]}
order = [(c, v) for c in sorted(R.LAST_VERSE) for v in range(1, R.LAST_VERSE[c]+1)]
a, b = order.index((3,31)), order.index((6,15))
for x in order[a:b+1]:
    tags = []
    if x in rpp: tags.append("RPPIL")
    if x in webp: tags.append("WEBP")
    if x in signs: tags.append("SIGN")
    if x in diff: tags.append("DIFF")
    print("== %d:%d %s fam=%s form=%s" % (x[0], x[1], " ".join(tags), fams.get(x, []), form_hits.get(x, [])))
    print(" RP ", w["rp"][x]); print(" SB ", w["sbl"].get(x)); print(" WEB", w["web"][x])
