"""A record check's front_faults, each cut to 400 chars. usage: front.py record_check.json"""
import json, sys
for f in json.load(open(sys.argv[1], encoding="utf-8")).get("front_faults") or []: print(json.dumps(f, ensure_ascii=False)[:400])
