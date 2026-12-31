import sys, json, re
sys.dont_write_bytecode=True
sys.stdout.reconfigure(encoding="utf-8")
SP=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
sys.path.insert(0, SP+r"\Rom\tools")
import rom_lib as R
rp=R.load_witnesses()["rp"]
vs=[(12,v) for v in range(9,22)]
o={"%d:%d"%x:[t for t in R.skeleton(rp[x]).split() if re.search(r"(οντεσ|ουντεσ|ωντεσ|μενοι|ντεσ)$",t)] for x in vs}
o2={"%d:%d"%x:[t for t in R.skeleton(rp[x]).split() if re.search(r"(ειτε|εσθε|ετε|ατε|ου|ε|α)$",t) and t in ("ευλογειτε","καταρασθε","γινεσθε","δοτε","ψωμιζε","ποτιζε","νικα")] for x in vs}
json.dump({"participle_endings_12_9_21":o,"imperative_tokens_12_9_21":o2},open("measure2_out.json","w",encoding="utf-8"),ensure_ascii=False)
print(o); print(o2)
