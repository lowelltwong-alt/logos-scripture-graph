"""Step d probe: for every launch row of the given receipts, whether its brief and launch message exist and match the recorded digests, where
the message lives (project or scratch), whether the worker's run record exists under AGENTDIR, and the lanes. Figures only; writes OUT.json.
usage (from sp_durable): worker_runs_probe.py M8 AGENTDIR OUT.json RECEIPTS.jsonl ..."""
import collections, hashlib, json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
m8, ad, op, files = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], sys.argv[4:]


def find(p):
    p = str(p or "")
    for c in (Path(p), m8 / p, m8 / "sp_durable" / p, m8 / "sp_durable" / "Acts" / p):
        if p and c.is_file(): return c
    return None


res, tally = [], collections.Counter()
for f in files:
    rows = [json.loads(l) for l in open(f, encoding="utf-8") if l.strip()]
    comp = {r["amends_execution_id"]: r for r in rows if r.get("record_kind") == "completion"}
    for r in rows:
        if r.get("record_kind") != "launch": continue
        o = {"file": f, "run": r["execution_id"], "lane": r["lane"], "model": r["model"], "agent_id": r["agent_id"], "landed": r["execution_id"] in comp}
        for k, sk in (("brief", "brief_sha256"), ("launch_message", "launch_message_sha256")):
            q = find(r.get(k)); o[k] = "missing" if not q else ("ok" if hashlib.sha256(q.read_bytes()).hexdigest() == r.get(sk) else "digest differs")
            o[k + "_where"] = "scratch" if "AppData" in str(r.get(k)) else "project"
        o["agent_record"] = (ad / ("agent-%s.jsonl" % r["agent_id"])).is_file()
        res.append(o); tally[(f.split("/")[-1], o["brief"], o["launch_message"], o["launch_message_where"], o["agent_record"])] += 1
open(op, "w", encoding="utf-8", newline="\n").write(json.dumps(res, ensure_ascii=False, indent=1) + "\n")
for k, v in sorted(tally.items()): print(v, k)
print("lanes:", " ".join(o["lane"] for o in res))
