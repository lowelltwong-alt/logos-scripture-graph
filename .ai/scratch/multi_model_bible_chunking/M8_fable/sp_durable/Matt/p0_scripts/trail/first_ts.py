"""The first timestamp in an agent's own record, as the launch row wants it (seconds, Z). usage: first_ts.py AGENT.jsonl"""
import json, sys
for l in open(sys.argv[1], encoding="utf-8"):
    t = json.loads(l).get("timestamp")
    if t: print(t[:19] + "Z"); break
