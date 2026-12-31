# The find-test part of the reader test, made from the landed record of FT4 and its checking script's result. Run from SP: py mk_ft4.py OUT.json
import hashlib, json, sys
from pathlib import Path
R = "Matt/decision_trail/find_tests/FT4/"; sha = lambda p: hashlib.sha256(Path(p).read_bytes().replace(b"\r\n", b"\n")).hexdigest()  # noqa: E731
J = lambda p: json.loads(Path(p).read_text(encoding="utf-8"))  # noqa: E731
IDX, DIS = "Matt/decision_trail/index/decision_index_Matt.v1.jsonl", "Matt/disputes.json"
d, v = J(R + "find_test_FT4.json"), J(R + "verify_FT4.json"); n = len(d["steps"])
assert v["passed"] is True and v["deliverable_sha256"] == sha(R + "find_test_FT4.json") and n == v["steps_as_the_standard_counts"] == len(v["lookup_script_runs"]) == 3 and len({s["command"] for s in d["steps"]}) == 3
assert d["index_sha256"] == v["index_sha256_named"] == sha(IDX) and d["disputes_sha256"] == sha(DIS), "the index or the record is not the one the finder read"
assert d["answer_decision_id"] == "M8-Matt-106" and d["answer"].strip() and not v["quotes_not_in_the_index"]
o = {"run": "matt_find_FT4_a1#e1", "model_ordered": "claude-sonnet-5-6", "record": R + "find_test_FT4.json", "record_sha256": sha(R + "find_test_FT4.json"),
     "given": [IDX, "campaign/decision_index/show_decision.py", "campaign/decision_index/GLOSSARY.v1.md"],
     "given_read_from": "its brief, review/BRIEF_FIND_FT4.md", "index_read_sha256": d["index_sha256"], "disputes_read_sha256": d["disputes_sha256"], "answer_decision_id": d["answer_decision_id"], "steps": n,
     "steps_counted_from": "the run's own record: 3 runs of the lookup script, each with its command: the list of the hardest (M8-Matt-106 first), the page of 106, and its trail. One --help run is not counted. The finder's own report also says 3. (%sverify_FT4.json, %s)" % (R, sha(R + "verify_FT4.json")[:12]),
     "answer": d["answer"], "note": "This test passed: 3 lookups, and the limit is 3. The finder was not told the limit. Two earlier tests, FT2 and FT3, took 5 and 4 and stay on record as not passed. The finder's remarks on what it could not find and what was hard to follow are in its record."}
Path(sys.argv[1]).open("x", encoding="utf-8", newline="\n").write(json.dumps(o, ensure_ascii=False, indent=1) + "\n")
print(o["record_sha256"][:12], n)
