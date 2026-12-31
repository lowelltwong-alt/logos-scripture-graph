"""Matthew's points for the end review that the decision record doesn't carry (gen_open_questions.py).
The two findings of record reader K74 came after the last correction of the record. Its words are taken from its report by script; none is typed here.
usage: gen_open_questions.py SP_MATT OUT.md (create-only)"""
import hashlib, json, sys
from pathlib import Path
b, out = Path(sys.argv[1]), Path(sys.argv[2])
rel = "decision_trail/readers/K74/record_check_K74.json"
raw = Path(sys.argv[3] if len(sys.argv) > 3 else b / rel).read_bytes(); assert b"\r" not in raw
d = json.loads(raw); now = json.loads((b / "disputes.json").read_bytes()); at = {e["decision_id"]: e for e in now["entries"]}
assert hashlib.sha256((b / "disputes.json").read_bytes()).hexdigest() == d["disputes_sha256"], "the record isn't the one K74 read"
t = ["# Matthew: points for the end review that the decision record doesn't carry", "",
     "All other open points stand in `routed_items*.jsonl`, and the record names each one under the decision it belongs to. The points here came from",
     "the last record reader, K74, after the last correction of the record. None of them says that a statement is false, and none concerns a break or",
     "the grade of a reason: K74 graded all five reasons real.", "",
     "**Why the record was left as K74 read it.** The present entries of 24:45-24:51 and 15:12-15:14 count as read because K74 read them exactly as they",
     "stand. Putting its words in would leave two entries that no reader has read in that form. The fix-up rounds are used up (OW-40), so its words",
     "are kept here for the end review. The reader test lists both findings under `not_followed`.", "",
     f"Source: `{rel}`, sha256 `{hashlib.sha256(raw).hexdigest()}`. It read `disputes.json` `{d['disputes_sha256']}`.", ""]
n = 0
for x in d["decisions"]:
    for f in (x["entry_faults"] or []) + (x["story_faults"] or []):
        n += 1; assert f["kind"] == "missing" and len(f["fixes"]) == 1 and at[x["decision_id"]]["story"].count(f["fixes"][0]["old"]) == 1
        t += [f"## {n}. {x['decision_id']} ({', '.join(at[x['decision_id']]['spans'])}), finding {f['id']}: the story leaves something out", "",
              f"- The reader's reason: {f['why']}", f"- Its source: {f['record']}", f"- The story says: \"{f['fixes'][0]['old']}\"",
              f"- The reader would write: \"{f['fixes'][0]['new']}\"", ""]
assert n == 2
t += ["## 3. A remark of K74 that it did not count as a fault", "", f"\"{d['note']}\"", ""]
s = "\n".join(t)
with open(out, "x", encoding="utf-8", newline="\n") as fh: fh.write(s)
print(n, "findings;", len(s), "characters;", hashlib.sha256(s.encode()).hexdigest()[:12])
