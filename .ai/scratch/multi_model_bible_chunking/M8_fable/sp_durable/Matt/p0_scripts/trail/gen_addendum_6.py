"""routed_items.addendum_6.jsonl for Matthew, by script: FCPOS-01, the confirm lane FC's sitting 4 verdict on item E237 (entry 089, positions[0]). The final row 089 (rows b8) no longer carries the two
sentences the reader questions (fix items 132 and 134 rewrote it); the entry quotes the writer's first draft whole, with its pointer to those items at the end of the evidence. A point of wording found
after the last fix round: under OW-40 it goes to the end review. The record is named by path only (it pins this file's digest among its inputs).
usage: gen_addendum_6.py SP_MATT OUT.jsonl   (create-only)"""
import hashlib, json, sys
from pathlib import Path
B = Path(sys.argv[1]); H = lambda p: hashlib.sha256((B / p).read_bytes()).hexdigest(); FC4, ROWS, DIS = "decision_trail/readers/FC/s4/fc_verdicts_FC_s4.json", "review/r1/rows_fixed.b8.jsonl", "disputes.json"
D = json.loads((B / FC4).read_text(encoding="utf-8")); v = [x for x in (D.get("verdicts") or D.get("items") or D) if x["id"] == "E237"][0]; assert v["verdict"] == "false"
R = [json.loads(l) for l in (B / ROWS).read_text(encoding="utf-8").splitlines() if '"M8-Matt-089"' in l][0]; assert "both Greek" not in json.dumps(R, ensure_ascii=False)
E = [e for e in json.loads((B / DIS).read_text(encoding="utf-8"))["entries"] if e["decision_id"] == "M8-Matt-089"][0]; p0 = E["positions"][0]
s1 = "The sentence does read that way in both Greek texts"; ptr = "[The fix pass later changed the writer's words in this row: change list items 132, 134.]"; assert s1 in p0["view"] and ptr in p0["evidence"] and p0["who"].startswith("the writer")
USED = {json.loads(l)["id"] for f in sorted((B / "fable_end_review").glob("routed_items*.jsonl")) if f.name != "routed_items.addendum_6.jsonl" and ".pre_" not in f.name for l in f.read_text(encoding="utf-8").splitlines() if l.strip()}
it = {"schema": "m8_fable_end_review_item.v1", "book": "Matt", "ruling": "route_to_fable", "status": "open", "id": "FCPOS-01", "from": "the confirm lane FC, sitting 4 (matt_fixconf_FC_a1#e4), its verdict on item E237",
      "decision": "The passage and the row stand. The final row no longer says that the sentence reads so in both Greek texts, nor which churches read 13:55-56 which way: fix items 132 and 134 rewrote it. The entry's first position quotes the writer's first draft whole, with those sentences; its pointer to items 132 and 134 stands at the end of its evidence, not beside them, and the Fable reader's check that disputes the first sentence stands in the same entry (positions[2]). Whether the entry should mark the first-draft sentences where they stand is a point of wording found after the last fix round, so under OW-40 it goes to the end review.",
      "order": "The confirm reader wrote: \"%s\"" % v["why"], "source": {"path": FC4, "sha256": H(FC4), "at": "verdict on item E237", "rows": {"path": ROWS, "sha256": H(ROWS), "at": "M8-Matt-089"}, "entries": {"path": DIS, "at": "M8-Matt-089 positions[0]", "note": "named by path only; the record pins this file's digest among its inputs"}},
      "decision_ids": ["M8-Matt-089"], "routed_by": "OW-40 (a point of wording after the last fix round goes to the end review), by script gen_addendum_6.py"}
assert it["id"] not in USED
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(json.dumps(it, ensure_ascii=False) + "\n"); print("1 item: FCPOS-01 (089)")
