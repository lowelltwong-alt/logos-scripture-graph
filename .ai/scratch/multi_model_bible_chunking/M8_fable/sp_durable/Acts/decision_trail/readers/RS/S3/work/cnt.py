import sys,re
sys.path.insert(0,"C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Acts/tools")
import acts_lib as L
p="C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Acts/Acts_rp.txt"
rows={}
for ln in open(p,encoding="utf-8"):
    ln=ln.rstrip("\n")
    parts=ln.split("\t")
    if len(parts)>=2: rows[parts[0]]=parts[1]
print(list(rows.items())[:2])
def find(pat):
    r=re.compile(pat,re.I)
    return [k for k,v in rows.items() if r.search(v)]
print("Ἡμεῖς δέ head", [k for k,v in rows.items() if re.match(r"\s*ἡμεῖς δ",v,re.I)])
print("μετὰ δὲ τὰς ἡμέρας ταύτας", find(r"μετὰ δὲ τὰς ἡμέρας ταύτας"))
print("καὶ νῦν ἰδού", find(r"καὶ νῦν ἰδού"))
print("τὰ νῦν", find(r"\bτὰ νῦν\b"))
