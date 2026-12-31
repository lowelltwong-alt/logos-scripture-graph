import collections, json, sys
from read_coverage_rev import *
reg = {r["run"]: r for r in map(json.loads, open("worker_register.v1.jsonl", encoding="utf-8"))}
for run in sys.argv[1:]:
    r = reg["rev_review_%s_a1#e1" % run]; part = run.split("_")[1].upper(); seen = shown(next(TD.glob("agent-*%s*.jsonl" % r["agent_id"]))); D = rows(R / ("writer_landed/%s/%s_rows%s.jsonl" % (part, part, "_fx1" if run.startswith("pb2") else "")))
    c = collections.defaultdict(lambda: [0, 0]); ex = {}
    for d in D:
        for k, v in d.items():
            for t in leaves(v):
                for p in pieces(sq(t)):
                    c[k][0] += len(p)
                    if p not in seen: c[k][1] += len(p); ex.setdefault(k, p)
    print("==", run, {k: "%d%% of %d unseen" % (100 * b / a, a) for k, (a, b) in c.items() if b}); print("   e.g.", {k: v[:90] for k, v in list(ex.items())[:3]})
    # the same text under a looser measure: 30-character pieces, letters and digits only
    f = lambda s: re.sub(r"[\W_]+", "", s); S2 = f(seen); T = [f(t) for d in D for t in leaves(d)]; P = [t[i:i + 30] for t in T for i in range(0, len(t), 30) if len(t[i:i + 30]) >= 12]; print("   looser measure: %.4f" % (sum(p in S2 for p in P) / len(P)))
