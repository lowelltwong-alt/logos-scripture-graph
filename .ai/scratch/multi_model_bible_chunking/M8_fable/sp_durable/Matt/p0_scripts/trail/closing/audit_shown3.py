"""Sibling audit of shown_before.v3's 'drawn_first_only_by_readers_who_had_been_shown_it': for each break, is it a break of R0 (reviewed_rows.jsonl, the rows the
blind readers were scored against in seen6.py) and of b3 (the confirm readers' C1-C4 basis), and which blind division files hold it under seams or unsure. A break
not in a reader's basis can't have been scored for that reader. usage (from SP/Matt): audit_shown3.py"""
import json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); D = json.loads(Path("decision_trail/readers/shown_before.v3.json").read_text(encoding="utf-8"))
st = lambda f: {re.findall(r"Matt\.(\d+\.\d+)", json.loads(l)["span"])[0].replace(".", ":") for l in Path(f).read_text(encoding="utf-8").splitlines() if l.strip()}  # noqa: E731
R0, R3, R8 = st("review/r1/reviewed_rows.jsonl"), st("review/r1/rows_fixed.b3.jsonl"), st("review/r1/rows_fixed.b8.jsonl")
blind = sorted(p for k in ("RS", "RF") for p in Path("decision_trail/readers", k).glob("*/S*.json"))
for o in D["drawn_first_only_by_readers_who_had_been_shown_it"]:
    b = o["break"]; v2 = b.split("/")[1]
    print(b, "| in R0", v2 in R0, "b3", v2 in R3, "b8", v2 in R8, "| drawn_first_by", sorted(o["drawn_first_by"]), "| not drawn by", sorted(o["had_it_in_the_text_and_did_not_draw_it"]),
          "| blind seams", [p.relative_to("decision_trail/readers").as_posix() for p in blind if b in json.loads(p.read_text(encoding="utf-8"))["seams"]])
print("final breaks not in R0:", sorted(R8 - R0, key=lambda v: tuple(map(int, v.split(":"))))[:40])
