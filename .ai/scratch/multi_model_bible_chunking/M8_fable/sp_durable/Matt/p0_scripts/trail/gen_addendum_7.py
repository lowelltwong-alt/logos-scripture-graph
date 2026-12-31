"""routed_items.addendum_7.jsonl for Matthew, by script: THIN-16-LA, record reader K65's later answer on M8-Matt-182 (asked once more with the standard's question, the entry as it now
stands): still thin. Under OW-40 and STANDARD_DRAFT line 104 the decision may close when an open item names it under decision_ids and holds the reader's reason under later_answer,
byte for byte as the later answer has it under answers. Follows THIN-16 (routed_items.addendum_4.jsonl), which stays unedited. The coordinating session's answer R210, point 2.
usage: gen_addendum_7.py SP_MATT OUT.jsonl   (create-only)"""
import hashlib, json, sys
from pathlib import Path
B = Path(sys.argv[1]); LA = "decision_trail/readers/K65/later_answer_K65.json"; A4 = "fable_end_review/routed_items.addendum_4.jsonl"
H = lambda p: hashlib.sha256((B / p).read_bytes()).hexdigest()  # noqa: E731
D = json.loads((B / LA).read_text(encoding="utf-8")); a = D["answers"]; assert len(a) == 1 and a[0]["decision_id"] == "M8-Matt-182" and a[0]["grade"] == "thin"; why = a[0]["why"]
t16 = [json.loads(l) for l in (B / A4).read_text(encoding="utf-8").splitlines() if l.strip() and json.loads(l).get("id") == "THIN-16"]; assert len(t16) == 1 and t16[0]["decision_ids"] == ["M8-Matt-182"]
USED = {json.loads(l)["id"] for f in sorted((B / "fable_end_review").glob("routed_items*.jsonl")) if ".pre_" not in f.name for l in f.read_text(encoding="utf-8").splitlines() if l.strip()}
I = "THIN-16-LA"; assert I not in USED
item = {"schema": "m8_fable_end_review_item.v1", "book": "Matt", "ruling": "route_to_fable", "status": "open", "id": I,
        "from": "record reader K65 (%s), asked once more with the standard's question, in its later answer" % D["run"],
        "decision": "The passage stands as it is. Asked once more, with the entry as it now stands, record reader K65 still grades the reason thin. It says the rival and its answer now stand in the entry, from the readers' positions, but the writer's own reason was not strengthened. Under OW-40 and the standard (STANDARD_DRAFT.v1.md line 104) it goes to the end review. This item follows THIN-16, which stays as it is.",
        "order": "Record reader K65, asked again, graded the reason of this passage thin. It wrote: \"%s\"" % why,
        "later_answer": why, "follows": {"id": "THIN-16", "path": A4, "sha256": H(A4)}, "source": {"path": LA, "sha256": H(LA)}, "decision_ids": ["M8-Matt-182"],
        "routed_by": "the coordinating session's answer R210 (2026-12-22), point 2, by script gen_addendum_7.py"}
assert item["later_answer"] == why
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(json.dumps(item, ensure_ascii=False) + "\n"); print("ok", I, len(why))
