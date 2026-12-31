"""trail_reader_test.v5.json = v4 + the corrections made for R6b's story findings, named in changed_since_it_was_read the way the R1-R5
corrections are ({finding, of, id, field}); supersedes v4. usage: mk_v5.py SP V4_EXPECT12 OUT"""
import hashlib, json, sys
from pathlib import Path
SP, exp, out = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3]); sha = lambda b: hashlib.sha256(b).hexdigest()
p4 = SP / "Rev/decision_trail/trail_reader_test.v4.json"; b4 = p4.read_bytes(); assert sha(b4)[:12] == exp; d = json.loads(b4)
assert (json.dumps(d, ensure_ascii=False, indent=1) + "\n").encode() == b4
rb = json.load(open(SP / "Rev/decision_trail/readers/R6b/record_check_R6b.json", encoding="utf-8")); F = {f["id"]: f for f in rb["findings"]}
FIXED = ["R6b-01", "R6b-02", "R6b-04", "R6b-05", "R6b-09", "R6b-10", "R6b-11"]           # the seven story findings followed in disputes dd695dc769fc
have = {(c.get("finding"), c.get("id"), c.get("field")) for c in d["changed_since_it_was_read"]}
for k in FIXED:
    assert F[k]["where"] == "story", k; item = {"finding": k, "of": "Rev/disputes.json", "id": F[k]["decision_id"], "field": "story"}
    assert (k, item["id"], "story") not in have; d["changed_since_it_was_read"].append(item)
d["supersedes"] = {"path": "Rev/decision_trail/trail_reader_test.v4.json", "sha256": sha(b4), "why": "v4 with the corrections made for R6b's story findings named (R6b-01, -02, -04, -05, -09, -10, -11; disputes 16f706638352 -> dd695dc769fc, Rev/decision_trail/builders/r6b_fix_inputs.json)"}
nb = (json.dumps(d, ensure_ascii=False, indent=1) + "\n").encode(); out.write_bytes(nb); print("v5", sha(nb)[:12], "changed items", len(d["changed_since_it_was_read"]))
