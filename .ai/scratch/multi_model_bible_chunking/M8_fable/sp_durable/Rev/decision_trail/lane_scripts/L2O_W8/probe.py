import json, sys
S = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev"
def short(o, n=300):
    s = json.dumps(o, ensure_ascii=False)
    return s[:n]
pm = json.load(open(S + r"\pmarks_Rev.json", encoding="utf-8"))
print("PMARKS keys:", list(pm.keys()))
for k, v in pm.items():
    if isinstance(v, dict):
        print(" ", k, "dict keys sample:", list(v.keys())[:8])
        for kk, vv in v.items():
            if isinstance(vv, (list, dict)):
                print("    ", kk, type(vv).__name__, len(vv), short(vv, 200))
            else:
                print("    ", kk, short(vv, 150))
    else:
        print(" ", k, type(v).__name__, short(v, 200))
dev = json.load(open(S + r"\rev_device_inventory.json", encoding="utf-8"))
print("DEV keys:", list(dev.keys()))
for k, v in dev.items():
    print(" ", k, type(v).__name__, short(v, 250))
dep = json.load(open(S + r"\rev_web_departures.v1.json", encoding="utf-8"))
print("DEP keys:", list(dep.keys()) if isinstance(dep, dict) else type(dep))
s = json.dumps(dep, ensure_ascii=False)
import re
for m in re.finditer(r'\{[^{}]*"(?:Rev\.)?1[789][.:][0-9]+[^{}]*\}', s):
    print(" DEP hit:", m.group(0)[:300])
# extract
f = open(S + r"\review\extracts\W8_word_study.v1.jsonl", encoding="utf-8")
hdr = json.loads(f.readline())
print("EXTRACT header:", short(hdr, 1500))
kinds = {}
samples = {}
for line in f:
    r = json.loads(line)
    k = r.get("kind") or r.get("type") or ("lemma" if "key" in r and "id" not in r else "word")
    kinds[k] = kinds.get(k, 0) + 1
    if k not in samples:
        samples[k] = r
print("EXTRACT kinds:", kinds)
for k, r in samples.items():
    print(" SAMPLE", k, short(r, 1500))
