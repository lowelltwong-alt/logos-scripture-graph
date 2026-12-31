"""Apply R6's fixes to Rev/disputes.json: replace the story and append close-checker positions for exactly three entries;
everything else byte-identical. Serialisation: indent=1, ensure_ascii=False, no trailing newline (as installed).
usage: fix_r6.py DISPUTES_IN EXPECT12 INPUTS_JSON OUT"""
import hashlib, json, sys
from pathlib import Path
src, exp, inp, out = sys.argv[1:5]
b = Path(src).read_bytes(); assert hashlib.sha256(b).hexdigest()[:12] == exp, "input digest"
d = json.loads(b); assert json.dumps(d, ensure_ascii=False, indent=1).encode() == b, "serialisation differs"
I = json.load(open(inp, encoding="utf-8")); ids = set(I["stories"])
before = {e["decision_id"]: json.dumps(e, ensure_ascii=False, sort_keys=True) for e in d["entries"]}
seen = set()
for e in d["entries"]:
    k = e["decision_id"]
    if k in ids:
        seen.add(k); e["story"] = I["stories"][k]; e["story_by"] = I["by"]; e["story_date"] = I["date"]
        have = {json.dumps(p, sort_keys=True) for p in e["positions"]}
        for p in I["positions_added"][k]:
            assert json.dumps(p, sort_keys=True) not in have, ("already present", k); e["positions"].append(p)
assert seen == ids, seen
for e in d["entries"]:
    if e["decision_id"] not in ids: assert json.dumps(e, ensure_ascii=False, sort_keys=True) == before[e["decision_id"]]
nb = json.dumps(d, ensure_ascii=False, indent=1).encode(); assert b"\r" not in nb
Path(out).write_bytes(nb); print("entries", len(d["entries"]), "changed", sorted(ids), hashlib.sha256(b).hexdigest()[:12], "->", hashlib.sha256(nb).hexdigest()[:12])
