import json, re
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\811667503927\scratchpad\mark_rv\fix" + "\\"
a = [json.loads(x) for x in open(OUT + "rows_fixed.jsonl", encoding="utf-8").read().split("\n") if x]
for name, pat in (("R40", r"Augustin|Catholic|Orthodox|Protestant|Lutheran|Reformed|Chalcedon|\btraditions?\b|interpreters|scholars|criticism|general reference knowledge|commentators"),
                  ("BARE", r"\((MEASURED|REPORTED)\)"), ("CODE", r"\b[123]?[A-Z]{2,3}\.\d+\.\d+"), ("SCENE", r"cast and scene"), ("CONT", r"\bcontinuation\b"), ("PH", r"TBD|TODO|XXX|\?\?\?|\{|\}")):
    for r in a:
        for f, v in r.items():
            for s in (v if isinstance(v, list) else [v]):
                if isinstance(s, str):
                    for m in re.finditer(pat, s): print(name, r["decision_id"], f, "|", s[max(0, m.start() - 70):m.end() + 60])
