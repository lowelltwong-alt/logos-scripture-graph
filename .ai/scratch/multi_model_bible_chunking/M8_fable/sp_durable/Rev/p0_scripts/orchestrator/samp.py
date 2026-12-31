import json
from pathlib import Path
M = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\book_chunks"); J = lambda p: [json.loads(x) for x in p.read_text(encoding="utf-8").splitlines() if x.strip()]
for b, n in (("Exod", 60), ("1Sam", 90), ("Ps", 200), ("Prov", 400), ("Deut", 120)):
    r = max((J(q) for q in (M / b).glob("*.jsonl")), key=len)[n]; print("**", b, r.get("span") or r.get("osis_span") or r.get("start"), r["confidence"], "|", str(r["boundary_rationale"])[:520], "|| RIVAL", str(r["strongest_rejected_alternative"])[:300])
