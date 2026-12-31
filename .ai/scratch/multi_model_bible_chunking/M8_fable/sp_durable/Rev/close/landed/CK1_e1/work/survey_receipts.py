"""Summarise a receipts JSONL compactly: kinds, keys, lanes, models, .py names mentioned, and one truncated sample per kind."""
import json, re, sys, collections

p = sys.argv[1]
rows = [json.loads(x) for x in open(p, "rb").read().decode("utf-8").split("\n") if x.strip()]
kinds = collections.Counter(r.get("record_kind") for r in rows)
print("rows", len(rows), dict(kinds))
keys = collections.defaultdict(set)
for r in rows:
    keys[r.get("record_kind")].update(r.keys())
for k, v in keys.items():
    print("KEYS", k, sorted(v))
for f in ("lane", "model", "model_ordered", "model_actual", "agent", "schema", "book", "grader_role", "model_actual_tier"):
    c = collections.Counter(str(r.get(f))[:60] for r in rows if f in r)
    print("FIELD", f, dict(c.most_common(25)))
py = collections.Counter()
for r in rows:
    for m in re.findall(r"[A-Za-z0-9_/\\.-]+\.py", json.dumps(r)):
        py[m.replace("\\\\", "/")[-70:]] += 1
print("PY", dict(py.most_common(30)))
seen = set()
for r in rows[::-1]:
    k = r.get("record_kind")
    if k in seen:
        continue
    seen.add(k)
    print("SAMPLE", k, json.dumps({a: (str(b)[:110]) for a, b in r.items()}, ensure_ascii=False))
attempts = [r.get("attempt_id") for r in rows if r.get("record_kind") == "launch"]
print("LAST_ATTEMPTS", attempts[-12:])
print("CLOSE_LANES", [a for a in attempts if a and "close" in a])
