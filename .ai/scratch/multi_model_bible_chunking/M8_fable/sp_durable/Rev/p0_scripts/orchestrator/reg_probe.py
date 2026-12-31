import json, sys
from collections import Counter
from pathlib import Path
R = Path(sys.argv[1])
for f in ("rev_phase0_attempt_receipts.jsonl", "rev_writer_attempt_receipts.jsonl", "review/rev_review_attempt_receipts.jsonl"):
    L = [json.loads(l) for l in (R / f).read_text(encoding="utf-8").splitlines() if l.strip()]
    print(f, len(L), "rows |", dict(Counter(str(r.get("event") or r.get("record") or r.get("kind") or r.get("type")) for r in L)), "| executions", len({r.get("execution_id") for r in L if r.get("execution_id")}))
    ks = Counter(k for r in L for k in r); print("   keys:", [k for k, _ in ks.most_common(34)])
