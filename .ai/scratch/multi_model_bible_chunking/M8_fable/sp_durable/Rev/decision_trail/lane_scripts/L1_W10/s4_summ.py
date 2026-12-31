import json, collections
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1_W10\work"
rep = json.load(open(W + r"\W10_rows.jsonl.validator_report.json", encoding="utf-8"))
SKIP = {"role_vocabulary", "definition", "granularity", "role_assignment", "a4_window_rule", "mirror_reading", "stdout", "far_side_citations_detail"}
out = []
for name in ("refs_mirror", "universals", "register"):
    m = rep.get(name)
    out.append("== %s status=%s" % (name, m.get("status")))
    for k, v in m.items():
        if k in SKIP: continue
        if isinstance(v, list) and v:
            c = collections.Counter()
            for it in v:
                if isinstance(it, dict):
                    c[str(it.get("rule") or it.get("check") or it.get("kind") or it.get("type") or it.get("code") or it.get("term") or "?")] += 1
            out.append("  list %s n=%d %s" % (k, len(v), dict(c.most_common(10))))
            for it in v[:3]:
                out.append("    e.g. " + json.dumps(it, ensure_ascii=False)[:220])
        elif isinstance(v, dict):
            out.append("  dict %s %s" % (k, json.dumps(v, ensure_ascii=False)[:300]))
open(W + r"\s4_out.txt", "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
print(len(out), "lines")
