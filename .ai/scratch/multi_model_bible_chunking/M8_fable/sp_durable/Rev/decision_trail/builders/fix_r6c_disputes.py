"""Replace exact words in named fields of Rev/disputes.json; everything else stays the same.
Each old text must stand once in its field and nowhere else in that entry; each new text must not stand there yet.
usage: fix_r6c_disputes.py DISPUTES_IN EXPECT12 INPUTS_JSON OUT CHANGES_OUT"""
import hashlib, json, sys
from pathlib import Path
src, exp, inp, out, chg = sys.argv[1:6]
b = Path(src).read_bytes(); assert hashlib.sha256(b).hexdigest()[:12] == exp, "input digest"
d = json.loads(b); assert json.dumps(d, ensure_ascii=False, indent=1).encode() == b, "serialisation differs"
F = json.load(open(inp, encoding="utf-8"))["fixes"]
E = {e["decision_id"]: e for e in d["entries"]}; before = {k: json.loads(json.dumps(e)) for k, e in E.items()}
hits = [0]
def put(v, old, new):
    if isinstance(v, str): hits[0] += v.count(old); return v.replace(old, new)
    if isinstance(v, list): return [put(x, old, new) for x in v]
    if isinstance(v, dict): return {k: put(x, old, new) for k, x in v.items()}
    return v
for f in F:
    e = E[f["decision_id"]]; whole = json.dumps(e, ensure_ascii=False); hits[0] = 0
    assert whole.count(json.dumps(f["old"], ensure_ascii=False)[1:-1]) == 1, ("old words in entry", f["decision_id"], f["field"])
    assert json.dumps(f["new"], ensure_ascii=False)[1:-1] not in whole, ("new words already there", f["decision_id"], f["field"])
    e[f["field"]] = put(e[f["field"]], f["old"], f["new"]); assert hits[0] == 1, (f["decision_id"], f["field"], hits[0])
want = {(f["decision_id"], f["field"]) for f in F}
got = {(k, x) for k, e in E.items() for x in set(e) | set(before[k]) if e.get(x) != before[k].get(x)}; assert got == want, got ^ want
nb = json.dumps(d, ensure_ascii=False, indent=1).encode(); assert b"\r" not in nb
Path(out).write_bytes(nb)
json.dump([{"where": "%s/%s" % w, "before": before[w[0]][w[1]], "after": E[w[0]][w[1]]} for w in sorted(want)], open(chg, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
print("entries", len(E), "fields changed", len(want), hashlib.sha256(b).hexdigest()[:12], "->", hashlib.sha256(nb).hexdigest()[:12])
