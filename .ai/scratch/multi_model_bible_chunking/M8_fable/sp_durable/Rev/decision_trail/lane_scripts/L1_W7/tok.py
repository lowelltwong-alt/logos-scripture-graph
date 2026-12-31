import importlib.util, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
spec = importlib.util.spec_from_file_location("rev_lib", SP + r"\Rev\tools\rev_lib.py")
rl = importlib.util.module_from_spec(spec); spec.loader.exec_module(rl)
wit = rl.load_witnesses()
for ref in sys.argv[1:]:
    c, v = map(int, ref.split(":"))
    toks = wit["rp"][(c, v)].split()
    print(ref, " ".join(f"{i}={t}" for i, t in enumerate(toks[:14])))
