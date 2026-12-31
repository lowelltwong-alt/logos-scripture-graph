"""trail_reader_test.v7.json: v6 with R6b moved to earlier_readers (its corrections stay on file in builders/r6b_fix_inputs.json) and R6c, the
fresh confirm read of the corrected stories, in force for W1-006, W4-005 and W6-007. R6c's grades and marks are copied exactly.
usage: mk_trail_reader_test_v7.py SP V6_EXPECT12 OUT [FOLLOW_JSON]   FOLLOW_JSON = {"changed": [[finding, field]...], "not_followed": [[finding, why]...]}"""
import hashlib, json, sys
from pathlib import Path
SP, exp, out = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3]); fol = json.load(open(sys.argv[4], encoding="utf-8")) if len(sys.argv) > 4 else {}
sha = lambda b: hashlib.sha256(b).hexdigest(); ser = lambda d: (json.dumps(d, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
T = SP / "Rev/decision_trail"; b6 = (T / "trail_reader_test.v6.json").read_bytes(); assert sha(b6)[:12] == exp; d = json.loads(b6); assert ser(d) == b6
bc = (T / "readers/R6c/record_check_R6c.json").read_bytes(); assert b"\r" not in bc; rc = json.loads(bc); hc = sha(bc)
READ = "dd695dc769fc"; kept = T / ("versions/disputes.%s.json" % READ)
assert rc["reader"] == "R6c" and rc["disputes_sha256"][:12] == READ and sha(kept.read_bytes()) == rc["disputes_sha256"]
IDS = ("W1-006", "W4-005", "W6-007"); B, C = "rev_record_check_r6b_a1#e1", "rev_record_check_r6c_a1#e1"
G = {g["decision_id"]: g for g in rc["grades"]}; M = {r["decision_id"]: r for r in rc["records"]}; F = {f["id"]: f for f in rc["findings"]}
assert set(G) == set(IDS) and set(IDS) <= set(M)
old = [r for r in d["readers"] if r["run"] == B]; assert len(old) == 1; d["readers"] = [r for r in d["readers"] if r["run"] != B]
d["earlier_readers"].append(dict(old[0], note="R6b read the record kept at Rev/decision_trail/versions/disputes.16f706638352.json. Its findings corrected the stories of W1-006, W4-005 and W6-007 (Rev/decision_trail/builders/r6b_fix_inputs.json); R6c then read the three entries in their current form (versions/disputes.%s.json) and its grades stand for the three." % READ))
n0 = len(d["changed_since_it_was_read"]); d["changed_since_it_was_read"] = [c for c in d["changed_since_it_was_read"] if not str(c.get("finding")).startswith("R6b-")]
assert n0 - len(d["changed_since_it_was_read"]) == 7
d["readers"].append({"run": C, "model_ordered": "claude-fable-5-2", "record": "decision_trail/readers/R6c/record_check_R6c.json", "record_sha256": hc, "own_verdict": rc["verdict"], "read_disputes_sha256": rc["disputes_sha256"]})
k = 0
for i, g in enumerate(d["grades"]):
    if g["reader"] == B:
        n = G[g["decision_id"]]; m = M[g["decision_id"]]; k += 1
        d["grades"][i] = {"decision_id": g["decision_id"], "span": g["span"], "grade": n["grade"], "why": n["why"], "reader": C, "entry": m["entry"], "story": m["story"]}
assert k == 3
for fid, field in fol.get("changed", []): d["changed_since_it_was_read"].append({"finding": fid, "of": "Rev/disputes.json", "id": F[fid]["decision_id"], "field": field})
# The credits corrected after the readers read (R6c-03, R6c-04 and their siblings): each changed field with its cause, the end-review item that names it.
if fol.get("record_changes"):
    s = d["since_read_rows"]; item = fol["record_changes"]["item"]; new = (SP / "Rev/disputes.json").read_bytes(); rd = (SP / "Rev/disputes.json.pre_c4c175dfbf55").read_bytes()
    assert sha(rd) == d["disputes_sha256"] == s["record_read"]["sha256"]
    ent = lambda b: {e["decision_id"]: e for e in json.loads(b)["entries"]}; E0, E1, EK = ent(rd), ent(new), ent(kept.read_bytes())
    dig = lambda v: sha((v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)).encode("utf-8")); by = {c["where"]: c for c in s["record_changes"]}
    moved = sorted((u, f) for u in E1 for f in E1[u] if E1[u][f] != EK[u].get(f)); assert set(E1) == set(EK)
    assert moved == sorted(map(tuple, fol["record_changes"]["fields"])), moved
    for u, f in moved:
        if u in IDS: continue                      # the changed fields of an entry R6c read stand under changed_since_it_was_read, by finding
        w = u + "/" + f; why = "the routed item %s (the script's correction of who made each correction, found by R6c in W4-005) after the read" % item
        if w in by: by[w]["after_sha256"] = dig(E1[u][f]); by[w]["cause"]["routed_item"] = item; by[w]["why"] += "; then " + why
        else: s["record_changes"].append({"where": w, "before_sha256": dig(E0[u][f]), "after_sha256": dig(E1[u][f]), "cause": {"routed_item": item}, "why": why})
    s["record_in_force"]["sha256"] = sha(new)
    s["statement"] += (" Later, a script corrected who made each correction in six entries (%s): R6c found the fault in 6:9-6:11 and the same phrase stood in the others; %s asks the end review to read the corrected words." % (", ".join(sorted({u for u, _ in moved})), item))
    s["record_changes_note"] += " W9-008/still_open changed once more for %s; its routed_item names the later item, and its why names both." % item
if fol.get("not_followed"): d["not_followed"] = d.get("not_followed", []) + [{"decision_id": F[a]["decision_id"], "finding": a, "why_not": w} for a, w in fol["not_followed"]]
d["supersedes"] = {"path": "Rev/decision_trail/trail_reader_test.v6.json", "sha256": sha(b6), "why": "v6 with R6c, one fresh confirm read of the corrected stories (approved by Lowell 2026-12-22T16:53:14Z), in force for W1-006, W4-005 and W6-007 in R6b's place; R6b stands under earlier_readers and its seven corrections are no longer listed, as R6's were not"}
nb = ser(d); out.write_bytes(nb)
print("v7", sha(nb)[:12], "readers", len(d["readers"]), "earlier", len(d["earlier_readers"]), "grades", len(d["grades"]), [(g["decision_id"], g["grade"], g["entry"], g["story"]) for g in d["grades"] if g["reader"] == C])
