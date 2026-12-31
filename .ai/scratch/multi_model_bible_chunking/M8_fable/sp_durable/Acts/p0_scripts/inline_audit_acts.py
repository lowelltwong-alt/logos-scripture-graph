"""Inline Python in a lane's shell calls: how many calls, which hold an inline form, and how long its program text is. Prints the
matched words only, never the rest of a command. usage: inline_audit_acts.py RECORD.jsonl"""
import json, re, sys
from pathlib import Path
RX = re.compile(r"\bpython[\d.]*(?:\s+-(?!c\b)[A-Za-z]+)*\s+(?:-c\b\s*(?P<c>\"[^\"]*\"|'[^']*'|\S*)|-(?=\s|$)[^\n;&|]*)|\|\s*python[\d.]*(?:\s+-[A-Za-z]+)*\s*(?=$|[;&|\n])")
seen, n, hits, after = set(), 0, [], 0
for ln in Path(sys.argv[1]).read_text(encoding="utf-8").split("\n"):
    try: r = json.loads(ln)
    except ValueError: continue
    if not isinstance(r, dict) or r.get("type") != "assistant": continue
    for b in (r.get("message") or {}).get("content") or []:
        if not (isinstance(b, dict) and b.get("type") == "tool_use") or b["id"] in seen: continue
        seen.add(b["id"]); n += 1; cmd = b["input"].get("command", "") if b["name"] in ("Bash", "PowerShell") else ""
        ms = list(RX.finditer(cmd))
        if hits and re.search(r"\bpython\b", cmd): after += 1
        for m in ms: hits.append({"call": n, "at": r.get("timestamp"), "form": m.group(0)[:90], "program_characters": len((m.group("c") or "").strip("\"'")), "heredoc": "<<" in m.group(0)})
print(json.dumps({"tool_calls": n, "inline_forms": hits, "calls_naming_python_after_the_first": after}, indent=1))
