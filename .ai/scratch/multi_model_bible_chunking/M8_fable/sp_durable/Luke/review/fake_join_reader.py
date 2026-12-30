import json, sys
from pathlib import Path
F, J = sys.argv[1], Path(sys.argv[2]); J.mkdir(exist_ok=True)
R = {x["decision_id"]: x for n in ("1", "2", "3") for f in Path(F + n).glob("R*.json") for x in json.loads(f.read_text(encoding="utf-8"))["rows"]}
sets = {91: (["M8-Luke-%03d" % i for i in (48, 49, 50, 51)], []), 92: (["M8-Luke-%03d" % i for i in (104, 105, 106, 107)], ["18:30/18:31"])}
for n, (ids, seams) in sets.items():
    rows = [dict(R[i]) for i in ids]
    if n == 91:
        for k in (1, 2): rows[k].update(verdict="change", kind="boundary", note="made up", closeness="very close", proposed=["Luke.8.40-Luke.9.6"])
    (J / ("S%d.json" % n)).write_text(json.dumps({"packet": n, "seams": seams, "unsure": []}), encoding="utf-8"); (J / ("R%d.json" % n)).write_text(json.dumps({"packet": n, "rows": rows, "end_review": []}, ensure_ascii=False), encoding="utf-8")
