import json, collections
p=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\lexical_substrate\derived\Rev\rev_words.v1.jsonl"
L=[json.loads(l) for l in open(p,encoding="utf-8")]; print(len(L), collections.Counter(r.get("witness") for r in L)); print(list(L[0])); print(sum(bool((r.get("twin") or {}).get("value") if isinstance(r.get("twin"),dict) else r.get("twin")) for r in L))
