#!/usr/bin/env python3
"""Lane views of Revelation's dry report for the a4 pair, as the Fable boss ruling rev_merged_close_boss_mb2_a1 orders (a4.pins_the_new_briefs_must_add):
- gates view: leaves out every gate whose name begins 'lane ' and the gates 'two distinct blind lanes, both landed and both read' and
  'both lanes answered the same named questions', and states their count;
- preview view: leaves out campaign_close_gate_evidence.item10_ow6_final_check_merged.lanes and fable_end_review.deferred_assessment_entries;
- dry-report view: keeps only keys that carry no lane's files or verdicts and lists the keys left out.
Each view names the digest of the full file it was cut from. usage: cut_lane_views.py DRY_DIR OUT_DIR"""
import hashlib, json, sys
from pathlib import Path
D, O = Path(sys.argv[1]), Path(sys.argv[2])
NAMED = ("two distinct blind lanes, both landed and both read", "both lanes answered the same named questions")
# dry-report keys left out: unmet and gates name lane gates; gates_unmet counts them (the view's own unmet count beside it would give the lane gates' count away)
DROP_DRY = {"unmet": "lists unmet gates, among them gates about this pair's own files", "gates": "every gate with its detail, among them gates about this pair's own files",
            "gates_unmet": "a count that includes gates about this pair's own files"}
def src(name):
    b = (D / name).read_bytes(); return json.loads(b.decode("utf-8")), {"cut_from": "sp_durable/Rev/close/%s/%s" % (D.name, name), "cut_from_sha256": hashlib.sha256(b).hexdigest()}
def lane_gate(g): return g["gate"].startswith("lane ") or any(g["gate"].startswith(n) for n in NAMED)
g, gm = src("gates.json")
kept = [x for x in g if not lane_gate(x)]
gv = dict(gm, view="lane view of gates.json (boss ruling rev_merged_close_boss_mb2_a1)", gates_left_out=len(g) - len(kept),
          gates_left_out_rule="every gate whose name begins 'lane ', and the gates '%s' and '%s'" % NAMED, gates_kept=len(kept), gates=kept)
p, pm = src("Rev_completion.preview.json")
p["campaign_close_gate_evidence"]["item10_ow6_final_check_merged"].pop("lanes"); p["fable_end_review"].pop("deferred_assessment_entries")
pv = dict(pm, view="lane view of Rev_completion.preview.json (boss ruling rev_merged_close_boss_mb2_a1)",
          left_out=["campaign_close_gate_evidence.item10_ow6_final_check_merged.lanes", "fable_end_review.deferred_assessment_entries"], preview=p)
d, dm = src("dry_report.json")
assert set(DROP_DRY) <= set(d)
dv = dict(dm, view="lane view of dry_report.json (boss ruling rev_merged_close_boss_mb2_a1)", keys_left_out=DROP_DRY,
          dry_report={k: v for k, v in d.items() if k not in DROP_DRY})
for name, doc in (("gates.lane_view.json", gv), ("Rev_completion.preview.lane_view.json", pv), ("dry_report.lane_view.json", dv)):
    b = (json.dumps(doc, ensure_ascii=False, indent=1) + "\n").encode("utf-8"); (O / name).write_bytes(b)
    print(name, hashlib.sha256(b).hexdigest()[:12])
print("gates kept", len(kept), "left out", len(g) - len(kept))
