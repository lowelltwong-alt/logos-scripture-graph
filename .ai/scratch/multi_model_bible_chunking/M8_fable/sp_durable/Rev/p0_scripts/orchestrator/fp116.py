import json, sys
R = [r for r in map(json.loads, open(sys.argv[1], encoding="utf-8")) if "parse_decoded" in r]
hit = [(r["id"], r["token"]) for r in R if r["ref"] in ("Rev.11.4", "Rev.11.5", "Rev.11.6") and "1st" in str(r["parse_decoded"].get("value", {}).get("person", "")).lower()]
print("first-person words in 11:4-11:6:", hit, "| person values:", sorted({str(r["parse_decoded"].get("value", {}).get("person")) for r in R}))
