"""corrections.v12: one sentence appended to still_open for 004, 162 and 171, whose points were sent on to the end review after their stories were written (RECORD-02, RECORD-01, RECORD-03), in the
practice of p0_scripts/trail/mk_sent_on.py; source Q. The sentences for 004 and 162 are the ones the orchestrating session approved (questions_for_orchestrator/Matt_2026-12-22T0203Z.md); 171 follows the same rule.
Refused unless each decision's Q fact names its item. usage: mk_corr_v12.py FACTS.json OUT.json (create-only)"""
import json, sys
F = {x["decision_id"][-3:]: x for x in json.load(open(sys.argv[1], encoding="utf-8"))}
S = {"004": ("RECORD-02", "After the last check, a record reader's point went to the end review: the record does not say that the readers' questions at 1:17 stand just before this passage."),
     "162": ("RECORD-01", "After the last check, a record reader's point went to the end review: the reasons say the same words stand at 24:42 and 25:13, but only their opening words are shared."),
     "171": ("RECORD-03", "After the last check, a record reader's later answer went to the end review: it still grades the reason thin, because the one ground the text gives for the break at 25:40/25:41 does not answer the objection on record.")}
C = []
for d, (item, s) in S.items():
    q = F[d]["facts"].get("Q") or {}; assert item in q.get("at", ""), (d, item, q.get("at"))
    C.append({"decision": d, "field": "still_open", "after_last": True, "new": s, "sources": ["Q"], "reason": "Script-written in the practice of p0_scripts/trail/mk_sent_on.py: %s was sent on to the end review only after the story was written." % item})
json.dump({"schema": "m8_story_corrections.v1", "why": "Points sent on to the end review after the record check (RECORD-01 to RECORD-03), named in the stories of their passages.", "corrections": C}, open(sys.argv[2], "x", encoding="utf-8", newline="\n"), indent=1, ensure_ascii=False); print("ok", len(C))
