# Matthew record check: lane K4 (execution matt_trailread_K4_a1#e1)

LANE-MODEL: claude-sonnet-5-5

Matthew was divided into 202 reading units. For every hard decision (190 of them) a record was kept: who argued what, what was decided and why, and a short
plain story of it for a reader who was not there. You check part of that record. You did not write the units, review them, rule on them or write the stories. The owner's
words for what is wanted: "make sure those reason are real and easy to find. not thin check the box answers". A person who trusts a false story is worse off than one with
no story, so look for what is wrong and say it plainly. Work to the highest standard you have.

## E-19: paths and folders

- Your OUT directory is `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\trailread_K4`. It already exists, and so does `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\trailread_K4\work\`. Write your deliverable to `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\trailread_K4\record_check_K4.json` and working files
  (your notes, your own small scripts) to `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\trailread_K4\work\`. Write nowhere else. Never run git, never write a receipt.
- Never run an existence check, a listing, a glob or a recursive search. Every path you need is written here; open each by that exact path.
- If your context is compacted, re-read this whole brief first, then your own files under OUT, and go on from the last saved decision.
- You may run `python -B C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Matt\p0_scripts\trail\rc_view.py` with any of its commands, and scripts of your own saved in `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\trailread_K4\work\`. Everything else is READ ONLY.
- Budget: about 450 tool calls. Save your deliverable after every five decisions, so a stop loses little.

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\trailread_K4

## Who is who in the records

RS is the first blind reader, a Sonnet model; RF is the second, a Fable model. Each read the whole book without sight of the other, divided it for itself first, and then
read the writer's units. The judge, a Fable model, ruled on the places where the two readers disagreed, after dividing the text for itself first. C1 to C6 are the confirm
readers, Sonnet models, who read the changed units after the fixes; `confirm` is their joined record. The writer is the Opus model that divided the book. ORCH is the session
that ran the work, also Opus: it applied the changes in the change list (`fixlist`, `fixlog`). The stories were written by Opus story writers from a file of facts that a
script drew from these records, and ORCH corrected some sentences by hand or by script; each entry's `story_by` says which. Lowell, the owner, decided the two closing
sentences at 13:53 and 19:1. What is sent on goes to a Fable review at the end of the whole campaign (`endreview`).

The blind readers read the units under older numbers, before some were joined or divided; `rc_view.py readers ID` gives those numbers and prints what was saved under them.
Some breaks had been shown to both blind readers before their own division, by our mistake; the entries of those passages say so in `shown_beforehand`. Check that sentence
too, but do not report the mistake itself again.

## What you check: 48 decisions, in this order

1. M8-Matt-158 (24:15-24:22)
2. M8-Matt-159 (24:23-24:28)
3. M8-Matt-160 (24:29-24:31)
4. M8-Matt-161 (24:32-24:35)
5. M8-Matt-162 (24:36-24:44)
6. M8-Matt-165 (25:1-25:13)
7. M8-Matt-167 (25:14-25:18)
8. M8-Matt-168 (25:19-25:23)
9. M8-Matt-169 (25:24-25:30)
10. M8-Matt-170 (25:31-25:33)
11. M8-Matt-171 (25:34-25:40)
12. M8-Matt-172 (25:41-25:46)
13. M8-Matt-173 (26:1-26:2)
14. M8-Matt-174 (26:3-26:5)
15. M8-Matt-175 (26:6-26:13)
16. M8-Matt-177 (26:17-26:19)
17. M8-Matt-178 (26:20-26:25)
18. M8-Matt-179 (26:26-26:29)
19. M8-Matt-180 (26:30-26:35)
20. M8-Matt-181 (26:36-26:41)
21. M8-Matt-182 (26:42-26:46)
22. M8-Matt-183 (26:47-26:50)
23. M8-Matt-184 (26:51-26:54)
24. M8-Matt-185 (26:55-26:56)
25. M8-Matt-186 (26:57-26:58)
26. M8-Matt-187 (26:59-26:66)
27. M8-Matt-188 (26:67-26:68)
28. M8-Matt-189 (26:69-26:75)
29. M8-Matt-190 (27:1-27:2)
30. M8-Matt-191 (27:3-27:10)
31. M8-Matt-192 (27:11-27:14)
32. M8-Matt-193 (27:15-27:20)
33. M8-Matt-194 (27:21-27:23)
34. M8-Matt-195 (27:24-27:26)
35. M8-Matt-196 (27:27-27:31)
36. M8-Matt-197 (27:32-27:37)
37. M8-Matt-198 (27:38-27:44)
38. M8-Matt-199 (27:45-27:50)
39. M8-Matt-200 (27:51-27:54)
40. M8-Matt-201 (27:55-27:56)
41. M8-Matt-202 (27:57-27:61)
42. M8-Matt-203 (27:62-27:66)
43. M8-Matt-204 (28:1-28:8)
44. M8-Matt-205 (28:9-28:10)
45. M8-Matt-206 (28:11-28:15)
46. M8-Matt-207 (28:16-28:20)
47. M8-Matt-032 (6:16-6:18) - sample unit, part A only
48. M8-Matt-164 (24:45-24:51) - sample unit, part A only

The last 2 are a tenth of the units that were not hard decisions, drawn by a fixed rule (`SP\Matt\decision_trail\readers\record_check_shares.v1.json`). They have no entry and no story: give them part A only.

For each decision, in this order, so that you form your own view before the story gives you one:

**A. Are the reasons real?**
1. `rc_view.py text ID`: read the verses in RP, the primary witness, and in SBLGNT and the WEB. What happens at each seam?
2. `rc_view.py reasons ID`: the unit's own reasons. Grade them against the text:
   - **real**: they could only be about this passage. They name the words or the event at the actual seam, name the rival boundary by verse, give the rival's
     best argument and say what defeats it. If the confidence is not high, they say what the doubt is.
   - **thin**: nothing false, but one of those is missing or the reason could be pasted onto another passage. "No shared word" alone is thin.
   - **false**: a statement the reason rests on is not true of the text.
   Copy the words at the seam that you judged by, exactly as they stand in the text, into `seam_words`.

**B. Is the entry true to the records?** (hard decisions only)
3. `rc_view.py readers ID`, `rc_view.py changes ID` and `rc_view.py endreview ID`: what each reader, the judge, the confirm readers and the change list say, and what was sent on.
4. `rc_view.py entry ID`: the filed entry. Is each position given as its owner gave it? Is anything that bears on the decision left out: an objection, a rival, a question
   sent on, a change? Is the ruling's reason a reason, and did the named people decide it? Is the escalation true?

**C. Is the story true to the records?** (hard decisions only)
5. `rc_view.py story ID`: each sentence with the files and places it rests on. Take it one statement at a time. Who said it, where, and did they say that? "Called it close"
   and "very close" are different words in the records: check which. Is the other side's case given at its real strength? Does it say what truly decided it?
   `still_open` should name everything the records leave open and nothing that is settled. A fault there is a story fault.
6. A story about where to divide the text should say what was at stake, who argued what, the other side's best case, what decided it and what is still open. A story about
   wording only should say what was wrong and that the boundary was kept. If something a later reader would need is missing, the verdict is `incomplete`.

**Absence needs a search.** When an entry or a story says or implies that only one reader said a thing, that nobody asked, that no question was sent on, or that there was
no objection, run `rc_view.py search` over all the records, on the verse in both its forms (as 13:17 and as 13.17) and on the words, before you accept it. Do the same before
you write such a claim yourself.

Do not ask for a change of taste in the writing. Do not pass a statement you think is wrong because it is small.

**D. Is a hard decision missing?** (once, after the last decision)
7. A decision is hard if its confidence is low or medium_low, if anyone objected to it (a reader's verdict asked for another boundary, or said a statement in it was wrong), if a reader disagreed (divided it differently in its own first division, or called the boundary very close), if its boundary moved, if a question about it was sent on to the end review, or if any change to it was asked for. Check all 202 units against that by a script of your own over RS, RF, `confirm`, `fixlist`, `fixlog` and `endreview` (their paths are in INPUTS; remember that the blind readers used the older numbers that `Matt_number_crosswalk.v2.json` maps), not by trusting the list above. `rc_view.py list` shows which units have an entry. A unit that meets the rule and has no entry goes into `decisions_missing`. A list of Greek words that two editions parse differently is not a question sent on.


If you find a statement in a unit itself that is false of the text, put it in `row_statements_false`. If the text itself shows a boundary to be wrong, and not only open to
another reading, put it in `boundary_wrong` with the verse that shows it. Neither is yours to settle: both go to the coordinating session first.

## INPUTS (verify each sha256 before use; a mismatch is a hard stop)

| input | sha256 |
|---|---|
| `SP\Matt\disputes.json` | `248812212c255cdb4a1b652b588007cff82c66b513fc48723157e5f34beb2641` |
| `SP\Matt\review\r1\rows_fixed.b5.jsonl` | `ad5ac99304d306a050412008f75fa8ddd3752cffff7989fc97478959a06761f8` |
| `SP\Matt\review\r1\reviewed_rows.jsonl` | `312a6d599ca4555ff491f4e19b506eb2030c3c3a47daf580374d71b996cc7862` |
| `SP\Matt\decision_trail\readers\RS\review_RS.json` | `95b578b130e2be7fb0e2731fa3030db41ee119a1f498e66d86ef5019d2f1fb43` |
| `SP\Matt\decision_trail\readers\RF\review_RF.json` | `59ed0bf421cef1fa81091b8488201347c5e2cdf114dc4aae26d68dfbb1cc7a1e` |
| `SP\Matt\review\r1\confirm\joined\confirm.json` | `541814543a9c649a6e729de59507773ff6a6df3190db95681112c8aaaa209bc8` |
| `SP\Matt\decision_trail\judge\RULING.json` | `d0dff845ea1a59cd0ea8ea859eb4b939fe17b73e8f8db196f6709366eadce4ff` |
| `SP\Matt\review\r1\FIX_LIST.b1-b5.json` | `49e2083d393bb05824ce1e97ca37f7e0fd3746b887008e807fd697c9bd4f9c9b` |
| `SP\Matt\review\r1\FIX_LOG.b1-b5.json` | `99d2a9bab6f7daae8a08cfd91284f5f521544d9e8fe837d6313114136c7f3b58` |
| `SP\Matt\fable_end_review\routed_items.v1.jsonl` | `e1b70adb961c96eb53db54f1f2e71a3fbe7d4761f3098d745b1c79add08a6dae` |
| `SP\Matt\fable_end_review\routed_items.addendum_1.jsonl` | `e5a22a682cfd7bf09d9e6aaeda7fb62c4a17ee5d65e2f57e802cd50d197092cd` |
| `SP\Matt\fable_end_review\routed_items.addendum_2.jsonl` | `9d84f77f06755a8df801f844359854e0163e7b003ff052226ad44cb2679902a3` |
| `SP\Matt\decision_trail\greek_disagreements.v1.json` | `f40054c6d02a8b2ff295a5126b6aee4f90cf4a12b7c89f635a9686a2ac374fb3` |
| `SP\Matt\decision_trail\Matt_number_crosswalk.v2.json` | `130d3062915e9b4f3b39678785a85a94f2db3d3dd8eab9d6a000d71419ba66eb` |
| `SP\Matt\book_strategy_Matt.md` | `bda261753bd490d85032cec99f92f971d37c88402b391421cd4f5a54cd521718` |
| `SP\Matt\Matt_rp.txt` | `50e87dd71b1e57f8e75d31f8371ef3f80abb5f06b8f6963627389da3aef058d5` |
| `SP\Matt\Matt_sbl.txt` | `b51e48969a81c1a56ffb3941f942077cae97a7df7b32dd5401782df4bdbea3ba` |
| `SP\Matt\Matt_web_clean.txt` | `0db80bcfa610432c6faa481e7a4d909b142597fb60ef10ce78bc7dc3d998059d` |
| `SP\Matt\p0_scripts\trail\rc_view.py` | `8698f1c6ea0d24ee1fd286f88272c5b268aee0f7730b7131112d7f1a5ed15b9f` |
| `SP\Matt\decision_trail\readers\record_check_shares.v1.json` | `fa73489774064acd7420b7725d7f3e58ef2fbb308aefd3c90aa2a1c72af9a4ed` |
| `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md` | `4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66` |

What each is for (all READ ONLY; run only the viewer):

- `SP\Matt\disputes.json`: the filed record you check.
- `SP\Matt\review\r1\rows_fixed.b5.jsonl`: the final units.
- `SP\Matt\review\r1\reviewed_rows.jsonl`: the units as the blind readers read them.
- `SP\Matt\decision_trail\readers\RS\review_RS.json`: RS.
- `SP\Matt\decision_trail\readers\RF\review_RF.json`: RF.
- `SP\Matt\review\r1\confirm\joined\confirm.json`: the confirm readers, joined.
- `SP\Matt\decision_trail\judge\RULING.json`: the judge.
- `SP\Matt\review\r1\FIX_LIST.b1-b5.json`: the change list.
- `SP\Matt\review\r1\FIX_LOG.b1-b5.json`: the fix log.
- `SP\Matt\fable_end_review\routed_items.v1.jsonl`: sent on to the end review.
- `SP\Matt\fable_end_review\routed_items.addendum_1.jsonl`: sent on, second list.
- `SP\Matt\fable_end_review\routed_items.addendum_2.jsonl`: sent on, third list.
- `SP\Matt\decision_trail\greek_disagreements.v1.json`: the words two editions parse differently.
- `SP\Matt\decision_trail\Matt_number_crosswalk.v2.json`: old numbers to final numbers.
- `SP\Matt\book_strategy_Matt.md`: the plan.
- `SP\Matt\Matt_rp.txt`: RP.
- `SP\Matt\Matt_sbl.txt`: SBLGNT.
- `SP\Matt\Matt_web_clean.txt`: the WEB.
- `SP\Matt\p0_scripts\trail\rc_view.py`: the viewer you run.
- `SP\Matt\decision_trail\readers\record_check_shares.v1.json`: the shares.
- `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md`: the continuation contract.

`SP\..\ERROR_PATTERN_LEDGER.v1.md`: READ lines 3412-3434 and 4872-4895 only, if you wish to verify the grant. Other sessions append to its end while you work, so it carries no digest here; those lines do not change.

## YOUR DELIVERABLE: `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\trailread_K4\record_check_K4.json`

```
{"lane": "K4", "book": "Matt", "reviewer_model": "claude-sonnet-5-5", "disputes_sha256": "<as verified>", "rows_sha256": "<as verified>",
 "decisions": [{"decision_id": "...", "seam_words": ["<exact words from RP, SBLGNT or the WEB>"], "grade": "real|thin|false", "grade_why": "<what makes it so, with the verse>",
    "entry": "true|false|incomplete", "entry_faults": [], "story": "true|false|incomplete", "story_faults": [], "statements_checked": 0, "note": "..."}],
 "words": [{"n": 1, "verse": "Matt.C.V", "word": "<RP word as printed>", "verdict": "true|false", "why": "<what shows it>"}],
 "decisions_missing": [{"decision_id": "...", "why": "<which part of the rule, and the record that shows it>"}],
 "front_faults": [],
 "row_statements_false": [{"decision_id": "...", "field": "...", "text": "<exact words>", "why": "...", "verse": "C:V"}],
 "boundary_wrong": [{"decision_id": "...", "verse": "C:V", "why": "..."}],
 "verdict": "pass|fail",
 "note": "<what you did not check, and anything a later reader should know>"}
```

- One object in `decisions` for each of the 48 decisions, in the order given. For the sample units, `entry` and `story` are `"none"`.
- A fault is `{"kind": "false|missing", "text": "<exact words of the entry or story; for missing, the sentence it belongs beside, or empty>", "record": "<RS|RF|judge|confirm|fixlist|fixlog|endreview|rows|text, and the place>", "why": "<what the record says>"}`.
- `statements_checked`: how many statements of the entry and story you checked against a record.
- `words` has the words of your share in the order printed (empty if your share has none). `decisions_missing` is empty unless your share has part D.
- `verdict` is `pass` only if no grade is false, every entry, story and word is true, and `decisions_missing`, `row_statements_false` and `boundary_wrong` are empty.
  Thin grades are reported and do not by themselves fail the check.

## YOUR FINAL MESSAGE

JSON only: `{"lane": "K4", "deliverable_sha256": "...", "verdict": "pass|fail", "grades": {"real": 0, "thin": 0, "false": 0}, "stories_false": ["..."], "stories_incomplete": ["..."],
"entries_false": ["..."], "entries_incomplete": ["..."], "words_false": ["..."], "decisions_missing": ["..."], "row_statements_false": ["..."], "boundary_wrong": ["..."], "not_checked": ["..."],
"e19_selfreport": "<say that you ran no listing and no glob>", "limit": "a summary of results, not independent proof"}`
