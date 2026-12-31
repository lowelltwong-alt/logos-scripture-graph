import sys, json
sys.dont_write_bytecode = True
import importlib.util
P = r"C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Rom/tools/rom_lib.py"
spec = importlib.util.spec_from_file_location("rom_lib", P); R = importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
w = R.load_witnesses()
vs = [(2,16)] + [(2,v) for v in range(17,30)] + [(3,v) for v in range(1,32)] + [(4,1)]
pm = R.load_pmarks()
diff = set(pm["rp_sbl_differences"]); sig = set(pm["sbl_variant_sites"])
rpp = pm.get("rp_paragraph_starts"); webp = pm.get("web_paragraph_starts")
print("pmarks keys:", list(pm.keys()))
for c,v in vs:
    r = "Rom.%d.%d"%(c,v)
    tags = []
    if r in diff: tags.append("DIFF")
    if r in sig: tags.append("SIGN")
    print("== %d:%d %s" % (c,v," ".join(tags)))
    print(" RP :", w["rp"][(c,v)])
    print(" SBL:", w["sbl"].get((c,v)))
    print(" WEB:", w["web"][(c,v)])
