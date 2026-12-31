"""Read-only audit of this session's transcript: every Bash/PowerShell tool call, whether it relies on `set -e` /
pipefail / errexit, and every call that writes with a shell primitive (cp, mv, tee, >, >>, rm, install, sed -i, dd)
rather than through a Python tool. Prints counts and short excerpts only.
usage: python -B audit_set_e.py TRANSCRIPT.jsonl"""
import json
import re
import sys

ERR = re.compile(r"set\s+-[a-z]*e|pipefail|errexit|\$ErrorActionPreference")
WRITE = re.compile(r"(^|[;&|(\s])(cp|mv|tee|rm|install|dd|truncate)\s|sed\s+-i|(?<![0-9&])>>?\s*[\"'A-Za-z/$.]")
calls, err_calls, write_calls = 0, [], []
for line in open(sys.argv[1], encoding="utf-8"):
    try:
        rec = json.loads(line)
    except ValueError:
        continue
    msg = rec.get("message") or {}
    if msg.get("role") != "assistant" or not isinstance(msg.get("content"), list):
        continue
    for part in msg["content"]:
        if part.get("type") != "tool_use" or part.get("name") not in ("Bash", "PowerShell"):
            continue
        cmd = (part.get("input") or {}).get("command", "")
        calls += 1
        ts = rec.get("timestamp", "")[:19]
        if ERR.search(cmd):
            err_calls.append((ts, cmd[:260].replace("\n", " | ")))
        # ignore redirects to /dev/null, 2>&1, and writes into the scratchpad only
        stripped = re.sub(r"2>&1|>\s*/dev/null|2>\s*/dev/null", "", cmd)
        if WRITE.search(stripped):
            write_calls.append((ts, stripped[:260].replace("\n", " | ")))
print("shell tool calls:", calls)
print("calls using set -e / pipefail / errexit:", len(err_calls))
for t, c in err_calls:
    print("  ERR", t, c)
print("calls with a shell write primitive:", len(write_calls))
for t, c in write_calls:
    print("  W", t, c)
