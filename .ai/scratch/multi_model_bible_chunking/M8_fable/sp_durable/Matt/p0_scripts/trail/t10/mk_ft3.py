# The find-test part of the reader test, made from the landed record of FT3 and its checking script's result. Run from SP: py mk_ft3.py OUT.json
import hashlib, json, sys
from pathlib import Path
R = "Matt/decision_trail/find_tests/FT3/"; sha = lambda p: hashlib.sha256(Path(p).read_bytes().replace(b"\r\n", b"\n")).hexdigest()  # noqa: E731
J = lambda p: json.loads(Path(p).read_text(encoding="utf-8"))  # noqa: E731
d, v = J(R + "find_test_FT3.json"), J(R + "verify_FT3.json"); n = len(d["steps"])
assert n == 4 and d["answer_decision_id"] == "M8-Matt-106" and len({s["command"] for s in d["steps"]}) == 4
o = {"run": "matt_find_FT3_a1#e1", "model_ordered": "claude-sonnet-5-6", "record": R + "find_test_FT3.json", "record_sha256": sha(R + "find_test_FT3.json"),
     "given": ["Matt/decision_trail/index/decision_index_Matt.v1.jsonl", "campaign/decision_index/show_decision.py", "campaign/decision_index/GLOSSARY.v1.md"],
     "given_read_from": "its brief, review/BRIEF_FIND_FT3.md", "answer_decision_id": d["answer_decision_id"], "steps": n,
     "steps_counted_from": "the run's own record: 4 runs of the lookup script, each with its command: the list of the hardest (M8-Matt-106 first), the page of 106, its open items, and its trail. One --help run is not counted. The finder's own report also says 4. (%sverify_FT3.json, %s)" % (R, sha(R + "verify_FT3.json")[:12]),
     "answer": d["answer"], "note": "This test did not pass: it reached the right passage in 4 lookups and the limit is 3. The finder was not told the limit. An earlier test, FT2, took 5."}
Path(sys.argv[1]).open("x", encoding="utf-8", newline="\n").write(json.dumps(o, ensure_ascii=False, indent=1) + "\n")
print(o["record_sha256"][:12], n)
