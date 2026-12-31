"""Append RECORD-03 (171: record reader K4's later answer, still thin, quoted byte for byte from later_answer_K4.json; the same question as JUDGE-04) to routed_items.addendum_2.
usage: mk_record03.py SP OUT.jsonl (create-only; OUT = the filed addendum_2 plus one line)"""
import hashlib, json, sys
from pathlib import Path
SP = Path(sys.argv[1]); M = SP / "Matt"; old = (M / "fable_end_review/routed_items.addendum_2.jsonl").read_text(encoding="utf-8"); assert old.endswith("\n") and "RECORD-03" not in old and '"JUDGE-04"' in old
la_p = M / "decision_trail/readers/K4/later_answer_K4.json"; la = json.loads(la_p.read_text(encoding="utf-8")); a = [x for x in la["answers"] if x["decision_id"] == "M8-Matt-171"]; assert len(a) == 1 and a[0]["grade"] == "thin"; why = a[0]["why"]
assert why in la["reply"]
it = {"schema": "m8_fable_end_review_item.v1", "book": "Matt", "id": "RECORD-03", "from": "record reader K4 (claude-sonnet-5-5), asked again after the entries were corrected",
      "ruling": "route_to_fable", "decision": "The passage stands as it is. The reason stays graded thin on record: K4's first mark and its later answer both stand, and nothing was changed by hand. The same question is JUDGE-04.",
      "order": "Record reader K4, asked again with the standard's neutral question, still grades the reason thin. Its later answer, word for word: \"%s\" This is the same question as JUDGE-04." % why,
      "later_answer": {"file": "Matt/decision_trail/readers/K4/later_answer_K4.json", "sha256": hashlib.sha256(la_p.read_bytes()).hexdigest(), "decision_id": "M8-Matt-171", "grade": "thin", "why": why},
      "source": "Matt/decision_trail/readers/K4/later_answer_K4.json, answers, M8-Matt-171", "rows_sha256": hashlib.sha256((M / "review/r1/rows_fixed.b6.jsonl").read_bytes()).hexdigest(),
      "also_on_this_passage": ["JUDGE-04"], "status": "open", "decision_ids": ["M8-Matt-171"]}
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(old + json.dumps(it, ensure_ascii=False) + "\n"); print("ok", why[:60])
