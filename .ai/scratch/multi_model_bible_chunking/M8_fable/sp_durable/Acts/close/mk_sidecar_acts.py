"""Makes the file that stands beside Acts' closing receipt. The closing script asks nothing about the find test, so its
receipt is silent about it (R285 point 5); this file says NOT MET. It judges nothing and refuses if any other item is unmet.
usage, from the folder that holds Acts/: mk_sidecar_acts.py TRAIL.out SUITE.out DRYRUN.out OUT.json   (OUT must not exist)"""
import json, sys, hashlib, re
A = "Acts/"
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
J = lambda p: json.load(open(p, encoding="utf-8"))
stop = lambda m: sys.exit("REFUSED: " + m)
ROWS = A + "fix_pass/applied/rows_after_fix_lanes.v3.jsonl"
rows = sha(ROWS)
trail, suite, dry = (open(p, encoding="utf-8").read() for p in sys.argv[1:4])
unmet = [x for x in trail.splitlines() if x.startswith("UNMET")]
if len(unmet) != 1 or "find test" not in unmet[0]: stop("the trail check must show the find test unmet and nothing else; it shows %r" % unmet)
if rows not in trail: stop("the trail check is not on these rows")
if '"hard_status": "GREEN"' not in suite: stop("the validator suite is not GREEN")
m = re.search(r"^(\d+)/(\d+) gates MET", dry, re.M)
if not m or m[1] != m[2] or "UNMET" in dry: stop("a gate of the closing script is not met")
item = json.loads(open(A + "fable_end_review/routed_items.find_test.v1.jsonl", encoding="utf-8").read())
for r in item["runs"]:
    p = r["record"].replace("sp_durable/", "", 1)
    if sha(p) != r["record_sha256"]: stop("%s has changed" % p)
    if r["result"] != "NOT MET" or r["lookups"] != 4 or r["limit"] != 3: stop("%s does not say four lookups, limit three, NOT MET" % r["run"])
if len(item["runs"]) != 2: stop("two attempts are expected")
c = J(A + "close/confirm.final.v2.json"); f = J(A + "fix_pass/row_statements_called_false.v4.json")
n, p = f["statements_with_those_in_findings"], f["passages_with_those_in_findings"]
if c["rows_sha256"] != rows or f["rows_sha256"] != rows or len(c["false_and_left_for_the_end_review"]) != n or n not in c["statements_called_false_count"].values() or p not in c["statements_called_false_count"].values():
    stop("the confirm record and the list of false statements do not give the same count on these rows")
src = lambda q: {"path": q, "sha256": sha(q)}
d = {"schema": "m8_lean_close_receipt_sidecar.v1", "book": "Acts", "stands_beside": "receipts/Acts_lean_close.json",
     "receipt_sha256": None, "receipt_note": "Not made when this was written. Whoever runs the close puts the receipt's digest here.",
     "read_this_first": "Acts' find test is NOT MET. The closing script does not ask about it, so the receipt says nothing about it; that silence is not a pass.",
     "rows": {"path": ROWS, "sha256": rows},
     "find_test": {"result": "NOT MET", "limit": 3, "standard_unchanged": item["standard_unchanged"], "attempts": item["runs"], "third_attempt": "none",
                   "owner_authorization": {"ruling": "R282", **item["owner_words"]}, "covers": item["covers"], "depends_on": item["depends_on"],
                   "no_exception_in_code": item["no_exception_in_code"], "end_review_item": item["id"], "campaign_candidate": item["campaign_candidate"]},
     "trail_check": {"mode": "lean", "unmet": unmet, "accepted": sum(x.startswith("ACCEPTED") for x in trail.splitlines()), "tool": src("campaign/decision_index/check_minimum_trail.py"), "output": {"sha256": sha(sys.argv[1])}},
     "validator_suite": {"hard_status": "GREEN", "on": "a copy of the rows, byte for byte", "output": {"sha256": sha(sys.argv[2])}},
     "closing_script_dry_run": {"gates_met": int(m[1]), "of": int(m[2]), "output": {"sha256": sha(sys.argv[3])}},
     "statements_in_the_rows_called_false_by_a_reader_and_not_changed": {"statements": n, "passages": p, "list": src(A + "fix_pass/row_statements_called_false.v4.json")},
     "confirm_record": {**src(A + "close/confirm.final.v2.json"), "covers": "that every changed row and its two neighbours were checked in their final form; it does not mean that no fault was found"},
     "merge_and_publishing": "not covered by the owner's words above", "made_by": "Acts/close/mk_sidecar_acts.py"}
open(sys.argv[4], "x", encoding="utf-8", newline="\n").write(json.dumps(d, ensure_ascii=False, indent=1) + "\n")
print("written", n, "in", p, m[0], d["trail_check"]["accepted"])
