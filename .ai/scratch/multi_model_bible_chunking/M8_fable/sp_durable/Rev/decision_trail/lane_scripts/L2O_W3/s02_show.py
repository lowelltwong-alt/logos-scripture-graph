import json, sys
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W3\work"
rows = [json.loads(l) for l in open(W + r"\W3_rows.jsonl", encoding="utf-8") if l.strip()]
r = rows[int(sys.argv[1])]
for k, v in r.items():
    if isinstance(v, str):
        print("##", k, "::", v)
    elif isinstance(v, list):
        print("##", k, "[%d]" % len(v))
        for i, x in enumerate(v):
            print("  [%d]" % i, json.dumps(x, ensure_ascii=False) if not isinstance(x, str) else x)
    else:
        print("##", k, "::", json.dumps(v, ensure_ascii=False))
