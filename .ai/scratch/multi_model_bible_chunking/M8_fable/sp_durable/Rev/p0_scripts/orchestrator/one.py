import json, sys
from pathlib import Path
O = Path(sys.argv[1]); C = json.loads((O / "fixup_W3_changes.json").read_text(encoding="utf-8"))
for c in C["changes"]:
    if c["row_id"] == "W3-003" and c["field"] == "strongest_rejected_alternative":
        b, a = str(c.get("before")), str(c.get("after")); i = next((k for k, (x, y) in enumerate(zip(b, a)) if x != y), 0); print({k: v for k, v in c.items() if k not in ("before", "after")}); print("BEFORE", b[max(0, i-120):i+120]); print("AFTER ", a[max(0, i-120):i+120])
print("checks", json.dumps(C["checks"], ensure_ascii=False)[:900])
N = [json.loads(x) for x in (O / "fixup_W3_rows.jsonl").read_text(encoding="utf-8").splitlines()]; r = N[0]; print("\nRATIONALE", r["boundary_rationale"][:1500]); print("\nRIVAL", r["strongest_rejected_alternative"][:1700])
