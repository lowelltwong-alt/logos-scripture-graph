"""Did Fable save its own division of Hebrews before a tool result showed it our rows or the book plan? Read from the run's own record; files counts and times only. The form is Luke's (Luke/review/first_marks_order.py).
usage: first_marks_order.py HEB_FOLDER RECORD_OF_RF.jsonl FIRST_DIVISION.txt OUT.json"""
import hashlib, json, re, sys
from pathlib import Path
H, P, FD, O = (Path(x) for x in sys.argv[1:5]); L = lambda p: [json.loads(x) for x in p.read_text(encoding="utf-8").split("\n") if x.strip()]; sq = lambda s: re.sub(r"[\s\\\"“”*`|>#-]+", " ", s)  # noqa: E731
rows = L(H / "review/Heb_rows.v1.jsonl"); pr = {r["decision_id"]: [sq(r[f])[20:90] for f in ("boundary_rationale", "strongest_rejected_alternative") if len(sq(r[f])) > 95] for r in rows}; plan = [sq(x)[10:90] for x in (H / "book_strategy_Heb.md").read_text(encoding="utf-8").split("\n") if len(sq(x)) > 120]
name, body = "my_reading_first.txt", FD.read_text(encoding="utf-8"); seg = [x for x in re.split(r"\s*\|\s*|\n", body) if re.match(r"\d+:\d", x)]; saved = same = seen_plan = seen_spans = None; seen_row, use, cmd = {}, set(), {}; t = None
for i, ln in enumerate(open(P, encoding="utf-8")):
    m = json.loads(ln); t = m.get("timestamp") or t; c = (m.get("message") or {}).get("content")
    for b in c if isinstance(c, list) else []:
        if b.get("type") == "tool_use":
            s = json.dumps(b["input"], ensure_ascii=False)
            if name in s and re.search(r"cat >|write", s) and seg[0] in s and seg[-1] in s: use.add(b["id"]); cmd[b["id"]] = str(b["input"].get("command"))
        elif b.get("type") == "tool_result":
            q = b.get("content"); q = q if isinstance(q, str) else " ".join(x.get("text", "") for x in q or [] if isinstance(x, dict)); z = sq(q); spans = sum(r["span"] in q for r in rows)
            if b.get("tool_use_id") in use and not b.get("is_error") and not saved: saved = (i, t); same = {"spans_of_ours_in_the_same_result": spans, "the_file_is_written_first_in_that_command": cmd[b["tool_use_id"]].index(name) < cmd[b["tool_use_id"]].index("t.py index") and cmd[b["tool_use_id"]].index(seg[-1]) < cmd[b["tool_use_id"]].index("t.py index")}
            for k, v in pr.items():
                if k not in seen_row and any(x in z for x in v): seen_row[k] = (i, t)
            if not seen_plan and any(x in z for x in plan): seen_plan = (i, t)
            if not seen_spans and spans > 3: seen_spans = (i, t)
fr = min(seen_row.values()); assert saved and len(seen_row) == len(rows) and len(seg) == 56
R = {"RF": {"run": "heb_reader_RF_a1#e1", "first_divisions": 1, "passages_in_it": len(seg), "saved_at": {name: saved[1]}, "not_found_saved": [], "last_first_division_saved": saved[1], "first_row_text_shown": fr[1], "rows_shown": len(seen_row), "plan_first_shown": seen_plan and seen_plan[1], "list_of_our_spans_first_shown": seen_spans and seen_spans[1], **same,
     "all_divisions_saved_before_any_row_was_shown": saved[0] < fr[0], "all_divisions_saved_before_the_plan_was_shown": seen_plan is None or saved[0] < seen_plan[0], "kept_as": "decision_trail/readers/RF_my_reading_first.txt", "first_division_sha256": hashlib.sha256(FD.read_bytes()).hexdigest()}}
O.write_bytes((json.dumps({"schema": "m8_heb_first_marks_order.v1", "book": "Heb", "how": "MEASURED from the run's own record by review/first_marks_order.py, in the form of Luke's file: the division counts as saved at the tool result that confirms its file; a row or the plan counts as shown at the first tool result that holds a 70-character stretch of it. One command wrote the division and then listed the spans of our passages, so that list came back in the same result, after the file was written.", "read_the_plan_first": "Yes. Fable had read the whole strategy and plan before it divided the text, because its brief told it to. 'First' here means before our rows, not before the plan.",
 "left_out": "RS (Sonnet). It wrote down each of its 63 readings only after our row had been shown to it, so none of them is a first division (freeze/first_divisions_2026-12-21/sonnet_order.json).", "readers": R}, ensure_ascii=False, indent=1) + "\n").encode("utf-8")); print(json.dumps(R["RF"], ensure_ascii=False))
