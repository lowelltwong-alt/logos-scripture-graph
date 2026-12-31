"""Makes the notes template v2 from v1: the findings of NOTES_N1 (attempt acts_notes_N1_a1) put in place, each old text standing once. usage: mk_template_v2.py V1 ANSWER.json OUT_TEMPLATE OUT_FINDINGS.json"""
import hashlib, json, sys
from pathlib import Path
v1, ans, out, fo = map(Path, sys.argv[1:5]); t = v1.read_text(encoding="utf-8"); a = json.loads(ans.read_text(encoding="utf-8")); h = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
E = [
 (1, "Three had lost or doubled words by a fault of a script; they were set right and confirmed in the second sittings. Two are questions of wording and went to the end review",
     "Four came from a fault of a script: three were set right and confirmed in the second sittings, and one (13:20) went to the end review. The fifth, a question of wording, also went to the end review", "followed in its own words"),
 (2, "How close each reader called our boundaries, Sonnet first:", "How close each reader called the boundaries of each of the 154 passages, Sonnet first:", "followed in its own words"),
 (3, "so this shows no strong effect. No reader", "so this shows no strong effect. Because a reader could have guessed them from the pattern, the record does not count these 23 as independent agreement, though the table above includes them. No reader", "followed in its own words"),
 (4, "**7:1 was not shown to them.**", "**Nothing pointed them to a break at 7:1.**", "followed in its own words"),
 (5, "where Acts opens a speech in the same way, beside 21:40, and ruled that the break stays, at medium_low.",
     "where Acts opens a speech in a like form (though with no request before it, as 21:39 has), beside 21:40, and ruled that the break stays, at medium_low. It also leaned on a like repeated word across 22:5/22:6, a break it called undisputed, though neither reader had drawn it on their own.", "followed in its own words, together with finding 6"),
 (7, "- An outside check of the new wording called", "- A separate wording check by another Claude reader (claude-sonnet-5-6), which grades nothing, called", "followed in its own words"),
 (8, "One outside check read them and found no fault.", "One separate check by another Claude reader (claude-sonnet-5-6), which grades nothing, found no fault.", "followed in its own words"),
]
for n, old, new, how in E:
    assert t.count(old) == 1, (n, t.count(old)); t = t.replace(old, new)
done = {n: how for n, _, _, how in E}; done[6] = "followed in its own words, together with finding 5"
assert sorted(done) == [x["n"] for x in a["faults"]]
CD = ("- Before the graders, six runs of claude-sonnet-5-5 (CD1 to CD6) compared the write-up with its sources (`decision_trail/confirm/`). They asked whether the record bears each statement out, not whether the reason is good. The first four read 514 written fields and flagged 81. "
      "Most of those flags came from a mistake of ours: the first papers left out the two readers' own evidence. We checked every flag and corrected the real mistakes. The fifth run then read 103 flagged or listed fields again and flagged 4; two of these were real mistakes (8:1-3 and 14:19-20) and were corrected. The sixth read the last 4 changed fields and flagged 1 (10:9-16), which is on the end-review list.")
own = [("24:7: RP has it only in a separate file,", "24:7: RP has it only in a separate file (our working copy of RP adds it),", "the reader could not tell this from its records (its unresolved_uncertainty, line 63); our working text Acts_rp.txt prints 24:7, filled from RP's own file ACT24.csv"),
 ("- 25 readers graded the reasons of", CD + "\n- 25 readers graded the reasons of", "the reader said the notes do not describe the runs CD1 to CD6 (its unresolved_uncertainty); figures counted from decision_trail/confirm/**/verdicts_CD*.jsonl and the landing rows of the review receipts")]
for old, new, why in own:
    assert t.count(old) == 1, old; t = t.replace(old, new)
out.write_bytes(t.encode("utf-8"))
fo.write_bytes((json.dumps({"schema": "m8_acts_notes_findings.v1", "attempt_id": a["attempt_id"], "reader_model_measured": "claude-sonnet-5-6", "answer_file_lf_sha256": h(ans.read_bytes().replace(b"\r\n", b"\n")),
  "template_v1_sha256": h(v1.read_bytes()), "template_v2_sha256": h(t.encode("utf-8")), "faults_followed": len(done), "faults_not_followed": 0,
  "faults": [{**x, "what_was_done": done[x["n"]]} for x in a["faults"]],
  "note_on_lines": "Finding 1 names line 19, which is the line of the packet file; its words stand in line 17 of the notes. The other seven name the line of the notes.",
  "our_own_change": [{"old": o, "new": n, "why": w} for o, n, w in own],
  "checked_after_the_reader_was_unsure": ["The later answers were counted from readers/K*/later_answer_K*.json: 15 readers, 19 passages, 18 now real, 24:10-21 still thin. With 2:42-47 the first grades are 9 thin and 11 false, as the notes say; 1:1-5 and 1:23-26 are among the 9.",
    "The six confirm runs CD1 to CD6 that the reader missed are now described in the section on the write-up; see decision_trail/worker_runs.v3.jsonl."],
  "read_by_no_reader_since": "The changed places of v2 have been read by no reader since. The changes for the eight findings carry the reader's own words; the two listed under our_own_change are ours."}, indent=1, ensure_ascii=False) + "\n").encode("utf-8"))
print(h(t.encode())[:12])
