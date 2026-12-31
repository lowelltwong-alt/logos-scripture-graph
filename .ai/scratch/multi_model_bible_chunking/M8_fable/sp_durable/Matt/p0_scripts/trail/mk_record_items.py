"""Append RECORD-01 (162, record reader K4's wording point) and RECORD-02 (004, record reader K5's completeness point, P15 proposed) to routed_items.addendum_2, routed to the end review under OW-40 after the last fix round. Quotes are copied from the readers' filed records.
usage: mk_record_items.py SP OUT.jsonl (create-only; OUT = the old addendum_2 plus two lines)"""
import hashlib, json, sys
from pathlib import Path
SP = Path(sys.argv[1]); M = SP / "Matt"; old = (M / "fable_end_review/routed_items.addendum_2.jsonl").read_text(encoding="utf-8"); assert old.endswith("\n") and "RECORD-0" not in old
rs = hashlib.sha256((M / "review/r1/rows_fixed.b6.jsonl").read_bytes()).hexdigest()
K4 = json.loads((M / "decision_trail/readers/K4/record_check_K4.json").read_text(encoding="utf-8")); K5 = json.loads((M / "decision_trail/readers/K5/record_check_K5.json").read_text(encoding="utf-8"))
k4 = [x for x in K4["row_statements_false"] if x["decision_id"] == "M8-Matt-162"]; assert len(k4) == 1; k4 = k4[0]
k5 = [f for d in K5["decisions"] if d["decision_id"] == "M8-Matt-004" for f in d["entry_faults"]]; assert len(k5) == 1; k5 = k5[0]
base = {"schema": "m8_fable_end_review_item.v1", "book": "Matt", "ruling": "route_to_fable", "rows_sha256": rs, "status": "open"}
a = {**base, "id": "RECORD-01", "from": "record reader K4 (claude-sonnet-5-5), in its check of the decision record",
     "decision": "The passage stands as it is. This is a point of wording found after the last fix round, so under OW-40 it goes to the end review.",
     "order": "Record reader K4 called a statement in the passage's own reasons imprecise, not a wrong boundary. The %s says: \"%s\". K4 wrote: \"%s\"" % (k4["field"], k4["text"], k4["why"]),
     "source": "Matt/decision_trail/readers/K4/record_check_K4.json, row_statements_false, M8-Matt-162", "decision_ids": ["M8-Matt-162"]}
b = {**base, "id": "RECORD-02", "from": "record reader K5 (claude-sonnet-5-5), the one blind confirm lane after the third writing",
     "decision": "The entry stands as it is. This is a point of completeness found after the confirm lane, so under OW-40 it goes to the end review, with the proposed fix below.",
     "order": "Record reader K5 called the entry incomplete: \"%s\" Proposed fix, not applied: P15 (Matt/p0_scripts/trail/p_k11.py) makes every blind reader's question that is attached to a passage but filed at a verse outside it say where it was filed, as \"Sonnet asked (filed at 1:17, just before this passage): ...\". MEASURED on the record as installed after K5: it changes the escalation of 98 entries with 146 notes; Matt/p0_scripts/trail/p15_check.py finds 0 faults (removing the notes gives the old text exactly; every note's verse lies outside its passage on the side it names); no story changes." % k5["why"],
     "source": "Matt/decision_trail/readers/K5/record_check_K5.json, decisions, M8-Matt-004, entry_faults", "decision_ids": ["M8-Matt-004"]}
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(old + json.dumps(a, ensure_ascii=False) + "\n" + json.dumps(b, ensure_ascii=False) + "\n"); print("ok", rs[:12])
