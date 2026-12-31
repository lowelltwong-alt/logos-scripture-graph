import json
P = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev\review\extracts\W6_word_study.v1.jsonl"
def short(v, d=0):
    if isinstance(v, dict): return {k: short(x, d + 1) for k, x in v.items()} if d < 4 else "{..}"
    if isinstance(v, list): return [short(x, d + 1) for x in v[:2]] + (["...%d" % len(v)] if len(v) > 2 else [])
    if isinstance(v, str): return v[:90]
    return v
n = {}
first = {}
for i, l in enumerate(open(P, encoding="utf-8")):
    r = json.loads(l)
    if i == 0:
        print("HEADER", json.dumps(short(r), ensure_ascii=False)[:2500]); continue
    t = r.get("kind") or r.get("row_type") or r.get("type") or ("lemma" if "key" in r else "word")
    w = r.get("witness", "")
    n[(t, w)] = n.get((t, w), 0) + 1
    if (t, w) not in first:
        first[(t, w)] = 1
        print("\nROW", t, w, json.dumps(short(r), ensure_ascii=False)[:3500])
print(n)
