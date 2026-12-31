import json, sys
X, L = sys.argv[1:3]
for r in map(json.loads, open(X, encoding="utf-8")):
    if r.get("id") == "rp:Rev.1.4:13": print(r["token"], "twin:", json.dumps(r.get("twin"), ensure_ascii=False)[:200], "| keys", sorted(r)[:14])
for rr in json.load(open(L, encoding="utf-8"))["rows_checked"]:
    for x in rr.get("layer_recheck") or []:
        for l in x["layer_rows"]:
            if "1.4:13" in str(l.get("row")) and "null" in json.dumps(l): print(json.dumps(x, ensure_ascii=False)[:900])
