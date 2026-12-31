import json, os
from pathlib import Path
b = json.load(open(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\decision_index\books.v1.json", encoding="utf-8"))
print(type(b).__name__, list(b)[:6] if isinstance(b, dict) else b[0].keys())
B = b.get("books", b) if isinstance(b, dict) else b
for x in (B.items() if isinstance(B, dict) else [(y.get("book"), y) for y in B]):
    if x[0] in ("Ezek", "Dan", "Isa", "Zech", "Exod"): print(x[0], json.dumps(x[1], ensure_ascii=False)[:420])
