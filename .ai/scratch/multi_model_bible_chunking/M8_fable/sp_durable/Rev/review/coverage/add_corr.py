"""add_corr.py OUT_LIST BASE_LIST RULING:KEY:ATTEMPT ...: the book-level list with a ruling's corrections added in order. OUT and BASE are names in this folder; a ruling is a path."""
import json, sys
from pathlib import Path
H = Path(__file__).resolve().parent; d = json.loads((H / sys.argv[2]).read_text(encoding="utf-8")); L = d["corrections"]
for a in sys.argv[3:]:
    p, key, att = a.rsplit("|", 2)
    for c in json.loads(Path(p).read_text(encoding="utf-8"))[key]: L.append({"n": len(L) + 1, "part": c["part"], "row_id": c["row_id"], "field": c["field"], "old": c["old"], "new": c["new"], "from": [c.get("question") or "follow-up"], "reason": c["reason"], "source": att})
(H / sys.argv[1]).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n"); print(sys.argv[1], len(L), "corrections in", len({c["row_id"] for c in L}), "rows")
