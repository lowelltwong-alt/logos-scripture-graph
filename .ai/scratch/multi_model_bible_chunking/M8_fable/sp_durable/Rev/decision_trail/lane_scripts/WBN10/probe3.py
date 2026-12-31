import json, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
def inr(ref):
    m = re.match(r"Rev\.(\d+)\.(\d+)$", ref)
    c, v = int(m.group(1)), int(m.group(2))
    return (c == 21 and v >= 8) or c == 22
d = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
for k, v in d["formulae"].items():
    refs = sorted(set(r for r in re.findall(r"Rev\.\d+\.\d+", json.dumps(v)) if inr(r)))
    if refs:
        meta = {kk: vv for kk, vv in v.items() if not isinstance(vv, (list, dict))} if isinstance(v, dict) else {}
        print(k, refs, "|", json.dumps(meta, ensure_ascii=False)[:230])
print("---- extract")
n = 0
kinds = {}
with open(SP + r"\Rev\review\extracts\W10_word_study.v1.jsonl", encoding="utf-8") as f:
    for i, line in enumerate(f):
        j = json.loads(line)
        if i == 0:
            print("header keys:", list(j.keys())[:20])
            continue
        sig = tuple(sorted(j.keys()))[:40]
        if sig not in kinds:
            kinds[sig] = 0
            print("row kind keys:", list(j.keys())[:40])
            print("   sample:", json.dumps(j, ensure_ascii=False)[:500])
        kinds[sig] += 1
print("kinds:", list(kinds.values()))
