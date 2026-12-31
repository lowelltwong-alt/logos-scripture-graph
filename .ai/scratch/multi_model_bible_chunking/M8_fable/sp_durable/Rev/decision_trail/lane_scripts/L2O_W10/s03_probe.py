import json
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
def J(p): return json.load(open(SP + "\\" + p, encoding="utf-8"))
def short(x, n=300):
    s = json.dumps(x, ensure_ascii=False); return s[:n]
pm = J(r"Rev\pmarks_Rev.json")
print("PMARKS keys", list(pm.keys()))
for k, v in pm.items():
    print(" ", k, type(v).__name__, short(v, 220))
dv = J(r"Rev\rev_device_inventory.json")
print("DEVICE keys", list(dv.keys()))
for k, v in dv.items():
    print(" ", k, type(v).__name__, short(v, 200))
dep = J(r"Rev\rev_web_departures.v1.json")
print("DEP keys", list(dep.keys()) if isinstance(dep, dict) else type(dep))
s = json.dumps(dep, ensure_ascii=False)
import re
print("DEP refs in 21-22:", sorted(set(re.findall(r"Rev\.2[12]\.\d+", s))))
pl = J(r"Rev\strategy_plan_Rev.json")
print("PLAN keys", list(pl.keys()))
s = json.dumps(pl, ensure_ascii=False)
i = s.find("cal_no_onset"); print("cal_no_onset ctx:", s[i:i+600])
# extract header
with open(SP + r"\Rev\review\extracts\W10_word_study.v1.jsonl", encoding="utf-8") as f:
    hdr = json.loads(f.readline())
    print("EXTRACT header", short(hdr, 1500))
    kinds = {}
    first = {}
    for line in f:
        r = json.loads(line)
        k = r.get("kind") or r.get("type") or ("lemma" if "key" in r and "id" not in r else "word")
        kinds[k] = kinds.get(k, 0) + 1
        if k not in first: first[k] = r
    print("EXTRACT kinds", kinds)
    for k, r in first.items():
        print("FIRST", k, short(r, 1800))
