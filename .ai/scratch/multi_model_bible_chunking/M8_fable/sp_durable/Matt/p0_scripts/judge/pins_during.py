"""Did any file the judge was pinned to change between its launch and its landing? Each table line of the brief `path` | `digest`, against the file now, with its last write time.
usage: pins_during2.py SP WORDS_DIR RECORD OUT.json"""
import hashlib, json, re, sys
from datetime import datetime, timezone
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); SP, W = Path(sys.argv[1]), Path(sys.argv[2]); brief = SP / "Matt/review/BRIEF_JUDGE.md"; out = []
ts = re.findall(r'"timestamp":"([0-9T:.\-]+Z)"', Path(sys.argv[3]).read_text(encoding="utf-8")); lo, hi = min(ts), max(ts)
rows = re.findall(r"^\| `([^`]+)` \| `([0-9a-f]{64})` \|", brief.read_text(encoding="utf-8"), re.M); rows.append(("SP\\Matt\\review\\BRIEF_JUDGE.md", None))
for p, d in rows:
    f = SP / p[3:].replace("\\", "/") if p.startswith("SP\\") else W / p; b = f.read_bytes(); m = datetime.fromtimestamp(f.stat().st_mtime, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    out.append({"file": p, "same_digest": d is None or hashlib.sha256(b).hexdigest() == d, "last_written": m, "written_before_launch": m < lo})
Path(sys.argv[4]).write_bytes((json.dumps({"schema": "m8_matt_judge_pins.v1", "record_from": lo, "record_to": hi, "files": out}, indent=1) + "\n").encode("utf-8"))
print(len(out), "files", "| all same:", all(x["same_digest"] for x in out), "| all written before launch:", all(x["written_before_launch"] for x in out), lo, hi); [print(x) for x in out if not (x["same_digest"] and x["written_before_launch"])]
