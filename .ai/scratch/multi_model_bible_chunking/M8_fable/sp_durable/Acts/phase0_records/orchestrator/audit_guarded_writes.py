"""Read-only: for every shell call that runs _inflight_pin_guard.py and is not a pure read, print the command's
sequencing around the guard and the guard verdicts its output shows, so each write can be judged against the guard
result it followed. usage: python -B audit_guarded_writes.py TRANSCRIPT.jsonl"""
import json
import re
import sys

uses, results = [], {}
for line in open(sys.argv[1], encoding="utf-8"):
    try:
        rec = json.loads(line)
    except ValueError:
        continue
    msg = rec.get("message") or {}
    if not isinstance(msg.get("content"), list):
        continue
    for part in msg["content"]:
        if part.get("type") == "tool_use" and part.get("name") in ("Bash", "PowerShell"):
            uses.append((rec.get("timestamp", "")[:19], part["id"], part["input"].get("command", "")))
        elif part.get("type") == "tool_result":
            c = part.get("content")
            if isinstance(c, list):
                c = " ".join(x.get("text", "") for x in c if isinstance(x, dict))
            results[part.get("tool_use_id")] = c or ""
for ts, tid, cmd in uses:
    if "_inflight_pin_guard" not in cmd and "guard_all" not in cmd:
        continue
    out = results.get(tid, "")
    verdicts = re.findall(r'"verdict":\s*"([A-Z_]+)"|\b(CLEAR|PINNED|REFUSED)\b', out)
    v = sorted(set(a or b for a, b in verdicts))
    # what follows the guard: the separator right after the guard invocation's pipeline
    i = cmd.find("_inflight_pin_guard") if "_inflight_pin_guard" in cmd else cmd.find("guard_all")
    tail = cmd[i:i + 420].replace("\n", " | ")
    print("==", ts, "verdicts in output:", v)
    print("   after guard:", tail[:420])
