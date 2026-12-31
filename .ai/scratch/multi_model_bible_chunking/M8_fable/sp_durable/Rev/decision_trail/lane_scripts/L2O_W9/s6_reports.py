import json, re, collections
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W9\work"
c = json.load(open(W + r"\t_cite.txt", encoding="utf-8-sig"))
print("cite:", {k: (v if not isinstance(v, (list, dict)) else len(v)) for k, v in c.items()})
w = open(W + r"\t_wpart.txt", encoding="utf-8-sig").read()
try:
    wj = json.loads(w[w.find("{"):])
    print("wpart:", {k: (v if not isinstance(v, (list, dict)) else len(v)) for k, v in wj.items()})
    for k, v in wj.items():
        if isinstance(v, list):
            kinds = collections.Counter(re.sub(r"^W9-\d+ \S+: ", "", x)[:40] if isinstance(x, str) else str(x)[:40] for x in v)
            print("  ", k, kinds.most_common(6))
except Exception as e:
    print("wpart parse", e)
rep = json.load(open(W + r"\W9_rows.jsonl.validator_report.json", encoding="utf-8-sig"))
print("report keys:", list(rep.keys()))
for name in ("web_quotes", "universals", "register"):
    m = rep.get("members", {}).get(name) or rep.get(name) or {}
    s = json.dumps(m, ensure_ascii=False)
    print(name, "len", len(s), s[:700])
