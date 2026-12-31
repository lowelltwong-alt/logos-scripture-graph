import json, collections
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
P = SP + r"\Rev\review\extracts\W3_word_study.v1.jsonl"
rows = [json.loads(l) for l in open(P, encoding="utf-8")]
print("lines", len(rows))
print("HEADER", json.dumps(rows[0], ensure_ascii=False)[:3000])
kinds = collections.Counter()
ex = {}
for r in rows[1:]:
    k = (r.get("kind") or r.get("type") or r.get("row_type") or "?", tuple(sorted(r.keys())))
    kinds[k] += 1
    ex.setdefault(k, r)
for k, n in kinds.items():
    print("\nKIND", n, k)
    r = ex[k]
    for kk, v in r.items():
        s = json.dumps(v, ensure_ascii=False)
        print("   ", kk, ":", s[:450])
