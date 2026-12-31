"""Share of the rebuilt viewer output (as read) that a reader was shown: all lines >=25 chars, and the same with pure bookkeeping row fields left out (reasons only).
usage: measure_nometa.py AGENT.jsonl BEFORE DIR -> prints overall and least per decision, both ways, and the lowest five"""
import collections, json, re, sys
from pathlib import Path
rec, before, D = sys.argv[1], sys.argv[2], Path(sys.argv[3]); R = []
META = re.compile(r"^(book|model_id|chunk_index\w*|review_status|language|parent_collection|writer_\w*|non_authorizing\w*|strong_or_hebrew_tags_used|wj_or\w*)(\[\d+\])?:")
for l in open(rec, encoding="utf-8"):
    o = json.loads(l)
    if o.get("timestamp", "") >= before: break
    for c in ((o.get("message") or {}).get("content") if isinstance((o.get("message") or {}).get("content"), list) else []):
        if c.get("type") == "tool_result": t = c.get("content"); R.append("".join(x.get("text", "") for x in t) if isinstance(t, list) else str(t))
blob = "\n".join("\n".join(re.sub(r"^\s*\d+\t", "", x) for x in t.split("\n")) for t in R); A, B = collections.defaultdict(lambda: [0, 0]), collections.defaultdict(lambda: [0, 0])
for p in sorted(D.glob("*.txt")):
    d, c = p.stem.split("_", 1)
    for x in [x.strip() for x in p.read_text(encoding="utf-8").split("\n") if len(x.strip()) >= 25]:
        s = x in blob; A[d][0] += 1; A[d][1] += s
        if not (c == "reasons" and META.match(x)): B[d][0] += 1; B[d][1] += s
for nm, X in (("all", A), ("no_bookkeeping", B)):
    t, s = sum(v[0] for v in X.values()), sum(v[1] for v in X.values()); per = sorted((v[1] / v[0], d) for d, v in X.items())
    print(nm, "share %.4f" % (s / t), "least %.4f %s" % per[0][::-1] if False else "least %s %.4f" % (per[0][1], per[0][0]), "under99", sum(1 for r, _ in per if r < 0.99), "lowest", [(d, round(r, 3)) for r, d in per[:4]])
