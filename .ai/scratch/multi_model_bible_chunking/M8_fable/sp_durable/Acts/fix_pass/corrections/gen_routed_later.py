"""One open end-review item for each reason a reader still calls thin when asked again (Lowell's OW-40; ruling R210; the form is Matthew's addendum_8).
A later "false" is refused here: it may not be sent on. usage (from sp_durable): gen_routed_later.py LATER_DIR OUT.jsonl   (create-only; writes nothing when no answer is thin)"""
import hashlib, json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); D, out = Path(sys.argv[1]), Path(sys.argv[2]); L, bad = [], []
for p in sorted(D.glob("later_answer_K*.json"), key=lambda p: int(p.stem.split("_K")[1])):
    b = p.read_bytes(); x = json.loads(b); k = p.stem.split("_")[-1]
    for a in x["answers"]:
        n = a["decision_id"][-3:]
        if a["grade"] == "false": bad.append((k, n))
        if a["grade"] != "thin": continue
        L.append({"schema": "m8_fable_end_review_item.v1", "book": "Acts", "ruling": "route_to_fable", "status": "open", "id": "Acts-THIN-%s-%s" % (k, n),
            "from": "record reader %s (%s), asked once more with the standard's question, in its later answer" % (k, x["run"]),
            "decision": "The passage stands as it is. Asked once more, with the entry as it then stood, record reader %s still grades the reason thin. Under OW-40 and the standard it goes to the end review: the fix-up rounds are used up, and the rows are closed." % k,
            "order": "Record reader %s, asked again, graded the reason of this passage thin. Its words are under later_answer. Say whether the break stands, and give the reason that is missing." % k,
            "later_answer": a["why"], "source": {"path": "decision_trail/readers/%s/%s" % (k, p.name), "sha256": hashlib.sha256(b).hexdigest()}, "decision_ids": [a["decision_id"]],
            "routed_by": "the coordinating session's ruling R210 (2026-12-22), by script gen_routed_later.py"})
if bad: sys.exit("REFUSED: a later answer 'false' cannot be sent on: %s" % bad)
if L: out.open("x", encoding="utf-8", newline="\n").write("".join(json.dumps(i, ensure_ascii=False) + "\n" for i in L))
print(len(L), "still thin", [i["id"] for i in L])
