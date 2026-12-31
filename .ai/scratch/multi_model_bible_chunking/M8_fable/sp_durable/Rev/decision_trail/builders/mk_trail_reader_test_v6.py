"""trail_reader_test.v6.json = v5 with R2-50's changed_since_it_was_read item naming the field that changed (escalation, not still_open:
W5-012's still_open is the same in R2's read version adafa5f70d99 and now; its escalation changed). Supersedes v5. usage: mk_v6.py SP V5_EXPECT12 OUT"""
import hashlib, json, sys
from pathlib import Path
SP, exp, out = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3]); sha = lambda b: hashlib.sha256(b).hexdigest()
b5 = (SP / "Rev/decision_trail/trail_reader_test.v5.json").read_bytes(); assert sha(b5)[:12] == exp; d = json.loads(b5)
hit = [c for c in d["changed_since_it_was_read"] if c == {"finding": "R2-50", "of": "Rev/disputes.json", "id": "W5-012", "field": "still_open"}]
assert len(hit) == 1; hit[0]["field"] = "escalation"
d["supersedes"] = {"path": "Rev/decision_trail/trail_reader_test.v5.json", "sha256": sha(b5), "why": "v5 with R2-50's correction named under the field that changed (W5-012 escalation; its still_open is unchanged since R2's read, adafa5f70d99), as the decision-index session found and the coordinator approved"}
nb = (json.dumps(d, ensure_ascii=False, indent=1) + "\n").encode(); out.write_bytes(nb); print("v6", sha(nb)[:12])
