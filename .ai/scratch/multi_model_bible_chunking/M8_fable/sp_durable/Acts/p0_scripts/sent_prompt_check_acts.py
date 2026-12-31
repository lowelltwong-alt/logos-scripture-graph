"""Is the prompt each writer really received the same as its filed launch message? Reads the FIRST user message of the run's own record.
usage: sent_prompt_check_acts.py MESSAGE.txt RECORD.jsonl"""
import hashlib, json, sys
from pathlib import Path
want = Path(sys.argv[1]).read_bytes().decode("utf-8"); got = None
for ln in Path(sys.argv[2]).read_text(encoding="utf-8").split("\n"):
    try: r = json.loads(ln)
    except ValueError: continue
    if isinstance(r, dict) and r.get("type") == "user":
        c = r["message"]["content"]; got = c if isinstance(c, str) else "".join(b.get("text", "") for b in c if b.get("type") == "text"); break
if got is None: sys.exit("REFUSED: no first message in the record")
f = lambda s: hashlib.sha256(s.strip().encode("utf-8")).hexdigest()[:16]
same = f(got) == f(want); print(json.dumps({"message": Path(sys.argv[1]).name, "same": same, "filed": f(want), "sent": f(got)})); sys.exit(0 if same else 1)
