import json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); M = Path(sys.argv[1]); R = [json.loads(l) for l in (M / "review/r1/reviewed_rows.jsonl").read_text(encoding="utf-8").split("\n") if l]
sys.path.insert(0, str(Path(__file__).parent)); a = sys.argv; sys.argv = a[:2]; import occ_check as o
for spec in a[2:]:
    i, q = spec.split("=", 1)
    for r in R:
        if i != "*" and not r["decision_id"].endswith(i): continue
        for f, s in o.leaves(r):
            for t in re.split(r"(?<=[.;])\s+(?=[A-Zα-ωΑ-Ω\"“])", s):
                if re.search(q, t): print("-", r["decision_id"][-3:], r["span"].replace("Matt.", ""), f[:26], "::", t[:480])
