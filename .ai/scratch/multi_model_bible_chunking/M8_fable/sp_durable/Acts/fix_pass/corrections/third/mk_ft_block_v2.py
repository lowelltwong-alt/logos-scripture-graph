"""The find-test block of Acts' reader test, from the filed record and its check. It says the measured number of steps, whatever that is. Usage: mk_ft_block_v2.py NAME ORDER_FILE OUT.json (create-only, from sp_durable); NAME is FT1 or FT2, ORDER_FILE holds the lookups in the order they were run"""
import hashlib, json, sys
from pathlib import Path
N, order = sys.argv[1], Path(sys.argv[2]).read_text(encoding="utf-8").strip(); R = "Acts/decision_trail/find_tests/" + N + "/"
b = Path(R + "find_test_" + N + ".json").read_bytes(); d = json.loads(b); v = json.loads(Path(R + "verify_" + N + ".json").read_text(encoding="utf-8"))
n = v["steps_as_the_standard_counts"]
T = {"run": v["run"], "model_ordered": "claude-sonnet-5-6", "record": R + "find_test_" + N + ".json", "record_sha256": hashlib.sha256(b).hexdigest(),
 "given": ["sp_durable/Acts/decision_trail/index/decision_index_Acts.v1.jsonl", "sp_durable/campaign/decision_index/show_decision.py", "sp_durable/campaign/decision_index/GLOSSARY.v1.md"],
 "given_read_from": "the table of inputs in its brief, Acts/review/BRIEF_FIND_" + N + ".md; the last file there is the continuation contract, not an input to the lookup",
 "answer_decision_id": d["answer_decision_id"], "span": d["span"], "steps": n,
 "steps_counted_from": "the run's own transcript (" + R + "verify_" + N + ".json): " + str(n) + " runs of the lookup script: " + order + ". Its own report says " + str(len(d["steps"])) + ". A --help run is not counted.",
 "answer": d["answer"], "result": "passed" if v["passed"] else "not passed: the limit is " + str(v["limit"]) + " steps"}
with open(sys.argv[3], "x", encoding="utf-8", newline="\n") as f: f.write(json.dumps(T, ensure_ascii=False, indent=1) + "\n")
print(n, T["result"])
