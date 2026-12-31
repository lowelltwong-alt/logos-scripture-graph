"""Every step note (a leaf text of rows_checked) of which the part's first judge was shown less than 99%, with the row, reviewer and field. Written to unseen_notes.v1.json."""
import collections, json, re
from read_coverage_rev import *
reg = {r["run"]: r for r in map(json.loads, open("worker_register.v1.jsonl", encoding="utf-8"))}; out = []; tot = collections.Counter(); un = collections.Counter()
def walk(x, path=""):
    if isinstance(x, dict):
        for k, v in x.items(): yield from walk(v, path + "." + k if path else k)
    elif isinstance(x, list):
        for i, v in enumerate(x): yield from walk(v, "%s[%d]" % (path, i))
    elif isinstance(x, str) and x.strip(): yield path, x
for P in ("W3", "W4", "W5", "W6", "W8", "W9", "W10"):
    r = reg["rev_review_pb_%s_a1#e1" % P.lower()]; seen = shown(next(TD.glob("agent-*%s*.jsonl" % r["agent_id"])))
    for l in ("L1", "L1F", "L2", "L2O"):
        for c in json.loads((R / ("review/landed/lens_%s_%s.json" % (l, P))).read_text(encoding="utf-8"))["rows_checked"]:
            for path, t in walk(c):
                if path == "row_id": continue
                ps = list(pieces(sq(t))); n = sum(map(len, ps)); m = sum(len(p) for p in ps if p not in seen); tot[(P, l)] += n; un[(P, l)] += m
                if n and m / n > .01: out.append({"part": P, "lane": l, "row_id": c["row_id"], "field": path, "unseen": round(m / n, 2), "text": t})
json.dump(out, open("unseen_notes.v1.json", "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
for P in ("W3", "W4", "W5", "W6", "W8", "W9", "W10"): print(P, {l: "%dK of %dK" % (un[(P, l)] // 1000, tot[(P, l)] // 1000) for l in ("L1", "L1F", "L2", "L2O")}, "texts", sum(1 for x in out if x["part"] == P), "chars", sum(len(x["text"]) for x in out if x["part"] == P))
it = json.load(open("settled_against.v2.json", encoding="utf-8"))["items"]; need = {i for x in it for i in re.findall(r"W\d+-\d{3}", x["row_id"])}; s = [x for x in out if x["row_id"] in need]; print("on rows with a settled point:", len(s), "texts", sum(len(x["text"]) for x in s), "chars, rows", len({x["row_id"] for x in s})); s2 = [x for x in s if x["lane"] in ("L2", "L2O")]; print("   of these L2 and L2O:", sum(len(x["text"]) for x in s2))
f = collections.Counter(re.sub(r"\[\d+\]", "", x["field"]) for x in out); print(f.most_common(12))
