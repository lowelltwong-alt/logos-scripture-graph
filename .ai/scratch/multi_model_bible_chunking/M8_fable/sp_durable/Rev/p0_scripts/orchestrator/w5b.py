import json, re
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev"); R = SP / "review/landed"
d = json.loads((R / "ruling_PB_W5.json").read_text(encoding="utf-8")); by = {r["finding_id"]: r for r in d["rulings"]}
o = [x for x in d["fixup_orders"] if x["id"] == "FX-W5-01"][0]; print("FACT", o.get("fact")); print("FROM", o.get("from_findings"))
for f in o.get("from_findings", [])[:6]: print(f, "|", by[f]["reason"][:700])
d2 = json.loads((R / "ruling_PB2_W5.json").read_text(encoding="utf-8")); print("PB2 verdict", d2.get("verdict"))
for r in d2["rulings"]:
    if re.search(r"8:6/8:7|8:2-8:5|8:2–8:5|split", r["reason"]): print("PB2", r["finding_id"], r["disposition"], "|", r["reason"][:450])
for l in (SP / "review/accepted/W5_rows.jsonl").read_text(encoding="utf-8").splitlines():
    r = json.loads(l)
    if str(r["span"]).find("8.6") >= 0 or str(r["span"]).find("8.7") >= 0: print(r["decision_id"], r["span"], r["confidence"], "|", r["strongest_rejected_alternative"][:750])
