import json, re
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\811667503927\scratchpad\mark_rv\fix" + "\\"
a = [json.loads(x) for x in open(OUT + "rows_fixed.jsonl", encoding="utf-8").read().split("\n") if x]
pat = re.compile(r"(?<![\d:.])(?:Mark\.)?(11[:.](?:[1-9]|1[01])|13[:.][1-4])(?!\d)")
for r in a:
    if r["decision_id"] in ("W8-001", "W9-007", "W9-014"): continue
    for f, v in r.items():
        for s in (v if isinstance(v, list) else [v]):
            if isinstance(s, str):
                last = -999
                for m in pat.finditer(s):
                    if m.start() - last > 60: print(r["decision_id"], f[:14], "|", s[max(0, m.start() - 55):m.end() + 55]); last = m.start()
