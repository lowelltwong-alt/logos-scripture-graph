import json, sys
from pathlib import Path
B = Path(sys.argv[1]) / "Matt"
for f in ("phase0", "writer", "review"):
    R = [json.loads(l) for l in (B / ("matt_%s_attempt_receipts.jsonl" % f)).read_text(encoding="utf-8").splitlines() if l.strip()]
    for r in R:
        if r["record_kind"] == "launch":
            land = [x for x in R if x["record_kind"] == "completion" and x.get("amends_execution_id") == r["execution_id"]]; m = Path(r["launch_message"]); print(f, r["execution_id"], r["model"][7:15], "landed" if land else "OPEN", "msg", "ok" if m.exists() else "GONE", "SP" if "sp_durable" in str(m) else str(m)[-60:], "|", (r.get("brief") or "")[-45:])
    print(f, "kinds", {k: sum(x["record_kind"] == k for x in R) for k in {x["record_kind"] for x in R}})
