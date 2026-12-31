import json, sys, textwrap
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1_W8\work"
p = W + r"\W8_rows.jsonl"
rows = [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()]
mode = sys.argv[1]
if mode == "keys":
    print(len(rows), "rows")
    print(list(rows[0].keys()))
    for r in rows:
        print(r.get("decision_id"), r.get("span"), r.get("unit_type"), r.get("confidence"))
else:
    out = []
    for r in rows:
        out.append("=" * 20 + " " + r.get("decision_id"))
        for k, v in r.items():
            s = json.dumps(v, ensure_ascii=False) if not isinstance(v, str) else v
            for i, chunk in enumerate(textwrap.wrap(s, 1200) or [""]):
                out.append((k + " :: " if i == 0 else "    ") + chunk)
    with open(W + r"\rows_view.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out) + "\n")
    print("wrote", len(out), "lines")
