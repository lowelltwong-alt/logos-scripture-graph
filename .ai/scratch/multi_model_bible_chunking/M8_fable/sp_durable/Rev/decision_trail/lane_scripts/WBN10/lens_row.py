"""lens_row.py <lens> <row id> <key> [maxchars] [filter] : print one key of one rows_checked entry, compactly.
For key layer_recheck, drop the token and layer_rows lists so the claims and verdicts show."""
import json, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
lens, row, key = sys.argv[1], sys.argv[2], sys.argv[3]
mx = int(sys.argv[4]) if len(sys.argv) > 4 else 1500
flt = sys.argv[5] if len(sys.argv) > 5 else None
j = json.load(open(SP + r"\Rev\review\landed\lens_%s_W10.json" % lens, encoding="utf-8"))
rc = j["rows_checked"]
items = rc if isinstance(rc, list) else [dict(v, _k=k) if isinstance(v, dict) else {"_k": k, "v": v} for k, v in rc.items()]
for e in items:
    if row not in json.dumps(e, ensure_ascii=False)[:400]:
        continue
    if key == "KEYS":
        print(list(e.keys()))
        continue
    v = e.get(key)
    if key == "layer_recheck" and isinstance(v, list):
        out = []
        for n, c in enumerate(v):
            if isinstance(c, dict):
                c = {k: x for k, x in c.items() if k not in ("tokens", "layer_rows")}
            s = json.dumps(c, ensure_ascii=False)
            if flt and flt not in s:
                continue
            out.append("[%d] %s" % (n, s[:mx]))
        print("\n".join(out))
    else:
        print(json.dumps(v, ensure_ascii=False)[:mx])
