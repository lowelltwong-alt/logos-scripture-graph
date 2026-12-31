"""Does a reader's own view of a JSONL pack hold every value of every item? For each item, each leaf string value (spaces squeezed) is looked for in the
view (spaces squeezed); also each leaf value is looked for in the run's tool results (Read line-number prefixes stripped). Prints per-field counts of values
missing from the view and from the results. A supplementary measure only: the coordinating session's rule measures against the source given.
usage: view_contains.py PACK.jsonl VIEW.txt AGENT_RECORD.jsonl OUT.json"""
import collections, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); sq = lambda s: re.sub(r"\s+", " ", s).strip()  # noqa: E731
pack = [json.loads(l) for l in Path(sys.argv[1]).read_text(encoding="utf-8").splitlines() if l.strip()]; view = sq(Path(sys.argv[2]).read_text(encoding="utf-8"))
back = []
for l in Path(sys.argv[3]).read_text(encoding="utf-8").splitlines():
    if not l.strip(): continue
    c = (json.loads(l).get("message") or {}).get("content")
    for b in c if isinstance(c, list) else []:
        if b.get("type") == "tool_result":
            q = b.get("content"); q = q if isinstance(q, str) else "\n".join(x.get("text", "") for x in q or [] if isinstance(x, dict)); back.append(sq(re.sub(r"(?m)^ *\d+[\t\u2192]", "", q)))
B = "\n".join(back)
def leaves(x, path=""):
    if isinstance(x, dict):
        for k, v in x.items(): yield from leaves(v, path + "." + k if path else k)
    elif isinstance(x, list):
        for v in x: yield from leaves(v, path + "[]")
    elif isinstance(x, str) and sq(x): yield path, sq(x)
tot, miss_v, miss_b, ex = collections.Counter(), collections.Counter(), collections.Counter(), {}
for it in pack:
    for p, v in leaves(it):
        tot[p] += 1
        if v not in view: miss_v[p] += 1; ex.setdefault("view:" + p, v[:120])
        if v not in B: miss_b[p] += 1; ex.setdefault("results:" + p, v[:120])
n, mv, mb = sum(tot.values()), sum(miss_v.values()), sum(miss_b.values())
out = {"items": len(pack), "leaf_values": n, "missing_from_view": mv, "missing_from_results": mb, "share_in_view": round(100 * (n - mv) / n, 2), "share_in_results": round(100 * (n - mb) / n, 2),
       "by_field": {p: {"values": tot[p], "missing_from_view": miss_v[p], "missing_from_results": miss_b[p]} for p in tot}, "examples": ex}
with open(sys.argv[4], "x", encoding="utf-8", newline="\n") as fh: fh.write(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print("items %d leaf values %d | in view %.2f%% (%d missing) | in tool results %.2f%% (%d missing)" % (len(pack), n, out["share_in_view"], mv, out["share_in_results"], mb))
for p in tot:
    if miss_v[p] or miss_b[p]: print("  %-28s values %4d  missing view %4d  results %4d" % (p, tot[p], miss_v[p], miss_b[p]))
