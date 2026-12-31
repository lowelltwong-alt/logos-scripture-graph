# Matthew record check: lane K1 (execution matt_trailread_K1_a1#e1)

LANE-MODEL: claude-sonnet-5-5

Matthew was divided into 202 reading units. For every hard decision (190 of them) a record was kept: who argued what, what was decided and why, and a short
plain story of it for a reader who was not there. You check part of that record. You did not write the units, review them, rule on them or write the stories. The owner's
words for what is wanted: "make sure those reason are real and easy to find. not thin check the box answers". A person who trusts a false story is worse off than one with
no story, so look for what is wrong and say it plainly. Work to the highest standard you have.

## E-19: paths and folders

- Your OUT directory is `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\trailread_K1`. It already exists, and so does `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\trailread_K1\work\`. Write your deliverable to `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\trailread_K1\record_check_K1.json` and working files
  (your notes, your own small scripts) to `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\trailread_K1\work\`. Write nowhere else. Never run git, never write a receipt.
- Never run an existence check, a listing, a glob or a recursive search. Every path you need is written here; open each by that exact path.
- If your context is compacted, re-read this whole brief first, then your own files under OUT, and go on from the last saved decision.
- You may run `python -B C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Matt\p0_scripts\trail\rc_view.py` with any of its commands, and scripts of your own saved in `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\trailread_K1\work\`. Everything else is READ ONLY.
- Budget: about 450 tool calls. Save your deliverable after every five decisions, so a stop loses little.

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\trailread_K1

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

1. M8-Matt-001 (1:1-1:17)
2. M8-Matt-004 (1:18-1:25)
3. M8-Matt-005 (2:1-2:8)
4. M8-Matt-006 (2:9-2:12)
5. M8-Matt-007 (2:13-2:15)
6. M8-Matt-008 (2:16-2:18)
7. M8-Matt-009 (2:19-2:23)
8. M8-Matt-010 (3:1-3:6)
9. M8-Matt-011 (3:7-3:12)
10. M8-Matt-013 (4:1-4:4)
11. M8-Matt-014 (4:5-4:7)
12. M8-Matt-015 (4:8-4:11)
13. M8-Matt-016 (4:12-4:16)
14. M8-Matt-017 (4:17-4:22)
15. M8-Matt-018 (4:23-4:25)
16. M8-Matt-019 (5:1-5:2)
17. M8-Matt-020 (5:3-5:12)
18. M8-Matt-021 (5:13-5:16)
19. M8-Matt-022 (5:17-5:20)
20. M8-Matt-023 (5:21-5:26)
21. M8-Matt-024 (5:27-5:30)
22. M8-Matt-025 (5:31-5:32)
23. M8-Matt-026 (5:33-5:37)
24. M8-Matt-027 (5:38-5:42)
25. M8-Matt-028 (5:43-5:48)
26. M8-Matt-029 (6:1-6:4)
27. M8-Matt-030 (6:5-6:6)
28. M8-Matt-031 (6:7-6:15)
29. M8-Matt-033 (6:19-6:24)
30. M8-Matt-035 (7:1-7:6)
31. M8-Matt-036 (7:7-7:12)
32. M8-Matt-037 (7:13-7:14)
33. M8-Matt-038 (7:15-7:20)
34. M8-Matt-039 (7:21-7:23)
35. M8-Matt-040 (7:24-7:27)
36. M8-Matt-208 (7:28-7:29)
37. M8-Matt-041 (8:1-8:4)
38. M8-Matt-043 (8:14-8:15)
39. M8-Matt-044 (8:16-8:17)
40. M8-Matt-045 (8:18-8:22)
41. M8-Matt-046 (8:23-8:27)
42. M8-Matt-047 (8:28-8:34)
43. M8-Matt-048 (9:1-9:8)
44. M8-Matt-049 (9:9-9:13)
45. M8-Matt-050 (9:14-9:17)
46. M8-Matt-051 (9:18-9:26)
47. M8-Matt-052 (9:27-9:31)
48. M8-Matt-053 (9:32-9:34)

All of them are hard decisions.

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


**E. The words the two editions read differently** (once)
8. `rc_view.py words` prints 44 words. Yours are numbers 1 to 22. Each has an answer on whether the boundary rests on it (YES or NO), the reason, and who said so. For each, look at the verses and at the unit's reasons and its rival. Is YES or NO right? Is the reason true of this passage? Is what it says the readers said true to RS and RF? The verdict is `true` only if all of that holds.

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

## YOUR DELIVERABLE: `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\trailread_K1\record_check_K1.json`

```
{"lane": "K1", "book": "Matt", "reviewer_model": "claude-sonnet-5-5", "disputes_sha256": "<as verified>", "rows_sha256": "<as verified>",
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

JSON only: `{"lane": "K1", "deliverable_sha256": "...", "verdict": "pass|fail", "grades": {"real": 0, "thin": 0, "false": 0}, "stories_false": ["..."], "stories_incomplete": ["..."],
"entries_false": ["..."], "entries_incomplete": ["..."], "words_false": ["..."], "decisions_missing": ["..."], "row_statements_false": ["..."], "boundary_wrong": ["..."], "not_checked": ["..."],
"e19_selfreport": "<say that you ran no listing and no glob>", "limit": "a summary of results, not independent proof"}`
