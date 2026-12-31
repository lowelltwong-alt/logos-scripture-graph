import json, os, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
WORK = os.path.dirname(os.path.abspath(__file__))
rp = dict(l.split("\t", 1) for l in open(os.path.join(SP, "Rev", "Rev_rp.txt"), encoding="utf-8").read().splitlines() if "\t" in l)
ci = json.load(open(os.path.join(WORK, "class_ids.v1.json"), encoding="utf-8"))
s = ci["C053"]["sentence"]
m = re.search(r"finds the phrase (\S+ \S+) \(rp:Rev\.9\.5\)", s)
ph = m.group(1)
hits = [k for k, v in rp.items() if ph in v]
print("phrase copied from C053 found in RP verses:", hits)
print("class C ids", sum(1 for i in ci if i[0] == "C"), "class S ids", [i for i in ci if i[0] == "S"])
