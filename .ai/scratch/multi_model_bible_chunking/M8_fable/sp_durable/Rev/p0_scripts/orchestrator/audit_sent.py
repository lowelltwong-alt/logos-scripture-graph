"""Compare the prompt each subagent actually received (first user message in its transcript) with the gated SEND block
file. Prints one short line per lane; never prints transcript text beyond a 70-character diff prefix.
usage: audit_sent.py TASKDIR ID=SENDFILE [ID=SENDFILE...]"""
import json, sys, difflib
from pathlib import Path
td = Path(sys.argv[1])
for arg in sys.argv[2:]:
    aid, sf = arg.split("=", 1)
    p = td / ("agent-" + aid + ".jsonl")
    if not p.is_file():
        print(aid, "NO_TRANSCRIPT"); continue
    got = None
    for line in p.open(encoding="utf-8"):
        try:
            r = json.loads(line)
        except Exception:
            continue
        if r.get("type") == "user":
            c = r.get("message", {}).get("content")
            if isinstance(c, list):
                c = "".join(x.get("text", "") for x in c if isinstance(x, dict))
            got = c; break
    want = Path(sf).read_text(encoding="utf-8")
    if got is None:
        print(aid, "NO_PROMPT"); continue
    a, b = want.strip().splitlines(), got.strip().splitlines()
    if a == b:
        print(aid, Path(sf).name, "MATCH"); continue
    d = [l for l in difflib.unified_diff(a, b, lineterm="", n=0) if l[:1] in "+-" and not l.startswith(("+++", "---"))]
    print(aid, Path(sf).name, "DIFF", len(d), "|", (d[0][:70] if d else ""))
