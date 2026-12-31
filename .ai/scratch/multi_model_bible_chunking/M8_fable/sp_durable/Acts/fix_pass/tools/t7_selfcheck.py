"""Run check_minimum_trail.py's T7 conditions (copied from campaign/decision_index/check_minimum_trail.py lines 1104-1116 and said() at 47-49)
on a candidate file before it is installed. usage: t7_selfcheck.py CANDIDATE.json ROWS.jsonl"""
import hashlib, json, re, sys
sys.stdout.reconfigure(encoding="utf-8")


def said(v):
    return isinstance(v, str) and bool(v.strip()) and not re.match(r"\s*(?:pending|tbd|todo|n/?a)\b", v, re.I) and v.strip() != "UNAVAILABLE"


d = json.load(open(sys.argv[1], encoding="utf-8")); sha = hashlib.sha256(open(sys.argv[2], "rb").read()).hexdigest(); bad = []
items = d.get("pairs", d.get("disagreements"))
if d.get("rows_sha256") != sha: bad.append("written for other rows")
if items is None or (not items and not said(d.get("why_empty"))): bad.append("empty list without why_empty")
for x in items or []:
    two = [x[k] for k in ("rp", "sbl", "sblgnt") if isinstance(x.get(k), dict)] or [y for y in x.get("sources") or [] if isinstance(y, dict)]
    if len(two) < 2 or not all(said(y.get("word")) and (said(y.get("parse")) or said(y.get("code")) or y.get("reads")) and said(y.get("source")) for y in two):
        bad.append(f"{x.get('verse')}: needs both words, both parsings and both sources")
    if not re.match(r"\s*(?:yes|no)\b\W+\w+", str(x.get("boundary_rests_on_it") or ""), re.I):
        bad.append(f"{x.get('verse')}: boundary_rests_on_it")
print(json.dumps({"items": len(items or []), "unmet": bad}))
sys.exit(1 if bad else 0)
