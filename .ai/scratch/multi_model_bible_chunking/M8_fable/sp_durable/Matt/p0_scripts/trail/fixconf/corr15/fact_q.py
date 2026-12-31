"""The Q fact (sent on to the end review) and the doubt block of a decision in a facts file (cut W). usage: fact_q.py FACTS DEC W"""
import json, sys
sys.stdout.reconfigure(encoding="utf-8"); F = json.load(open(sys.argv[1], encoding="utf-8")); w = int(sys.argv[3])
L = F if isinstance(F, list) else F.get("entries") or F.get("facts") or F
x = [z for z in (L if isinstance(L, list) else L.values()) if str(z.get("decision_id", z.get("id", ""))).endswith(sys.argv[2])][0]
print(list(x.keys())[:20]); X = x.get("facts") or x; print("Q:", json.dumps(X.get("Q"), ensure_ascii=False)[:w]); print("doubt:", json.dumps(x.get("doubt"), ensure_ascii=False)[:300])
