"""Print the ruling object (keys, decision, reason with its word count) of the named entries of a disputes record.
usage: show_ruling.py DISPUTES.json ID ..."""
import json, re, sys
sys.stdout.reconfigure(encoding="utf-8")
d = json.load(open(sys.argv[1], encoding="utf-8")); E = {e["decision_id"]: e for e in d["entries"]}
for i in sys.argv[2:]:
    k = i if i.startswith("M8-") else "M8-Acts-" + i; r = E[k].get("ruling")
    if not isinstance(r, dict): print(k, "ruling", repr(r)[:300]); continue
    why = str(r.get("reason") or "")
    print(k, "keys", sorted(r), "| decision", repr(r.get("decision"))[:200], "| reason words", len(re.findall(r"\w+", why)), "| reason", repr(why)[:400])
