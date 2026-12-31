"""routed_items.addendum_8.jsonl for Matthew, by script. (1) THIN-08-LA, THIN-10-LA, THIN-17-LA and THIN-18-LA: the later answers of record readers K60, K61, K66 and K67, asked once more with the standard's
question: still thin on M8-Matt-142, 157, 194 and 204. Each holds the reader's reason under later_answer byte for byte (STANDARD_DRAFT line 104, OW-40; the coordinating session's R210). They follow the items of
addendum_4, which stays unedited. Which later answers are thin is found by script over every later answer, not typed. (2) RECORD-05: a sentence of row 073 that record readers K71 and K72 found untrue as written; the item names 075 as well, whose first verse is the edge the sentence is about.
usage: gen_addendum_8.py SP_MATT OUT.jsonl   (create-only)"""
import hashlib, json, sys
from pathlib import Path
B = Path(sys.argv[1]); A4 = "fable_end_review/routed_items.addendum_4.jsonl"
H = lambda p: hashlib.sha256((B / p).read_bytes()).hexdigest()  # noqa: E731
LN = lambda p: [json.loads(l) for l in (B / p).read_text(encoding="utf-8").splitlines() if l.strip()]  # noqa: E731
ALL = [(f.name, y) for f in sorted((B / "fable_end_review").glob("routed_items*.jsonl")) if ".pre_" not in f.name and f.name != "routed_items.addendum_8.jsonl" for y in LN("fable_end_review/" + f.name)]
USED = {y["id"] for _, y in ALL}; SENT = {y.get("later_answer") for _, y in ALL}; T4 = {y["decision_ids"][0]: y for y in LN(A4) if y["id"].startswith("THIN-")}
ROUNDS = "The fix-up rounds are used up: the rows were corrected in eight batches (review/r1/FIX_LIST.b1.json to FIX_LIST.b8.json) and confirm readers C1 to C6 read them; what was corrected after that stands in the decision record, not in the rows."
assert all((B / ("review/r1/FIX_LIST.b%d.json" % i)).is_file() for i in range(1, 9)) and not (B / "review/r1/FIX_LIST.b9.json").exists() and all((B / ("review/r1/confirm/C%d" % i)).is_dir() for i in range(1, 7))
SHORT = {"M8-Matt-142": "the reason does not answer the stronger rival, one passage for 22:1-22:14", "M8-Matt-157": "the reason does not name the live rival, that there is no break at 24:8/24:9",
         "M8-Matt-194": "the reason does not name or answer the rival that joins 27:21-27:23 to what comes before", "M8-Matt-204": "the reason does not answer the longer passage, 28:1-28:10"}
base = {"schema": "m8_fable_end_review_item.v1", "book": "Matt", "ruling": "route_to_fable", "status": "open"}; out = []
for f in sorted((B / "decision_trail/readers").glob("K*/later_answer_K*.json")):
    rel = f.relative_to(B).as_posix(); D = json.loads(f.read_text(encoding="utf-8")); k = f.parent.name
    for a in D["answers"]:
        if a["grade"] == "real" or a["why"] in SENT: continue
        d = a["decision_id"]; assert a["grade"] == "thin"; t = T4[d]; i = t["id"] + "-LA"; assert i not in USED and t["decision_ids"] == [d]
        out.append({**base, "id": i, "from": "record reader %s (%s), asked once more with the standard's question, in its later answer" % (k, D["run"]),
            "decision": "The passage stands as it is. Asked once more, with the entry as it now stands, record reader %s still grades the reason thin: %s. Under OW-40 and the standard (STANDARD_DRAFT.v1.md line 104) it goes to the end review. %s This item follows %s, which stays as it is." % (k, SHORT.pop(d), ROUNDS, t["id"]),
            "order": "Record reader %s, asked again, graded the reason of this passage thin. It wrote: \"%s\"" % (k, a["why"]), "later_answer": a["why"],
            "follows": {"id": t["id"], "path": A4, "sha256": H(A4)}, "source": {"path": rel, "sha256": H(rel)}, "decision_ids": [d], "routed_by": "the coordinating session's rulings R210 (2026-12-22) and R243 (2026-12-29), by script gen_addendum_8.py"})
assert not SHORT, SHORT
ROW = "review/r1/rows_fixed.b8.jsonl"; OLD = "A verb of speaking at 12:31"; r = [y for y in LN(ROW) if y["decision_id"] == "M8-Matt-073"]; assert len(r) == 1
s = [x + "." for x in r[0]["strongest_rejected_alternative"].rstrip(".").split(". ") if OLD in x]; assert len(s) == 1
def finds(o):
    if isinstance(o, dict):
        if "kind" in o and o.get("decision_id") == "M8-Matt-073": yield o
        for v in o.values(): yield from finds(v)
    elif isinstance(o, list):
        for v in o: yield from finds(v)
F = {}
for k in ("K71", "K72"):
    p = "decision_trail/readers/%s/record_check_%s.json" % (k, k); g = [x for x in finds(json.loads((B / p).read_text(encoding="utf-8"))) if x["where"] == "would_change_it"]; assert len(g) == 1; F[k] = (p, g[0])
i = "RECORD-05"; assert i not in USED
out.append({**base, "id": i, "from": "record readers K71 (%s) and K72 (%s), in their check of the decision record" % (F["K71"][1]["id"], F["K72"][1]["id"]),
    "decision": "The passage stands as it is. The record's own sentence on what would change the decision was put right with K71's words. The same words stand in the row's strongest_rejected_alternative; the row is not changed, because this is a point of wording found after the last correction of the rows, so under OW-40 it goes to the end review. The item names M8-Matt-075 as well, because the sentence is about the edge at 12:30/12:31, where that passage opens.",
    "order": "The row says: \"%s\" Record reader K71 wrote: \"%s\" Record reader K72 wrote: \"%s\" What the row means is a word of the narrator there." % (s[0], F["K71"][1]["why"], F["K72"][1]["why"]),
    "source": {"path": F["K71"][0], "sha256": H(F["K71"][0]), "at": F["K71"][1]["id"]}, "sources": [{"path": F["K72"][0], "sha256": H(F["K72"][0]), "at": F["K72"][1]["id"]}, {"path": ROW, "sha256": H(ROW), "at": "M8-Matt-073, strongest_rejected_alternative"}],
    "decision_ids": ["M8-Matt-073", "M8-Matt-075"], "routed_by": "by script gen_addendum_8.py"})
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write("".join(json.dumps(y, ensure_ascii=False) + "\n" for y in out)); print("ok", [(y["id"], y["decision_ids"], len(y.get("later_answer", ""))) for y in out])
print(out[-1]["order"])
