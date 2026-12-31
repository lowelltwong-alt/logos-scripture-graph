"""claims_check.v1.json with the two finds from Acts' script (check_place_claims_acts.py, 659 statements, 120 read by hand here) and, for every wrong statement, whether it carries a boundary argument (read, not computed).
usage: add_hits.py CLAIMS_IN.json CLAIMS_OUT.json"""
import json, sys
from pathlib import Path
d = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")); L = d["false_or_too_wide"]
L += [{"decision_id": "M8-Matt-004", "field": "device_notes", "says": "the pair returns at 2:13 and 2:14", "true": "the pair returns at 2:13-14 and again at 2:20-21", "kind": "incomplete list", "first_found_here": False, "found_by": "Acts' session", "proposed_fix": "add 2:20 and 2:21"},
      {"decision_id": "M8-Matt-156", "field": "device_notes", "says": "the warning of 24:4 comes back twice more in this speech", "true": "the verb comes back three times after 24:4: at 24:5, 24:11 and 24:24, as the row's own list shows", "kind": "wrong count", "first_found_here": True, "proposed_fix": "say 'three times more'"}]
A = {"004": ("no", "a note"), "114": ("no", "the echo at 18:31 is a remark; the close at 17:23 rests on the disciples' grief and the new scene at 17:24"), "116": ("weakly", "18:1 and 18:4 still frame the exchange; only the list of other places is short"),
     "122": ("weakly", "the seam 19:2/19:3 rests on the arrival of new opponents; the list of the participle's places supports it a little"), "126": ("no", "an evidence entry on wording"),
     "148": ("yes", "the seam 23:7/23:8 is argued from the shift to the second person at 23:8, and the second person already stands at 23:3; the emphatic pronoun of 23:8 is still there"), "154": ("weakly", "the address to the city opens the unit whatever the count"),
     "156": ("no", "a note; the seam 24:8/24:9 does not use it"), "180": ("weakly", "the change of place at 26:30 stands without the list"), "186": ("no", "a note"), "199": ("no", "a note"), "207": ("weakly", "the echo of 24:3 at the book's last clause stands; 'only' is too wide")}
for x in L: x["argues_a_boundary"], x["why"] = A[x["decision_id"][-3:]]
d["second_source"] = {"script": "Acts/p0_scripts/check_place_claims_acts.py, run by Acts' session on the landed writer rows", "hold": 539, "to_read_by_hand": 120, "real": 2, "note": "this file's own scripts missed both, because the sentences say 'returns' and 'comes back' and not 'stands at' or 'only'"}
Path(sys.argv[2]).write_bytes((json.dumps(d, ensure_ascii=False, indent=1) + "\n").encode("utf-8")); print(len(L), [x["decision_id"][-3:] for x in L if x["argues_a_boundary"] == "yes"])
