import sys, json, importlib.util
TOOLS=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rom\tools"
spec=importlib.util.spec_from_file_location("rom_lib", TOOLS+r"\rom_lib.py"); rl=importlib.util.module_from_spec(spec); sys.modules["rom_lib"]=rl; spec.loader.exec_module(rl)
w=rl.load_witnesses(); web=rl.load_web_clean()
print("keys", list(w.keys()))
vs=[(13,14)]+[(14,v) for v in range(1,27)]+[(15,v) for v in range(1,23)]
for k in vs:
    print(f"== {k[0]}:{k[1]}")
    print(" RP :", w['rp'].get(k)); print(" SBL:", w['sbl'].get(k)); print(" WEB:", web.get(k))
