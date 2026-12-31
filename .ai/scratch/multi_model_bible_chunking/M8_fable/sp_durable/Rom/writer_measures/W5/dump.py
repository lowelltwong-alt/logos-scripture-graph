import sys, json
sys.dont_write_bytecode = True
sys.path.insert(0, r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rom\tools")
import rom_lib as R
w = R.load_witnesses()
rng = [(8, v) for v in range(17, 40)] + [(9, v) for v in range(1, 31)]
pm = R.load_pmarks()
def S(k): return "Rom.%d.%d" % k
diff = set(pm["rp_sbl_differences"]); signs = set(pm["sbl_variant_sites"])
rpp = pm.get("rp_paragraph_starts"); webp = pm.get("web_paragraph_starts")
print("pmarks keys:", list(pm.keys()))
for k in rng:
    tags = []
    s = S(k)
    if s in diff: tags.append("DIFF")
    if s in signs: tags.append("SIGN")
    print("==", "%d:%d" % k, " ".join(tags))
    print(" RP :", w["rp"][k]); print(" SBL:", w["sbl"].get(k)); print(" WEB:", w["web"][k])
