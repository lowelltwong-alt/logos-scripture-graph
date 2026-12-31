import json, sys
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBQ1\work"
FILES = ["W1_rows.jsonl", "W2_rows.jsonl", "W3_rows.jsonl", "draft_W4_rows.jsonl", "W5_rows.jsonl",
         "draft_W6_rows.jsonl", "W7_rows.jsonl", "W8_rows.jsonl", "W9_rows.jsonl", "W10_rows.jsonl"]
rows = []
for f in FILES:
    for ln in open(W + "\\" + f, encoding="utf-8", newline="\n").read().split("\n"):
        if ln.strip():
            rows.append(json.loads(ln))
mode = sys.argv[1]
if mode == "list":
    out = []
    for r in rows:
        out.append("%s %s %s %s" % (r.get("decision_id"), r.get("span", "").replace("Rev.", ""),
                                    r.get("unit_type"), r.get("confidence")))
    print(len(rows)); print(" | ".join(out))
    print("keys:", sorted(rows[0].keys()))
elif mode == "grep":
    # grep ROWID FIELD NEEDLE... : count occurrences and print 200 chars of context
    rid, field = sys.argv[2], sys.argv[3]
    r = [x for x in rows if x.get("decision_id") == rid][0]
    v = r[field]; s = v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)
    for needle in sys.argv[4:]:
        n = s.count(needle); i = s.find(needle)
        print(rid, field, repr(needle), "count", n, "::", s[max(0, i - 200): i + len(needle) + 260] if i >= 0 else "")
