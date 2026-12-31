"""Print selected corrections compactly: argv[1] = corrections JSON, argv[2:] = ids. Read-only."""
import json
import sys
from pathlib import Path

rows = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
for r in rows:
    if r["id"] in sys.argv[2:]:
        print("==", r["src"], r["id"])
        for k in ("find", "replace"):
            if r.get(k):
                print("  %s: %r" % (k, r[k][:400]))
        if r.get("judgement"):
            print("  judgement:", json.dumps(r["judgement"], ensure_ascii=False)[:900])
