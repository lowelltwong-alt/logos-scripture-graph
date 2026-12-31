import json, re
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
for r in map(json.loads, (SP / "Rev/review/extracts/W3_word_study.v1.jsonl").read_text(encoding="utf-8").splitlines()):
    if r.get("id") == "rp:Rev.5.14:6": print(r["token"], r["parse_code"], r["parse_decoded"])
t = (SP / "Rev/writer_measures/W3/gen_rows_w3.py").read_text(encoding="utf-8"); L = t.splitlines()[131:133]
src = "\n".join(L); fams = eval(src[src.index("["):src.index("]") + 1]); inv = json.loads((SP / "Rev/rev_device_inventory.json").read_text(encoding="utf-8"))
k = [f for f in fams if f + "_PAIRS" in inv["citation_sweep_constants"]]
print("listed", len(fams), "in the inventory", len(k), k)
for f in k:
    v = inv["citation_sweep_constants"][f + "_PAIRS"]; hits = [p for p in v if list(p[:2])[0] == 4 and 2 <= p[1] <= 11] if v and isinstance(v[0], (list, tuple)) else "shape " + str(v)[:60]
    if hits: print(f, hits)
