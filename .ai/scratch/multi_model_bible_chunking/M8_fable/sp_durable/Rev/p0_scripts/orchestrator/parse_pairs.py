import json, sys
from pathlib import Path
# parse_pairs.py PART LENS...: the twin pairs whose decoded case, gender or number differ, and which lens lists each
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); part = sys.argv[1]
W = {r["id"]: r for r in map(json.loads, (SP / ("Rev/review/extracts/%s_word_study.v1.jsonl" % part)).read_text(encoding="utf-8").splitlines()) if "parse_decoded" in r}
L = [(Path(x).stem, {t for e in json.loads(Path(x).read_text(encoding="utf-8")).get("end_review", []) if e["rule"] == "parse_disagreement" for t in e["tokens"]}) for x in sys.argv[2:]]
for i, r in W.items():
    if r["witness"] != "rp" or not r.get("twin"): continue
    s = W.get((r["twin"] or {}).get("value"));
    if not s: continue
    a, b = r["parse_decoded"].get("value") or {}, s["parse_decoded"].get("value") or {}
    df = [k for k in ("case", "gender", "number") if str(a.get(k, "")).lower() != str(b.get(k, "")).lower() and (a.get(k) or b.get(k))]
    if df: print(i, r["token"], s["token"], {k: (a.get(k), b.get(k)) for k in df}, {n: (i in t or s["id"] in t) for n, t in L})
