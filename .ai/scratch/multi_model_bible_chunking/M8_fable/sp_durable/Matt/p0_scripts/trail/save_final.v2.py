"""Save a finished lane's final message verbatim from the harness output file (v2: the message of its last SubagentHandback call when it made one, else its last text). Prints only its size and digest.
usage: save_final.v2.py OUTPUT_FILE OUT_DIR"""
import hashlib, json, sys
from pathlib import Path
last, back = None, None
for line in open(sys.argv[1], encoding="utf-8"):
    try:
        r = json.loads(line)
    except ValueError:
        continue
    m = r.get("message") or {}
    if r.get("type") == "assistant" and isinstance(m.get("content"), list):
        t = "".join(c.get("text", "") for c in m["content"] if c.get("type") == "text")
        if t.strip():
            last = t
        for c in m["content"]:
            if c.get("type") == "tool_use" and c.get("name") == "SubagentHandback":
                back = c["input"]["message"]
last = back or last
if not last:
    raise SystemExit("REFUSED: no final message in the transcript")
try:
    json.loads(last); name = "final_message.json"
except ValueError:
    name = "final_message.md"
p = Path(sys.argv[2]) / name
with open(p, "xb") as fh:
    fh.write((last.replace("\r\n", "\n").rstrip("\n") + "\n").encode("utf-8"))
print(p.name, p.stat().st_size, hashlib.sha256(p.read_bytes()).hexdigest()[:12], "starts:", last[:60].replace("\n", " "))
