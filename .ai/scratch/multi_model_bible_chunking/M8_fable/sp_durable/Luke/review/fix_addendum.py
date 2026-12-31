"""Five small edits the fix lane flagged and no item named, added to the same fix pass by the orchestrator before the confirm reader. Exact sentence swaps, each found once; list and log are extended, so the confirm
reader sees them as items. Create-only. usage: fix_addendum.py FIXDIR LIST OUT_LIST"""
import hashlib, json, sys
from pathlib import Path
D, lst, outl = map(Path, sys.argv[1:4]); raw = (D / "rows_fixed.jsonl").read_text(encoding="utf-8"); L = json.loads(lst.read_text(encoding="utf-8")); G = json.loads((D / "FIX_LOG.json").read_text(encoding="utf-8")); rows = [json.loads(x) for x in raw.split("\n") if x]; R = {r["decision_id"][-3:]: r for r in rows}
A = "\"Aside\" and \"apart\" are not in the Greek. RP and SBLGNT have Παραλαβὼν δὲ τοὺς δώδεκα at 18:31. The row after this one was corrected in the same way."
E = [("105", "boundary_rationale", "At 18:31 he takes a smaller company apart, ", "At 18:31 he takes the Twelve to himself, ", A, "Say that he takes the Twelve to himself.", "fact"),
     ("105", "boundary_evidence_refs", "rp:Luke.18.31 (the Twelve taken aside) (EXTRACTED)", "rp:Luke.18.31 (he takes the Twelve to himself) (EXTRACTED)", A, "The same.", "form"),
     ("116", "device_notes", "Readings of 20:34-20:36 on marriage and the life to come are left to their traditions (INFERRED).", "What 20:34-20:36 says of marriage and the life to come is read in more than one way, and none of the readings is weighed here (ASSUMED).", "The sentence leaves the question to unnamed traditions.", "Say that the passage is read in more than one way and that no reading is weighed. Name no church, teacher, tradition or group.", "form"),
     ("117", "device_notes", "What the psalm implies about the Christ is a matter for the reader's tradition and is not weighed here (INFERRED).", "What the psalm implies about the Christ is disputed and is not weighed here (ASSUMED).", "The sentence leaves the question to the reader's tradition.", "Say that it is disputed and not weighed. Name no church, teacher, tradition or group.", "form"),
     ("120", "observed_substrate_signals", "verb of necessity, G1163, at 21:9: wars must come before the end (REPORTED)", "verb of necessity, G1163 in the parsed text, at 21:9: wars must come before the end (REPORTED)", "The tier word REPORTED stands alone. The statement comes from the project's parsed text.", "Name that source beside the tier word.", "form")]
n = len(L["items"])
for d, f, a, b, ev, sh, kind in E:
    r = R[d]; v = r[f]; s = v if isinstance(v, str) else "\n".join(v)
    if s.count(a) != 1: sys.exit("REFUSED: %s %s: %d" % (d, f, s.count(a)))
    r[f] = v.replace(a, b) if isinstance(v, str) else [x.replace(a, b) for x in v]; n += 1
    L["items"].append({"n": n, "rows": [r["decision_id"]], "kind": kind, "finding": "flagged by the fix lane", "fields": [f], "wrong": '%s: "%s"' % (f, a.strip()), "evidence": ev, "should_stand": sh, "source": "orchestrator"}); G["items"].append({"n": n, "status": "done", "rows": {r["decision_id"]: [f]}, "note": "edited by the orchestrator, by script"})
old = [x for x in raw.split("\n") if x]; new = [json.dumps(r, ensure_ascii=False) for r in rows]; same = sum(x == y for x, y in zip(old, new)); L["extends"] = {"file": lst.name, "sha256": hashlib.sha256(lst.read_bytes()).hexdigest()}
if same != len(old) - 4: sys.exit("REFUSED: %d lines unchanged of %d; 4 rows were to change" % (same, len(old)))
for p, b in ((D / "rows_fixed.v2.jsonl", "\n".join(new) + "\n"), (D / "FIX_LOG.v2.json", json.dumps(G, ensure_ascii=False, indent=1) + "\n"), (outl, json.dumps(L, ensure_ascii=False, indent=1) + "\n")):
    with open(p, "xb") as fh: fh.write(b.encode("utf-8"))
    print(p.name, hashlib.sha256(p.read_bytes()).hexdigest())
