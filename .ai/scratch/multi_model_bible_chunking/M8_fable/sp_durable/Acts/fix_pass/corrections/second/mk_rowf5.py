"""Add to the list of row statements called false the one that a reader gave only as a 'false' finding (K4-13), and write the two end-review items for row sentences the readers' own later words touch.
usage (from sp_durable): mk_rowf4.py ROWS_FALSE_v3.json OUT_LIST.json OUT_ITEMS.jsonl"""
import hashlib, json, sys
from pathlib import Path
src, out, outi = map(Path, sys.argv[1:4])
for p in (out, outi):
    if p.exists(): sys.exit("REFUSED: %s exists" % p)
d = json.loads(src.read_text(encoding="utf-8")); B = "Acts/decision_trail/readers/"
rows = {json.loads(l)["decision_id"]: json.loads(l) for l in Path(d["rows_file"]).read_text(encoding="utf-8").splitlines()}
ent = {e["decision_id"]: e for e in json.loads(Path("Acts/disputes.json").read_text(encoding="utf-8"))["entries"]}
def load(rel): b = Path(rel).read_bytes(); return json.loads(b.decode("utf-8")), hashlib.sha256(b).hexdigest()
k4, k4d = load(B + "K4/record_check_K4.json"); l4, l4d = load(B + "K4/later_answer_K4.json"); l21, l21d = load(B + "K21/later_answer_K21.json")
i13 = [i for i, f in enumerate(k4["findings"]) if f["id"] == "K4-13"][0]; f = k4["findings"][i13]
stmt = "Paul denies the temple charge twice in the same words"; ex = "whose story of expulsion and shared trade explains why Paul lodges with them"
for did, s in (("M8-Acts-132", stmt), ("M8-Acts-095", ex)):
    if rows[did]["boundary_rationale"].count(s) != 1 or ent[did]["positions"][0]["view"].count(s) != 1: sys.exit("REFUSED: %s: words not found once in the row and the entry" % did)
if not f["text"].startswith(stmt) or f["kind"] != "false": sys.exit("REFUSED: K4-13")
G = {g["decision_id"]: g["grade"] for g in k4["grades"]}
d["also_called_false_in_a_finding"] = [{"reader": "K4", "decision_id": "M8-Acts-132", "grade_by_that_reader": G["M8-Acts-132"], "row_field": "boundary_rationale", "statement": stmt, "why_the_reader_calls_it_false": f["why"], "verse": "Acts.24.18", "quoted_in_the_entry_at": ["positions/0/view"], "set_right_in_the_drafted_entry_by": ["K4-13", "K4-14"], "report": B + "K4/record_check_K4.json", "marked_as": "a finding of kind 'false' (K4-13); the report's own list row_statements_false does not name it"}]
d["what"] = "Every statement in the closed rows that a record reader called false. The marks in items stand in the reports' own lists (row_statements_false); a statement called false only in a finding stands under also_called_false_in_a_finding. No row has been changed (ruling R253, point 2)."
d["statements_with_those_in_findings"] = d["statements"] + 1; d["passages_with_those_in_findings"] = len({i["decision_id"] for i in d["items"] + d["also_called_false_in_a_finding"]})
it = d.pop("items"); al = d.pop("also_called_false_in_a_finding"); d["items"] = it; d["also_called_false_in_a_finding"] = al
out.write_bytes((json.dumps(d, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
def ans(x, did): return [(i, a) for i, a in enumerate(x["answers"]) if a["decision_id"] == did][0]
j4, a4 = ans(l4, "M8-Acts-132"); j21, a21 = ans(l21, "M8-Acts-095")
q4 = a4["why"][a4["why"].index("Apart from the grade:"):]; s = a21["why"].index("The writer's own words still put it"); q21 = a21["why"][s:]
END = " The row is closed: its words stay as they are and no break changes."
def item(n, verse, sent, what, words): return {"id": "Acts-ROWS-%s" % n, "book": "Acts", "kind": "wording", "decision_ids": ["M8-Acts-%s" % n], "verse": verse, "field": "boundary_rationale", "status": "open", "what": "A point of wording in the passage's own reasons, not a question about its edges. " + what + END, "row_sentence": sent, "reader_words": words, "note": "The row stays as it is (the coordinating session's ruling R253, point 2). This item stands in this file only: the passage's entry was not changed after its reader's later answer.", "routed_by": "the Acts orchestrator, after the readers' later answers (R270)"}
I = [item("095", "18:3", ex, "In its reasons for the break the writer says of Aquila and Priscilla: “%s”. Record reader K21 (claude-sonnet-5-6) says of this, in its later answer: “%s” The entry's story says the same as the writer." % (ex, q21), [{"reader": "K21", "reader_model": "claude-sonnet-5-6", "words": q21, "source": {"file": "sp_durable/" + B + "K21/later_answer_K21.json", "sha256": l21d, "path": "/answers/%d/why" % j21}}]),
     item("132", "24:12; 24:18", stmt, "In its reasons for the break the writer says: “%s”. Record reader K4 (claude-sonnet-5-6) calls this false: “%s” In its later answer it says: “%s” The entry's reason carries the correction in K4's words." % (stmt, f["why"], q4), [{"reader": "K4", "reader_model": "claude-sonnet-5-6", "words": f["why"], "source": {"file": "sp_durable/" + B + "K4/record_check_K4.json", "sha256": k4d, "path": "/findings/%d/why" % i13}}, {"reader": "K4", "reader_model": "claude-sonnet-5-6", "words": q4, "source": {"file": "sp_durable/" + B + "K4/later_answer_K4.json", "sha256": l4d, "path": "/answers/%d/why" % j4}}])]
outi.write_bytes("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in I).encode("utf-8"))
print(d["marks"], d["statements"], d["passages"], d["statements_with_those_in_findings"], d["passages_with_those_in_findings"]); print("\n".join(x["id"] + ": " + x["what"] for x in I))
