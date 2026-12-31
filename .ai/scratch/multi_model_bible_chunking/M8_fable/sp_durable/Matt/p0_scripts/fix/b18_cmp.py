"""Rebuilt joined list/log vs the filed ones: every field equal except 'from'; how many 'from' values differ; logs equal; top-level fields that differ. usage: b18_cmp.py NEW_LIST NEW_LOG OLD_LIST OLD_LOG"""
import json, sys
sys.stdout.reconfigure(encoding="utf-8"); J = lambda p: json.load(open(p, encoding="utf-8"))  # noqa: E731
nl, ng, ol, og = map(J, sys.argv[1:5]); a, b = {x["n"]: x for x in nl["items"]}, {x["n"]: x for x in ol["items"]}
assert set(a) == set(b), (len(a), len(b))
other = [(n, k) for n in a for k in set(a[n]) | set(b[n]) if k != "from" and a[n].get(k) != b[n].get(k)]
print("items", len(a), "| from differs", sum(a[n].get("from") != b[n].get("from") for n in a), "| other fields differ", other[:5], "| logs equal", ng == og, "| top-level differ", [k for k in set(nl) | set(ol) if k != "items" and nl.get(k) != ol.get(k)], "| item 148 from", a[148]["from"])
