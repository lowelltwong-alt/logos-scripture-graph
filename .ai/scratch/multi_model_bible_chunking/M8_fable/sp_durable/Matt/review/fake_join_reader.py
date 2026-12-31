"""Rehearsal only: write the S and R files of a made-up reader's two join packets into its sittings' folders, after fake_reader.py.
Packet 91: both middle rows asked to become one, called very close, and no seam marked; packet 92: all kept, the seam marked.
usage: fake_join_reader.py OUT_PREFIX     (writes OUT_PREFIX1/S91.json, R91.json and OUT_PREFIX2/S92.json, R92.json)"""
import json, sys
from pathlib import Path
F = sys.argv[1]; H = Path(__file__).resolve().parent; J = [json.loads(x) for x in (H / "r1/joins/reviewed_rows.jsonl").read_text(encoding="utf-8").split("\n") if x]
R = {x["decision_id"]: x for n in ("1", "2", "3") for f in Path(F + n).glob("R*.json") for x in json.loads(f.read_text(encoding="utf-8"))["rows"]}
for n, d, mine, seams in ((91, "1", J[:4], []), (92, "2", J[4:], ["22:14/22:15"])):
    rows = [dict(R[r["decision_id"]]) for r in mine]
    if n == 91:
        both = mine[1]["span"].split("-")[0] + "-" + mine[2]["span"].split("-")[1]
        for k in (1, 2): rows[k].update(verdict="change", kind="boundary", note="made up", closeness="very close", proposed=[both]); rows[k].pop("claims_wrong", None)
    (Path(F + d) / ("S%d.json" % n)).write_text(json.dumps({"packet": n, "seams": seams, "unsure": []}), encoding="utf-8")
    (Path(F + d) / ("R%d.json" % n)).write_text(json.dumps({"packet": n, "rows": rows, "open_end_rulings": [], "end_review": []}, ensure_ascii=False), encoding="utf-8")
print("join files written")
