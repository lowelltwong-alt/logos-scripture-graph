"""audit_step.py TASKDIR AGENT SENTFILE: does a later user message in the run's own record equal the prepared text? Prints one line."""
import hashlib, json, sys
from pathlib import Path
want = Path(sys.argv[3]).read_text(encoding="utf-8").strip(); hit = []
for l in (Path(sys.argv[1]) / ("agent-" + sys.argv[2] + ".jsonl")).open(encoding="utf-8"):
    try: r = json.loads(l)
    except Exception: continue
    if r.get("type") != "user": continue
    c = r.get("message", {}).get("content"); c = "".join(x.get("text", "") for x in c if isinstance(x, dict)) if isinstance(c, list) else c or ""
    if want[:80] in c: hit.append((r.get("timestamp"), want in c, len(c) - len(want)))
print(sys.argv[2], Path(sys.argv[3]).name, hashlib.sha256(Path(sys.argv[3]).read_bytes()).hexdigest()[:12], hit or "NOT FOUND")
