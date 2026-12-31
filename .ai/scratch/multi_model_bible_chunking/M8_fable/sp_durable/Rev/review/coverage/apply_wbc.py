"""apply_wbc.py [RULING] [OUT]: apply the class ruling's own changes (old, new; same_change_as skipped) to the draft book, compare with the judge's patched book, and list which fields changed."""
import collections, hashlib, json, re, sys
from pathlib import Path
S = Path(__file__).resolve().parents[1]; d = json.loads((S / "lane_WBC/ruling_WBC.json").read_text(encoding="utf-8")); I = json.loads((S / "wb/class_ids.v1.json").read_text(encoding="utf-8")); sha = lambda b: hashlib.sha256(b).hexdigest()
raw = (S / "wb/draft_book_c26.jsonl").read_bytes(); R = [json.loads(l) for l in raw.decode("utf-8").splitlines()]; B = {r["decision_id"]: r for r in R}; O = {r["decision_id"]: json.loads(json.dumps(r)) for r in R}; J = {r["decision_id"]: r for r in map(json.loads, (S / "lane_WBC/work/t_patched.jsonl").read_text(encoding="utf-8").splitlines())}
F = collections.Counter(); diff = []
for k in B:
    for f in B[k]:
        if B[k][f] != J[k][f]: F[f] += 1; diff.append((k, f))
print("draft", sha(raw)[:12], "| fields changed by the judge's patched book:", dict(F), "in", len({k for k, _ in diff}), "rows; same rows and keys:", list(B) == list(J) and all(list(B[k]) == list(J[k]) for k in B))
ch = []; seen = set()
for c in d["classes"]:
    for key in ("rewrite", "swap", "swap_sides", "tier_to", "changes"):
        for x in c.get(key) if isinstance(c.get(key), list) else []:
            if isinstance(x, dict) and x.get("old") and x.get("new"): v = I[x["id"]]; ch.append((v["row_id"], v["field"], x["old"], x["new"], x["id"]))
g = d["repeated_wording"]; print("changes with old and new:", len(ch), "| repeated wording keys", {k: (len(v) if isinstance(v, (list, dict)) else str(v)[:60]) for k, v in g.items()})
print({c["class"]: {k: (len(v) if isinstance(v, list) else v) for k, v in c.items() if k in ("keep", "tier_to", "swap_sides", "rewrite", "end_review", "swap", "changes")} for c in d["classes"]})
gk = re.compile("[\u0370-\u03ff\u1f00-\u1fff]+[^A-Za-z0-9(\\[]*"); T = lambda r: re.findall("[\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e7f]+", json.dumps(r, ensure_ascii=False)); print("Greek words changed in", sum(collections.Counter(T(B[k])) != collections.Counter(T(J[k])) for k in B), "rows")

# apply them, longest old first within a field, and compare
S2 = {k: json.loads(json.dumps(B[k])) for k in B}; miss = []; done = 0
def put(row, f, o, n):
    m = re.match(r"(\w+)\[(\d+)\]$", f)
    if m:
        v = row[m[1]]; i = int(m[2]); n0 = v[i].count(o)
        if n0 == 1: v[i] = v[i].replace(o, n)
        return n0
    v = row[f]
    if isinstance(v, str):
        if v.count(o) != 1: return v.count(o)
        row[f] = v.replace(o, n); return 1
    h = [i for i, e in enumerate(v) if isinstance(e, str) and o in e]
    if len(h) != 1 or v[h[0]].count(o) != 1: return len(h)
    v[h[0]] = v[h[0]].replace(o, n); return 1
for x in g['runs']:
    for y in (x.get('rewrite') or []) if isinstance(x.get('rewrite'), list) else [x['rewrite']] if isinstance(x.get('rewrite'), dict) else []:
        ch.append((y.get('row_id') or y.get('row'), y.get('field'), y['old'], y['new'], 'G'))
uniq = list(dict.fromkeys((r, f, o, n) for r, f, o, n, _ in sorted(ch, key=lambda c: c[4] != 'G'))); print("distinct", len(uniq))
for r, f, o, n in uniq:
    k = put(S2[r], f, o, n)
    if k == 1: done += 1
    else: miss.append((r, f, k, o[:60]))
N = next(c for c in d["classes"] if c["class"] == "N"); sw = lambda s: re.sub(r"\b(near|far|Near|Far)\b", lambda m: {"near": "far", "far": "near", "Near": "Far", "Far": "Near"}[m[0]], s); ns = 0
for i in N["swap_sides"]:
    v = I[i]; s = v["sentence"]; k = put(S2[v["row_id"]], v["field"], s, sw(s)); ns += k == 1
    if k != 1: print("  swap", i, v["row_id"], "sentence already changed by another class", k)
for r, f, k, o in list(miss):
    print("  open:", r, f, "|", next((x for x in re.split(r"(?<=[.])\s", J[r][f]) if "22:16" in x), "")[:200])
print("swaps applied", ns, "of", len(N["swap_sides"]))
for k in B:
    for f in B[k]:
        if S2[k][f] != J[k][f] and isinstance(J[k][f], str):
            A_, B_ = re.split(r"(?<=[.])\s", S2[k][f]), re.split(r"(?<=[.])\s", J[k][f]); z = [(x, y) for x, y in zip(A_, B_) if x != y][:1]; print("  unlike", k, f, len(A_), len(B_), [w[:230] for w in (z[0] if z else ())])
rest = [(k, f) for k in B for f in B[k] if S2[k][f] != J[k][f]]; print("applied", done, "not found once:", miss[:5], len(miss), "| fields still unlike the judge's book:", len(rest), rest[:12])
