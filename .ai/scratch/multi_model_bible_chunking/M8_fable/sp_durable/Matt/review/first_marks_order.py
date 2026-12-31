"""Did each blind reader save its own first division of a packet before any tool result showed it our rows or the book plan? Read from the runs' own records; prints and files counts and times only.
usage, from SP: first_marks_order.py OUT.json RECORDS_FOLDER"""
import json, re, sys
from pathlib import Path
O, PS = Path(sys.argv[1]), Path(sys.argv[2]); L = lambda p: [json.loads(x) for x in p.read_text(encoding="utf-8").splitlines() if x.strip()]; sq = lambda s: re.sub(r"[\s\\\"“”*`|>#-]+", " ", s)  # noqa: E731
rows = L(Path("Matt/review/r1/reviewed_rows.jsonl")); pr = {r["decision_id"]: [sq(r[f])[20:90] for f in ("boundary_rationale", "strongest_rejected_alternative") if len(sq(r[f])) > 95] for r in rows}
plan = [sq(x)[10:90] for x in Path("Matt/book_strategy_Matt.md").read_text(encoding="utf-8").splitlines() if len(sq(x)) > 120]; tx = " ".join(sq(p.read_text(encoding="utf-8")) for g in ("packets", "joins/packets") for p in sorted(Path("Matt/review/r1", g).glob("P*_text.md"))); cut = [x for x in plan if x in tx]; plan = [x for x in plan if x not in tx]; ag = {r["execution_id"]: r["agent_id"] for r in L(Path("Matt/matt_review_attempt_receipts.jsonl")) if r["record_kind"] == "launch"}; R = {}
for lane in ("S1", "S2", "S3", "F1", "F2", "F3"):
    e = "matt_reader_%s_a1#e1" % lane; d = Path("Matt/decision_trail/readers") / ("RF" if lane[0] == "F" else "RS") / lane; names = sorted(p.name for p in d.glob("S[0-9][0-9].json")); saved, seen_row, seen_plan, use = {}, {}, None, {}
    for i, ln in enumerate(open(PS / ("agent-%s.jsonl" % ag[e]), encoding="utf-8")):
        try: m = json.loads(ln)
        except ValueError: continue
        c = (m.get("message") or {}).get("content"); t = m.get("timestamp")
        for b in c if isinstance(c, list) else []:
            if b.get("type") == "tool_use":
                s = json.dumps(b["input"], ensure_ascii=False)
                for n in names:
                    if n in s and (b["name"] in ("Write", "Edit") and str(b["input"].get("file_path", "")).replace("\\", "/").endswith(n) or b["name"] == "Bash" and re.search(r">|write|dump", s)): use[b["id"]] = use.get(b["id"], []) + [n]
            elif b.get("type") == "tool_result":
                for n in use.get(b.get("tool_use_id"), []):
                    if not b.get("is_error"): saved.setdefault(n, (i, t))
                q = b.get("content"); q = sq(q if isinstance(q, str) else " ".join(x.get("text", "") for x in q or [] if isinstance(x, dict)))
                for k, v in pr.items():
                    if k not in seen_row and any(x in q for x in v): seen_row[k] = (i, t)
                if not seen_plan and any(x in q for x in plan): seen_plan = (i, t)
    # a row must not be shown before the division that covers its opening verse is saved
    bad, cover = [], {}
    for n in names:
        j = json.loads((d / n).read_text(encoding="utf-8")); cover[n] = j
    first_row = min(seen_row.values()) if seen_row else None; last_save = max(saved.values()) if saved else None
    R[lane] = {"run": e, "first_divisions": len(names), "saved_at": {n: saved.get(n, (None, None))[1] for n in names}, "not_found_saved": [n for n in names if n not in saved], "last_first_division_saved": last_save and last_save[1], "first_row_text_shown": first_row and first_row[1], "rows_shown": len(seen_row), "plan_first_shown": seen_plan and seen_plan[1],
               "all_divisions_saved_before_any_row_was_shown": bool(first_row and last_save and last_save[0] < first_row[0] and len(saved) == len(names)), "all_divisions_saved_before_the_plan_was_shown": len(saved) == len(names) and (seen_plan is None or last_save[0] < seen_plan[0])}
    print(lane, {k: v for k, v in R[lane].items() if k not in ("saved_at", "run")})
O.write_bytes((json.dumps({"schema": "m8_matt_first_marks_order.v1", "book": "Matt", "how": "MEASURED from the runs' own records by review/first_marks_order.py: a division counts as saved at the tool result that confirms its file; a row or the plan counts as shown at the first tool result that holds a 70-character stretch of it. %d stretch(es) of the plan that also stand in the readers' text files are left out: they are quoted verses." % len(cut), "readers": R}, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
