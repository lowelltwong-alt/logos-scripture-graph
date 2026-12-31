import json, sys
d = json.load(open(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev\review\landed\ruling_PB_W3.json", encoding="utf-8"))
for k in sys.argv[1].split(","):
    print("##", k); v = d[k]
    if isinstance(v, list):
        for x in v: print("-", json.dumps(x, ensure_ascii=False) if not isinstance(x, str) else x)
    else: print(json.dumps(v, ensure_ascii=False))
