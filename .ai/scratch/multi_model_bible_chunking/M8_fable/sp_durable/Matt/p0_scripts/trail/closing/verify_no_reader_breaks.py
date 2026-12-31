"""Closing-notes check of the breaks shown_before.v3 lists as drawn first by no reader. For each break, from the readers' own files:
 - blind readers (decision_trail/readers/RS|RF/*/S*.json): is it among 'seams' (their breaks; then the list is wrong) or among 'unsure' (v2: the first draft read 'starts', a key these files lack);
 - confirm readers (review/r1/confirm/C1..C6/E*.json): the parts whose passages' text holds the break's second verse, in order; whether the FIRST such part
   draws a start there (then the list is wrong, by shown_before's own rule 'a confirm reader's break counts at the first part whose text holds it') and
   whether a LATER part does (stated beside the count).
usage (from SP/Matt): verify_23.py OUT.json   (create-only)"""
import hashlib, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); SB = Path("decision_trail/readers/shown_before.v3.json"); D = json.loads(SB.read_text(encoding="utf-8")); L = D["drawn_first_by_no_reader"]
cv = lambda v: tuple(int(x) for x in v.split(":"))  # noqa: E731
blind = sorted(p for k in ("RS", "RF") for p in Path("decision_trail/readers", k).glob("*/S*.json"))
conf = {c: sorted(Path("review/r1/confirm", c).glob("E*.json"), key=lambda p: int(re.sub(r"\D", "", p.stem))) for c in ("C1", "C2", "C3", "C4", "C5", "C6")}
out = []
for b in L:
    v2 = b.split("/")[1]; rec = {"break": b, "blind_starts": [], "blind_unsure": [], "confirm": []}
    for p in blind:
        d = json.loads(p.read_text(encoding="utf-8")); r = p.relative_to("decision_trail/readers").as_posix()
        assert "seams" in d and "unsure" in d, r
        if b in d["seams"]: rec["blind_starts"].append(r)
        if b in (d.get("unsure") or []): rec["blind_unsure"].append(r)
    for c, fs in conf.items():
        parts = []
        for p in fs:
            for q in json.loads(p.read_text(encoding="utf-8"))["passages"]:
                if cv(q["from"]) <= cv(v2) <= cv(q["to"]) and cv(q["from"]) < cv(v2):
                    parts.append({"file": p.name, "passage": q["from"] + "-" + q["to"], "start_drawn": [s.get("sure") for s in q.get("starts") or [] if s["at"] == v2], "doubt": any(x["at"] == v2 for x in q.get("doubts") or [])})
        if parts: rec["confirm"].append({"reader": c, "first_part": parts[0], "later_parts_drawing_it": [x for x in parts[1:] if x["start_drawn"]]})
    rec["first_drawn_by_someone"] = bool(rec["blind_starts"] or any(x["first_part"]["start_drawn"] for x in rec["confirm"]))
    rec["drawn_later_by_a_confirm_reader"] = [x["reader"] + " " + y["file"] for x in rec["confirm"] for y in x["later_parts_drawing_it"]]
    out.append(rec)
bad = [r["break"] for r in out if r["first_drawn_by_someone"]]
rep = {"schema": "m8_matt_no_reader_breaks_check.v1", "source": {"path": "Matt/" + SB.as_posix(), "sha256": hashlib.sha256(SB.read_bytes()).hexdigest()}, "listed": len(L), "first_drawn_by_someone": bad,
       "count_stands": not bad, "unsure_marks_by_blind_readers": {r["break"]: r["blind_unsure"] for r in out if r["blind_unsure"]}, "drawn_later_by_a_confirm_reader": {r["break"]: r["drawn_later_by_a_confirm_reader"] for r in out if r["drawn_later_by_a_confirm_reader"]}, "breaks": out}
Path(sys.argv[1]).open("x", encoding="utf-8", newline="\n").write(json.dumps(rep, ensure_ascii=False, indent=1) + "\n")
print("listed", len(L), "| first drawn by someone", bad, "| unsure", rep["unsure_marks_by_blind_readers"], "| drawn later", rep["drawn_later_by_a_confirm_reader"])
