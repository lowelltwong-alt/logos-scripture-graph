import json
from pathlib import Path
A = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev\review\accepted")
want = {"W3": ["W3-001", "W3-002"], "W5": ["W5-001", "W5-002"], "W6": ["W6-005", "W6-006"], "W7": ["W7-003", "W7-004", "W7-005", "W7-006", "W7-007", "W7-008", "W7-014"], "W8": ["W8-005", "W8-006", "W8-007", "W8-008", "W8-011"]}
for p, ids in want.items():
    for l in (A / (p + "_rows.jsonl")).read_text(encoding="utf-8").splitlines():
        r = json.loads(l)
        if r["decision_id"] in ids: print(r["decision_id"], r["span"], r["confidence"])
        if r["decision_id"] == "W8-008": print("   RIVAL", r["strongest_rejected_alternative"][:900])
