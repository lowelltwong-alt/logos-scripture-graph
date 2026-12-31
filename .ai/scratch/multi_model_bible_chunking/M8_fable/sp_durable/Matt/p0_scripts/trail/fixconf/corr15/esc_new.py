"""Escalation sentences of an entry in NEW not in OLD (cut W), and its span. usage: esc_new.py OLD NEW DEC W"""
import json, re, sys
sys.stdout.reconfigure(encoding="utf-8"); a, b = ([e for e in json.load(open(p, encoding="utf-8"))["entries"] if e["decision_id"].endswith(sys.argv[3])][0] for p in sys.argv[1:3]); w = int(sys.argv[4])
print("span", b.get("span") or b.get("passage"), "| still_open:", str(b.get("still_open"))[:200])
old = set(re.split(r"(?<=[.;])\s+", json.dumps(a.get("escalation"), ensure_ascii=False)))
for z in re.split(r"(?<=[.;])\s+", json.dumps(b.get("escalation"), ensure_ascii=False)):
    if z not in old: print("  +", z[:w])
