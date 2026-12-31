"""delta_080.json: the still_open of 080 said nothing is open; addendum_5's FCROW-01 (filed under 065) names 13:9/13:10, this passage's front edge, so the record's generator now lists it as sent on.
The new sentence is built from FCROW-01's own words; the span of 065 is read from the final rows. usage: mk_delta_080.py SP_MATT OUT (create-only)"""
import json, sys
from pathlib import Path
B = Path(sys.argv[1]); R = {json.loads(l)["decision_id"]: json.loads(l) for l in (B / "review/r1/rows_fixed.b8.jsonl").read_text(encoding="utf-8").splitlines() if l}
it = [json.loads(l) for l in (B / "fable_end_review/routed_items.addendum_5.jsonl").read_text(encoding="utf-8").splitlines() if l and json.loads(l)["id"] == "FCROW-01"][0]
w1 = "At 13:9 the call is followed by 13:10 (narrator: disciples approach, 'εἶπον αὐτῷ'), so it is not a doorway there."; w2 = "So the claim that the call is not a doorway at 13:43 is contradicted by the text."
assert w1 in it["order"] and w2 in it["order"] and it["decision_ids"] == ["M8-Matt-065"]
sp = R["M8-Matt-065"]["span"].replace("Matt.", "").replace(".", ":").replace("-", "-")
new = "One question went to the end review under the passage %s: a reader who checked our corrections afterwards found the row there wrong to say that the call to hear opens no new saying at 13:43, and it agreed that at 13:9, this passage's front edge, the call opens none, since at 13:10 the narrator brings the disciples forward." % sp
d = [{"item": "FCROW-01", "decision": "080", "field": "still_open", "was": "Nothing is open.", "new": new, "sources": [["Q"]],
      "why": "The routed item FCROW-01 (fable_end_review/routed_items.addendum_5.jsonl, filed under M8-Matt-065) names 13:9/13:10, the front edge of this passage, so the record's generator lists it here as sent on to the end review and 'Nothing is open.' no longer stands (check_record.py: nothing open, but sent on). The new sentence states only what FCROW-01 says: the confirm reader's words 'At 13:9 the call is followed by 13:10 (narrator: disciples approach, ...), so it is not a doorway there' and '... the claim that the call is not a doorway at 13:43 is contradicted by the text'."}]
open(sys.argv[2], "x", encoding="utf-8", newline="\n").write(json.dumps(d, ensure_ascii=False, indent=1) + "\n"); print(new)
