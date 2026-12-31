import json
from pathlib import Path
X = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev\review\extracts")
for i in range(1, 11):
    W = {r["id"]: r for r in map(json.loads, (X / ("W%d_word_study.v1.jsonl" % i)).read_text(encoding="utf-8").splitlines()) if "parse_decoded" in r}; n = 0
    for r in W.values():
        s = W.get((r.get("twin") or {}).get("value")) if r["witness"] == "rp" else None
        if not s: continue
        a, b = r["parse_decoded"].get("value") or {}, s["parse_decoded"].get("value") or {}
        n += any(a.get(k) and b.get(k) and str(a[k]).lower() != str(b[k]).lower() for k in ("case", "gender", "number"))
    print("W%d" % i, n, end="; ")
