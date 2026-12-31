"""Survey Acts' attempt receipts for step d: per file, rows by record_kind, the keys of launch rows, and how many launch rows name a brief and
a launch message (by any key holding a path or digest). Prints figures only.
usage (from sp_durable): receipts_survey.py RECEIPTS.jsonl ..."""
import collections, json, sys
sys.stdout.reconfigure(encoding="utf-8")
for p in sys.argv[1:]:
    rows = [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()]
    kinds = collections.Counter(r.get("record_kind") for r in rows)
    keys = collections.Counter(k for r in rows if r.get("record_kind") == "launch" for k in r)
    print("==", p, dict(kinds))
    print("   launch keys:", sorted(keys.items(), key=lambda x: -x[1]))
    for r in rows:
        if r.get("record_kind") == "launch":
            print("   e.g.", json.dumps({k: (str(v)[:90]) for k, v in r.items() if k in ("execution_id", "attempt_id", "lane", "role", "brief", "brief_sha256", "message", "launch_message", "message_sha256", "launch_message_sha256", "model", "agent_id")}, ensure_ascii=False)); break
