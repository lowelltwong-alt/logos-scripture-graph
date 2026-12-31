"""Cross-check of a mark_dispositions file: every FC verdict other than true (from the verdict files) shown with its follow-up in some mark, or listed as not reached; and the marks that wait on sitting 4. usage: disp_x.py SP_MATT DISP.json"""
import json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); B = Path(sys.argv[1]); R = json.load(open(sys.argv[2], encoding="utf-8")); V = {}
for f in sorted((B / "decision_trail/readers/FC").glob("s*/fc_verdicts_FC_s*.json")):
    D = json.load(open(f, encoding="utf-8")); [V.__setitem__(v["id"], v["verdict"]) for v in (D.get("verdicts") or D.get("items") or D)]
seen = {z["item"]: z for r in R["marks"] for z in r["fc"]}; nt = sorted(i for i, v in V.items() if v != "true"); print("non-true", len(nt), "| in record", sum(i in seen for i in nt))
for i in nt:
    z = seen.get(i); print(" ", i, V[i], "|", "; ".join(z["follow_up"])[:150] if z else "NOT REACHED by any mark")
print("waiting:", [(r["n"], r["lane"], r["decision"], r["kind"], [z["item"] for z in r["fc"] if z["waits"]]) for r in R["marks"] if "sitting 4" in r["status"]])
