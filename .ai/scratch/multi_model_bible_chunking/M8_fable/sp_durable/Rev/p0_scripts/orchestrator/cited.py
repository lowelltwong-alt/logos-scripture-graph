import json, re, sys
from pathlib import Path
O = Path(sys.argv[1]); R = [json.loads(x) for x in (O / "fixup_W3_rows.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()]; t = json.dumps(R, ensure_ascii=False)
print([(r["chunk_decision_id"], r.get("span") or r.get("osis_span"), r["confidence"]) for r in R]); print(sorted(set(re.findall(r"[\w/.]+\.(?:py|txt|json|jsonl|tsv)\b", t)))[:40])
