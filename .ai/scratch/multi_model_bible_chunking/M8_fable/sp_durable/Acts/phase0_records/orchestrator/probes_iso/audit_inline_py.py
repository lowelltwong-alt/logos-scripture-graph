"""Audit this session's own Bash/PowerShell tool calls for inline Python (python -c, python - <<, a pipe into python).
argv[1] = the session transcript (.jsonl). Prints counts and, per hit, the timestamp and a 90-char slice. Read-only."""
import json
import re
import sys

RX = re.compile(r"python[0-9.]*(?:\s+-[A-Za-z]+)*\s+(?:-c\s|-\s*<<|-\s*$)|\|\s*python[0-9.]*(?:\s+-[A-Za-z]+)*\s*(?:$|[;&|])")
hits, total = [], 0
with open(sys.argv[1], encoding="utf-8") as f:
    for line in f:
        try:
            ev = json.loads(line)
        except ValueError:
            continue
        msg = ev.get("message") or {}
        if msg.get("role") != "assistant":
            continue
        for part in msg.get("content") or []:
            if not isinstance(part, dict) or part.get("type") != "tool_use":
                continue
            if part.get("name") not in ("Bash", "PowerShell"):
                continue
            total += 1
            cmd = (part.get("input") or {}).get("command") or ""
            for m in RX.finditer(cmd):
                hits.append({"ts": ev.get("timestamp"), "slice": cmd[max(0, m.start() - 20):m.end() + 50]})
print(json.dumps({"shell_calls": total, "inline_python_hits": len(hits), "hits": hits}, ensure_ascii=False, indent=1))
