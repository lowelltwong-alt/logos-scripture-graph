import json
from pathlib import Path
R = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev\review\landed")
d = json.loads((R / "ruling_PB_W5.json").read_text(encoding="utf-8"))
for o in d["fixup_orders"]: print("ORDER", json.dumps(o, ensure_ascii=False)[:900])
by = {r["finding_id"]: r for r in d["rulings"]}
for r in d["rulings"]:
    if any(x in r["reason"] for x in ("8:6", "8:7", "8:2", "8:5")) and len(r["reason"].split()) > 25: print(r["finding_id"], r["disposition"], "|", r["reason"][:420])
