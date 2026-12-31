import json, collections
p = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev\review\extracts\W2_word_study.v1.jsonl"
n = 0; kinds = collections.Counter(); first = {}
with open(p, encoding="utf-8") as f:
    for i, l in enumerate(f):
        d = json.loads(l)
        if i == 0:
            print("HEADER", json.dumps(d, ensure_ascii=False)[:2200]); continue
        k = "word" if "id" in d else "lemma" if "key" in d else str(list(d)[:4])
        kinds[(k, d.get("witness") or d.get("w") or "")] += 1
        if (k, d.get("witness") or "") not in first:
            first[(k, d.get("witness") or "")] = d
print(kinds)
def trunc(x, d=0):
    if isinstance(x, dict): return {k: trunc(v, d + 1) for k, v in x.items()}
    if isinstance(x, list): return [trunc(v, d + 1) for v in x[:2]] + (["...%d" % len(x)] if len(x) > 2 else [])
    if isinstance(x, str) and len(x) > 110: return x[:110] + "..."
    return x
for k, d in first.items():
    print("\n##", k, json.dumps(trunc(d), ensure_ascii=False)[:3600])
