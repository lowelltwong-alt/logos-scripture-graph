"""Write the list of every statement in Acts' closed rows that a record reader called false, from the readers' own reports. usage (from sp_durable): mk_rowf.py DRAFT_DISPUTES.json DRAFT_ANSWERS.json OUT.json
SET_RIGHT is the orchestrating session's own reading of the drafted corrections; every finding named in it must be one the draft follows, for that passage."""
import glob, hashlib, json, re, sys
from pathlib import Path
ROWS = "Acts/fix_pass/applied/rows_after_fix_lanes.v3.jsonl"; load = lambda p: json.loads(Path(p).read_text(encoding="utf-8"))
SET_RIGHT = {"075": ["K19-02"], "077": ["K19-01"], "111": ["K22-02"], "112": ["K22-01"], "114": ["K23-01"], "126": ["K25-01"], "130": ["K26-01", "K26-07", "K26-08"], "131": ["K27-01"], "135": ["K28-01"], "137": ["K28-04", "K28-05"], "139": [],
             "146": ["K30-01"], "148": ["K31-01"], "149": ["K31-02"], "151": ["K31-03", "K31-07", "K31-08"], "154": ["K32-05", "K32-06"]}
rows = {r["decision_id"]: r for r in map(json.loads, Path(ROWS).read_text(encoding="utf-8").splitlines())}; D = {e["decision_id"]: e for e in load(sys.argv[1])["entries"]}
follow = {(e["id"], f) for e in load(sys.argv[2])["edits"] for f in re.findall(r"[KP]\d+-\d+", json.dumps(e["because"]))}; items, bad = [], []
for p in sorted(glob.glob("Acts/decision_trail/readers/*/record_check_*.json"), key=lambda p: (Path(p).parent.name[0], int(Path(p).parent.name[1:]))):
    d = load(p); gr = {g["decision_id"]: g["grade"] for g in d["grades"]}
    if d["boundary_wrong"]: bad.append("%s calls a boundary wrong" % d["reader"])
    for y in d["row_statements_false"]:
        i, t = y["decision_id"], y["text"]; s = i[-3:]; at = [k for k, v in rows[i].items() if isinstance(v, str) and t in v]
        if len(at) != 1 or s not in SET_RIGHT: bad.append("%s %s: stands in %s" % (d["reader"], i, at)); continue
        bad += ["%s: %s is not followed there" % (i, f) for f in SET_RIGHT[s] if (s, f) not in follow]
        items.append({"reader": d["reader"], "decision_id": i, "grade_by_that_reader": gr[i], "row_field": at[0], "statement": t, "why_the_reader_calls_it_false": y["why"], "verse": y["verse"],
          "quoted_in_the_entry_at": ["positions/%d/%s" % (n, k) for n, q in enumerate(D[i]["positions"]) for k in ("view", "evidence") if t in q[k]], "set_right_in_the_drafted_entry_by": SET_RIGHT[s] or None, "report": p.replace("\\", "/")})
if bad: print("REFUSED", bad); sys.exit(1)
o = {"schema": "m8_row_statements_called_false.v1", "book": "Acts", "what": "Every statement in the closed rows that a record reader called false. No row has been changed. The coordinating session decides what is done with them (rulings R10 and R13).",
     "rows_file": ROWS, "rows_sha256": hashlib.sha256(Path(ROWS).read_bytes()).hexdigest(), "drafted_corrections": "in Acts/disputes.json %s; answers digest %s" % tuple(hashlib.sha256(Path(q).read_bytes()).hexdigest()[:12] for q in sys.argv[1:3]), "statements": len(items), "passages": len({x["decision_id"] for x in items}), "items": items}
Path(sys.argv[3]).write_text(json.dumps(o, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n"); print({k: o[k] for k in ("statements", "passages")}, "different statements", len({(x["decision_id"], x["statement"]) for x in items}))
