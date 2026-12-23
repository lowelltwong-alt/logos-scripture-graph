import json
import sys
W, n = sys.argv[1], sys.argv[2]
t = json.load(open(f"{W}/{n}.tiling.txt", encoding="utf-8"))
print("TILING", t.get("status"), str(t.get("problems"))[:300])
p = json.load(open(f"{W}/{n}.part.txt", encoding="utf-8"))
print("PART", p["verdict"], p["tiling"], p["confidence_spread"], "problems", len(p["problems"]), "warnings", len(p["warnings"]))
for x in p["problems"]:
    print("  P", x[:260])
for x in p["warnings"]:
    print("  W", x[:260])
s = json.load(open(f"{W}/{n}.jsonl.validator_report.json", encoding="utf-8"))
print("SUITE", json.dumps(s["summary"], ensure_ascii=False)[:1500])
