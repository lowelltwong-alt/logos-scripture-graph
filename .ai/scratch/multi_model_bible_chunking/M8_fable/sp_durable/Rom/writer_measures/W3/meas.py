import sys, importlib.util
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8")
T = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rom\tools")
spec = importlib.util.spec_from_file_location("rom_lib", T/"rom_lib.py"); R = importlib.util.module_from_spec(spec); sys.modules["rom_lib"]=R; spec.loader.exec_module(R)
w = R.load_witnesses(); rp = w["rp"]
order = [(c, v) for c in sorted(R.LAST_VERSE) for v in range(1, R.LAST_VERSE[c]+1)]
rng = lambda a,b: order[order.index(a):order.index(b)+1]
sk = lambda x: R.skeleton(x).split()
def hits(a,b,toks):
    return ["%d:%d"%x for x in rng(a,b) if any(t in sk(rp[x]) for t in toks)]
print("houtos 5:12-5:21", hits((5,12),(5,21),["ουτως"]))
print("hosper 5:12-5:21", hits((5,12),(5,21),["ωσπερ"]))
print("hos 5:12-5:21", hits((5,12),(5,21),["ως"]))
print("pollo mallon 5:1-5:21", ["%d:%d"%x for x in rng((5,1),(5,21)) if "πολλω μαλλον" in " ".join(sk(rp[x]))])
print("final words 5:6 5:8", sk(rp[(5,6)])[-1], sk(rp[(5,8)])[-1])
print("logiz- stem ch4", ["%d:%d"%x for x in rng((4,1),(4,25)) if any(t.startswith("λογι") or t.startswith("ελογι") for t in sk(rp[x]))])
print("abraam ch4", hits((4,1),(4,25),["αβρααμ"]))
print("first person plural 'hemas/hemon' 4:23-25", hits((4,23),(4,25),["ημας","ημων"]))
print("baptiz 6:1-6:14", ["%d:%d"%x for x in rng((6,1),(6,14)) if any("βαπτι" in t for t in sk(rp[x]))])
print("2pl hymeis/hymon 6:1-6:14", hits((6,1),(6,14),["υμεις","υμων","υμας"]))
print("hamartia 6:1-6:14", hits((6,1),(6,14),["αμαρτια","αμαρτιαν","αμαρτιασ","αμαρτιας"]))
print("kauch- 5:1-5:11", ["%d:%d"%x for x in rng((5,1),(5,11)) if any(t.startswith("καυχ") for t in sk(rp[x]))])
print("katallag 5:1-5:11", ["%d:%d"%x for x in rng((5,1),(5,11)) if any("καταλλα" in t or "κατηλλα" in t for t in sk(rp[x]))])
print("basileu 5:12-6:14", ["%d:%d"%x for x in rng((5,12),(6,14)) if any("βασιλευ" in t or "εβασιλευ" in t for t in sk(rp[x]))])
print("epaggel ch4", ["%d:%d"%x for x in rng((4,1),(4,25)) if any("επαγγελ" in t or "επηγγελ" in t for t in sk(rp[x]))])
print("peritom ch4", ["%d:%d"%x for x in rng((4,1),(4,25)) if any("περιτομ" in t for t in sk(rp[x]))])
print("nomos 4:13-4:16", ["%d:%d"%x for x in rng((4,13),(4,17)) if any(t.startswith("νομ") for t in sk(rp[x]))])
print("elpid 4:18 5:2 5:4 5:5", ["%d:%d"%x for x in rng((4,1),(5,21)) if any(t.startswith("ελπ") for t in sk(rp[x]))])
print("thanat 6:1-6:14", ["%d:%d"%x for x in rng((6,1),(6,14)) if any("θανατ" in t or "απεθαν" in t or "αποθαν" in t for t in sk(rp[x]))])
print("pistis ch4", ["%d:%d"%x for x in rng((4,1),(4,25)) if any(t.startswith("πιστ") or t.startswith("επιστ") for t in sk(rp[x]))])
