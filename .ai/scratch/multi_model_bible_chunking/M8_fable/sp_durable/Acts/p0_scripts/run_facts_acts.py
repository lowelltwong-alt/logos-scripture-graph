"""Facts of one worker run measured from the harness record: the model that answered (counted per reply), first and last time, tool
calls by name, whether the context was compacted, and the record's digest. Prints figures only; the record itself is never
copied. For the per-run record the parent's R6 asks for. usage: run_facts_acts.py RECORD.jsonl EXECUTION_ID OUT.json"""
import hashlib, json, sys
from collections import Counter
from pathlib import Path
b = Path(sys.argv[1]).read_bytes(); models, tools, ts, comp = Counter(), Counter(), [], 0
for ln in b.decode("utf-8").split("\n"):
    try: r = json.loads(ln)
    except ValueError: continue
    if not isinstance(r, dict) or str(r.get("type", "")).startswith("api-request"): continue
    if r.get("timestamp"): ts.append(r["timestamp"])
    comp += bool(r.get("isCompactSummary") or r.get("subtype") == "compact_boundary")
    m = r.get("message")
    if isinstance(m, dict) and m.get("role") == "assistant":
        if m.get("model"): models[m["model"]] += 1
        for x in m.get("content") or []:
            if isinstance(x, dict) and x.get("type") == "tool_use": tools[x["name"]] += 1
if not models: sys.exit("REFUSED: the record names no model")
o = {"schema": "m8_acts_run_facts.v1", "execution_id": sys.argv[2], "model_actual": dict(models), "tier": "MEASURED from the harness record", "first": min(ts), "last": max(ts),
     "tool_calls": dict(tools), "context_compactions_seen": comp, "record": {"file": Path(sys.argv[1]).name, "bytes": len(b), "sha256": hashlib.sha256(b).hexdigest(), "kept": "on this computer only, outside the project; never committed"}}
with open(sys.argv[3], "xb") as f: f.write((json.dumps(o, indent=1) + "\n").encode("utf-8"))
print(json.dumps({k: o[k] for k in ("model_actual", "first", "last", "tool_calls", "context_compactions_seen")}))
