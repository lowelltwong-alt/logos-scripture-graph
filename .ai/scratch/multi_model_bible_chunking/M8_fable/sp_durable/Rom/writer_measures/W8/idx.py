import sys, importlib.util
TOOLS=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rom\tools"
spec=importlib.util.spec_from_file_location("rom_lib", TOOLS+r"\rom_lib.py"); rl=importlib.util.module_from_spec(spec); sys.modules["rom_lib"]=rl; spec.loader.exec_module(rl)
w=rl.load_witnesses()
want=[(13,14),(14,1),(14,3),(14,4),(14,5),(14,6),(14,9),(14,10),(14,11),(14,12),(14,13),(14,14),(14,15),(14,16),(14,19),(14,20),(14,22),(14,23),(14,24),(14,26),(15,1),(15,3),(15,4),(15,5),(15,6),(15,7),(15,8),(15,9),(15,10),(15,11),(15,12),(15,13),(15,14),(15,15),(15,17),(15,21),(15,22)]
for f in ("rp","sbl"):
  for k in want:
    t=w[f].get(k)
    if t is None: continue
    if f=="sbl" and k not in [(14,4),(14,6),(14,9),(14,10),(14,12),(14,15),(14,22),(15,8),(15,15),(15,7)]: continue
    print(f,"%d:%d"%k," ".join("%d=%s"%(i,x) for i,x in enumerate(t.split(" "))))
