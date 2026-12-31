"""Save a lane's last message whole (final_message_full.txt) and its JSON block (final_message.json), create-only. usage: final_two.py RECORD.jsonl DIR"""
import hashlib, json, re, sys
from pathlib import Path
last = None
for l in open(sys.argv[1], encoding="utf-8"):
    try: d = json.loads(l)
    except ValueError: continue
    if d.get("type") == "assistant":
        t = "".join(x.get("text", "") for x in (d.get("message") or {}).get("content") or [] if isinstance(x, dict) and x.get("type") == "text")
        if t.strip(): last = t
m = re.search(r"```(?:json)?\s*\n(\{.*?\n\})\s*\n```", last, re.S); j = m[1] if m else last[last.index("{"):last.rindex("}") + 1]; o = json.loads(j); D = Path(sys.argv[2])
for n, b in (("final_message_full.txt", last.strip() + "\n"), ("final_message.json", j + "\n")):
    with open(D / n, "xb") as f: f.write(b.replace("\r\n", "\n").encode("utf-8"))
    print(n, len(b), hashlib.sha256((D / n).read_bytes()).hexdigest()[:12])
print({k: o.get(k) for k in ("packets_read", "rows_judged", "keep", "change_boundary", "change_fact", "very_close", "division_closed_before_rows", "word_lookups", "compactions", "slips")})
