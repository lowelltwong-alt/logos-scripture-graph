"""delta_v3.json for corrections.v15: still_open sentences that no longer stand once addendum_5 is filed, because its items name a front edge, so the record's generator lists them as sent on:
 080: 'Nothing is open.' (FCROW-01, filed under 065, names 13:9/13:10); 146: 'The confidence stands at medium.' (FCTHIN-04, filed under 145, names 22:33/22:34).
Each new sentence is one sentence, built from the routed item's own words, naming only verses the entry's facts name and none of the story check's banned labels (v1/v2 named 11:7-11:15 and used 'row').
usage: mk_delta_v3.py SP_MATT OUT (create-only)"""
import json, sys
from pathlib import Path
B = Path(sys.argv[1]); A5 = {x["id"]: x for x in map(json.loads, (B / "fable_end_review/routed_items.addendum_5.jsonl").read_text(encoding="utf-8").splitlines())}
w1 = "At 13:9 the call is followed by 13:10 (narrator: disciples approach, 'εἶπον αὐτῷ'), so it is not a doorway there."; w2 = "So the claim that the call is not a doorway at 13:43 is contradicted by the text."
assert w1 in A5["FCROW-01"]["order"] and w2 in A5["FCROW-01"]["order"] and A5["FCROW-01"]["decision_ids"] == ["M8-Matt-065"]
w3 = "names no rival of this passage at all (not 22:28/22:29, not 22:33/22:34)"; assert w3 in A5["FCTHIN-04"]["order"] and A5["FCTHIN-04"]["decision_ids"] == ["M8-Matt-145"]
d = [{"item": "FCROW-01", "decision": "080", "field": "still_open", "was": "Nothing is open.",
      "new": "One question went to the end review under an earlier passage: a reader who checked our corrections afterwards found that the call to hear at 13:43 does open a new saying, against what our reasons there said, and it agreed that at 13:9, this passage's front edge, the call opens none, since at 13:10 the narrator brings the disciples forward.",
      "sources": ["Q"], "why": "The routed item FCROW-01 (fable_end_review/routed_items.addendum_5.jsonl, filed under M8-Matt-065) names 13:9/13:10, this passage's front edge, so the generator lists it here as sent on and 'Nothing is open.' no longer stands (check_record.py: nothing open, but sent on). The new sentence states only what FCROW-01 says, from the confirm reader's words: '%s' and '%s'" % (w1, w2)},
     {"item": "FCTHIN-04", "decision": "146", "field": "still_open", "was": "The confidence stands at medium.",
      "new": "The confidence stands at medium, and a question filed under the passage before went to the end review: whether the record of that passage carries a rival at 22:33/22:34, this passage's front edge, with an answer to it.",
      "sources": ["N", "Q"], "why": "The routed item FCTHIN-04 (filed under M8-Matt-145) names 22:33/22:34, this passage's front edge, so the generator lists it here as sent on, and check_stories.py found that still_open leaves out the question sent on (Q). One sentence in, one out: the confidence sentence keeps its source (N) and adds the question (Q), from the confirm reader's words '...%s'." % w3}]
open(sys.argv[2], "x", encoding="utf-8", newline="\n").write(json.dumps(d, ensure_ascii=False, indent=1) + "\n"); print("ok", len(d))
