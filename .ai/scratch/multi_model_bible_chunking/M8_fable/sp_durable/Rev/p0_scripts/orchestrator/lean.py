import json, subprocess
W = r"C:\wt\logos-t423-m8-fable"; P = "origin/main:.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/"
for b in ("Amos", "Gal"):
    for f in ("review.json", "confirm.json"):
        j = json.loads(subprocess.run(["git", "-C", W, "show", P + b + "/" + f], capture_output=True).stdout.decode("utf-8")); print(b, f, {k: (len(v) if isinstance(v, (list, dict)) else str(v)[:60]) for k, v in j.items()} if isinstance(j, dict) else len(j))
        v = next((v for v in (j.values() if isinstance(j, dict) else [j]) if isinstance(v, list) and v and isinstance(v[0], dict)), None)
        if v: print("   first item:", json.dumps(v[0], ensure_ascii=False)[:420])
