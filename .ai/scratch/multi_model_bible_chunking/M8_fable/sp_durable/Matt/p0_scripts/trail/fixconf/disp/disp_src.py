"""Link fields: corrections.v13 'finding' samples and how many name a K lane; dispose_final1 by kind and disposition head; the front_faults items. usage: disp_src.py SP_MATT"""
import json, re, sys
from collections import Counter
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); B = Path(sys.argv[1]); J = lambda p: json.load(open(B / p, encoding="utf-8"))
C = J("decision_trail/stories/corrections.v13.json")["corrections"]; print("v13", len(C), "finding samples:", [c.get("finding", "")[:90] for c in C[:2]]); print("v13 naming K lanes:", sum(1 for c in C if re.search(r"\bK\d+\b", json.dumps(c))))
D = J("decision_trail/readers/fixconf/dispose_final1.json"); print("dispose by kind", Counter(x["kind"] for x in D)); print("dispositions", Counter(x["disposition"][:50] for x in D).most_common(6))
I = J("decision_trail/readers/batch_inventory.v1.json")["items"]
for x in I:
    if x["kind"] == "front_faults": print("FRONT", x["lane"], x["decision_id"], json.dumps(x["words"], ensure_ascii=False)[:200])
