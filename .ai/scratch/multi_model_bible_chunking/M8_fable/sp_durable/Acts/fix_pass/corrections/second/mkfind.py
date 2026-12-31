"""All standing findings of K34 and the prose readers V1 to V4, in one list. usage (SP): mkfind.py OUT.json"""
import json, sys
from pathlib import Path
R = Path("Acts/decision_trail/readers"); F = []
k = json.loads((R / "K34/record_check_K34.json").read_text(encoding="utf-8")); F += [{"reader": "K34", "model": k["reviewer_model"], **x} for x in k["findings"]]; n = {"K34": len(F)}
for v in ("V1", "V2", "V3", "V4"):
    for p in (1, 2):
        a = json.loads((R / v / ("A%d.json" % p)).read_text(encoding="utf-8")); F += [{"reader": v, "model": a["reviewer_model"], **x} for x in a["findings"]]; n["%s P%d" % (v, p)] = len(a["findings"])
assert len({x["id"] for x in F}) == len(F); Path(sys.argv[1]).write_text(json.dumps(F, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n"); print(len(F), n)
