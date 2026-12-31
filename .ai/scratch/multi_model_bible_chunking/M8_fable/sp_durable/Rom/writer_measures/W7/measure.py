import sys, json
sys.dont_write_bytecode=True
sys.stdout.reconfigure(encoding="utf-8")
SP=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
sys.path.insert(0, SP+r"\Rom\tools")
import rom_lib as R
w=R.load_witnesses(); rp=w["rp"]
order=[(c,v) for c in sorted(R.LAST_VERSE) for v in range(1,R.LAST_VERSE[c]+1)]
rng=order[order.index((11,32)):order.index((14,1))+1]
stems={"kak":"κακ","agath":"αγαθ","poner":"πονηρ","opheil":"οφειλ","nom":"νομ","pler":"πληρ","agap":"αγαπ","endy":"ενδυ","hemer":"ημερ","nyx":"νυξ","exous":"εξουσι","hypotass":"υποτασσ","phron":"φρον","charis":"χαρι","soma":"σωμα","mel":"μελ","diok":"διωκ","allel":"αλληλ","orge":"οργη","phob":"φοβ","doxa":"δοξ","pant":"παντ","thusia":"θυσι","eulog":"ευλογ","kair":"καιρ"}
out={}
for k,s in stems.items():
    out[k]=["%d:%d"%x for x in rng if any(t.startswith(s) for t in R.skeleton(rp[x]).split())]
# opening word of each verse (skeleton) and finite-imperative-ish heads not measured; record first two skeleton tokens
out["heads"]={"%d:%d"%x:" ".join(R.skeleton(rp[x]).split()[:2]) for x in rng}
# second person plural imperative endings -ετε/-εσθε/-ατε at word level (a crude ending sweep, not morphology)
import re
out["ends_ete_esthe"]={"%d:%d"%x:[t for t in R.skeleton(rp[x]).split() if re.search(r"(ετε|εσθε|ασθε|ατε|οτε)$",t)] for x in rng}
out["ending_ontes"]={"%d:%d"%x:len([t for t in R.skeleton(rp[x]).split() if re.search(r"(οντες|ουντες|ωντες|μενοι)$",t)]) for x in rng}
json.dump(out,open("measure_out.json","w",encoding="utf-8"),ensure_ascii=False,indent=0)
for k,v in out.items():
    if k not in ("heads","ends_ete_esthe"): print(k,v)
print(out["heads"]); print({k:v for k,v in out["ends_ete_esthe"].items() if v})
