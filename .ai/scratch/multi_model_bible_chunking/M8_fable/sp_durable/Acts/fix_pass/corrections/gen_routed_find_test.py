"""Write the end-review item for Acts' find test (rulings R282 point 2 and R284). Every fact is read from the runs' own records;
the owner's words are copied from the rulings file, never typed. It names no passage in its text: the item is about the index and its lookup script.
usage (from sp_durable): gen_routed_find_test.py ORCHESTRATOR_RULINGS.md OUT.jsonl   (OUT is create-only)"""
import hashlib, json, re, sys
from pathlib import Path
RUL, OUT = map(Path, sys.argv[1:3]); E = []
def need(ok, why):
    if not ok: E.append(why)
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()                       # noqa: E731
J = lambda p: json.loads(Path(p).read_text(encoding="utf-8"))                          # noqa: E731
text = RUL.read_text(encoding="utf-8"); m = re.search(r"^## R282 .*?(?=^## R283 )", text, re.S | re.M); need(m, "R282 isn't in the rulings file")
sec = m[0] if m else ""; words = [x[1:].strip() for x in sec.splitlines() if x.startswith(">")]
need(len(words) == 9 and "NOT MET" in words[0] and words[0].startswith("Yes, I authorize Acts"), f"the owner's words don't have the form expected: {len(words)} lines")
tr = J("Acts/decision_trail/trail_reader_test.v1.json"); now, before = tr["find_test"], tr["earlier_find_tests"]
need(len(before) == 1, "more than one earlier find test"); runs = []
for k, e in (("FT1", before[0]), ("FT2", now)):
    p = f"Acts/decision_trail/find_tests/{k}/find_test_{k}.json"; v = J(f"Acts/decision_trail/find_tests/{k}/verify_{k}.json"); d = J(p)
    need(e["record"] == p and e["record_sha256"] == sha(p) == v["deliverable_sha256"], f"{k}: the record isn't the one the reader test names")
    need(v["steps_as_the_standard_counts"] == len(d["steps"]) == e["steps"] == 4 and v["limit"] == 3 and v["passed"] is False, f"{k}: not four lookups against three")
    need(v["answer_decision_id"] == v["three_hardest"][0] and not v["quotes_not_in_the_index"], f"{k}: its answer isn't the hardest decision, or a quote isn't in the index")
    opts = [re.findall(r"--(hardest|unit|open|trail)\b", s["command"])[-1] for s in d["steps"]]
    need(sorted(opts) == ["hardest", "open", "trail", "unit"], f"{k}: other lookups than expected: {opts}")
    runs.append({"run": v["run"], "reader_model": d["reviewer_model"], "record": "sp_durable/" + p, "record_sha256": sha(p), "index_read_sha256": d["index_sha256"],
                 "lookups": len(opts), "lookups_in_order":
                 [{"hardest": "the list of the hardest", "unit": "the passage's page", "open": "its open items", "trail": "its trail"}[o] for o in opts],
                 "limit": v["limit"], "result": "NOT MET", "reached": "the hardest decision on the list, with the reason it was decided so"})
item = {"schema": "m8_fable_end_review_item.v1", "id": "Acts-FIND-TEST", "book": "Acts", "kind": "find_test_not_met", "status": "open", "decision_ids": [],
        "what": "Acts closes with its find test NOT MET. A new reader must reach one of the three hardest decisions, and say why it was decided so, in three lookups or fewer. "
                "Two readers tried, each on the index then in force. Both reached the hardest decision and gave the reason, and both took four lookups: the list of the hardest, the passage's page, "
                "its open items and its trail. The question for the end review: is the find test of Acts to stand as not met, or is it to be run again once the lookup script and the index have been improved?",
        "standard_unchanged": "The limit stays at three lookups (sp_durable/campaign/decision_index/STANDARD_DRAFT.v1.md).",
        "runs": runs,
        "owner_words": {"who": "Lowell, the owner", "words": words, "copied_from": "ORCHESTRATOR_RULINGS.md, R282 (2026-12-29T23:28Z), in the coordinating session's notes folder", "section_sha256": hashlib.sha256(sec.encode("utf-8")).hexdigest()},
        "covers": "Acts only, and this one finding only. It covers no other book, no other requirement, no passage, no merge and no publishing.",
        "depends_on": ["both records above, byte for byte", "the limit of three lookups", "the owner's words above", "every other requirement being met: the go to close is given only when the trail check on the final rows shows this one item unmet and no other (ruling R284)"],
        "no_exception_in_code": "The closer Acts uses asks nothing about the find test, so no exception was built or installed (ruling R284). Its silence is not a pass: the trail check still says not met.",
        "why_four": "Being looked into by the coordinating session (R282, point 3), for the books after Acts and Matthew.",
        "campaign_candidate": 168, "routed_by": "the Acts orchestrator, by rulings R282 (point 2) and R284"}
if E: sys.exit("REFUSED:\n  " + "\n  ".join(E))
with open(OUT, "x", encoding="utf-8", newline="\n") as f: f.write(json.dumps(item, ensure_ascii=False) + "\n")
print(OUT.name, sha(OUT))
