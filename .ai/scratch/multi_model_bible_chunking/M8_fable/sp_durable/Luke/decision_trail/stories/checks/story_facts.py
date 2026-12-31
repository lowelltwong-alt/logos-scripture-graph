import collections, json, re, glob
from pathlib import Path
T = Path("Luke/decision_trail/readers"); rows = [json.loads(l) for l in open("Luke/close/rows_final.v3.jsonl", encoding="utf-8")]; R = {r["decision_id"][-3:]: r for r in rows}; order = [r["decision_id"][-3:] for r in sorted(rows, key=lambda r: r["chunk_index_in_book"])]
E = {i: ["%s:%s" % p for p in re.findall(r"\.(\d+)\.(\d+)", R[i]["span"])] for i in R}; nxt = dict(zip(order, order[1:])); k = lambda s: tuple(map(int, s.split(":"))); own, uns = {}, {}
for w, ls in (("RS", ("S1", "S2", "S3", "J")), ("RF", ("F1", "F2", "F3"))):
    J = [json.loads(p.read_text(encoding="utf-8")) for l in ls for p in sorted((T / w / l).glob("S[0-9][0-9].json"))]; own[w] = {s.split("/")[1] for j in J for s in j["seams"]}; uns[w] = {(u if isinstance(u, str) else u["seam"]).split("/")[-1] for j in J for u in j.get("unsure", [])}
V = {w: {x["decision_id"][-3:]: x for x in json.load(open(T / w / ("review_%s.json" % w), encoding="utf-8"))["rows"]} for w in own}
for w in V: V[w]["149"] = V[w]["123"]
D = {}
for p in sorted(glob.glob("Luke/decision_trail/stories/b0[1-8].json")): D.update(json.load(open(p, encoding="utf-8")))
Q = collections.defaultdict(list)
for l in open("Luke/fable_end_review/routed_items.v1.jsonl", encoding="utf-8"):
    x = json.loads(l)
    for d in x.get("decision_ids") or []: Q[d[-3:]].append(x)
near = lambda w, i: sorted({u for u in uns[w] if k(E[i][0]) <= k(u) <= (k(E[nxt[i]][0]) if i in nxt else (99, 9))}, key=k)
