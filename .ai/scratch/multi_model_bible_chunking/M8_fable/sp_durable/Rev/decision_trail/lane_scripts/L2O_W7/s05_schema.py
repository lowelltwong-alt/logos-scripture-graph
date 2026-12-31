import json, collections
P = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev\review\extracts\W7_word_study.v1.jsonl"
def short(v, n=150):
    s = json.dumps(v, ensure_ascii=False); return s if len(s) <= n else s[:n] + f"...<{len(s)}>"
kinds = collections.Counter(); seen = set()
with open(P, encoding="utf-8") as f:
    for i, l in enumerate(f):
        o = json.loads(l)
        if i == 0:
            print("HEADER", {k: short(v, 260) for k, v in o.items()}); continue
        k = tuple(sorted(o.keys()));
        kk = (o.get("kind") or o.get("row") or o.get("type") or ("word" if "id" in o else "lemma"), o.get("witness") or o.get("wit"))
        kinds[kk] += 1
        if kk not in seen:
            seen.add(kk); print("\n==", i, kk)
            for a, b in o.items(): print("  ", a, "=", short(b, 420))
print(kinds)
