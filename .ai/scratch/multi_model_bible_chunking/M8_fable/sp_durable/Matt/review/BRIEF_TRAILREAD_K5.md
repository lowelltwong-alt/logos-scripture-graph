# Matthew record check: lane K5 (execution matt_trailread_K5_a1#e1)

LANE-MODEL: claude-sonnet-5-5

Matthew was divided into 202 reading units. For every hard decision (190 of them) a record was kept: who argued what, what was decided and why, and a short
plain story of it for a reader who was not there. You check part of that record. You did not write the units, review them, rule on them or write the stories. The owner's
words for what is wanted: "make sure those reason are real and easy to find. not thin check the box answers". A person who trusts a false story is worse off than one with
no story, so look for what is wrong and say it plainly. Work to the highest standard you have.

## E-19: paths and folders

- Your OUT directory is `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\trailread_K5`. It already exists, and so does `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\trailread_K5\work\`. Write your deliverable to `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\trailread_K5\record_check_K5.json` and working files
  (your notes, your own small scripts) to `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\trailread_K5\work\`. Write nowhere else. Never run git, never write a receipt.
- Never run an existence check, a listing, a glob or a recursive search. Every path you need is written here; open each by that exact path.
- If your context is compacted, re-read this whole brief first, then your own files under OUT, and go on from the last saved decision.
- You may run `python -B C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Matt\p0_scripts\trail\rc_view.v2.py` with any of its commands, and scripts of your own saved in `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\trailread_K5\work\`. Everything else is READ ONLY.
- Budget: about 520 tool calls. Save your deliverable after every five decisions, so a stop loses little.

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\trailread_K5

## Who is who in the records

RS is the first blind reader, a Sonnet model; RF is the second, a Fable model. Each read the whole book without sight of the other, divided it for itself first, and then
read the writer's units. The judge, a Fable model, ruled on the places where the two readers disagreed, after dividing the text for itself first. C1 to C6 are the confirm
readers, Sonnet models, who read the changed units after the fixes; `confirm` is their joined record. The writer is the Opus model that divided the book. ORCH is the session
that ran the work, also Opus: it applied the changes in the change list (`fixlist`, `fixlog`). The stories were written by Opus story writers from a file of facts that a
script drew from these records, and ORCH corrected some sentences by hand or by script; each entry's `story_by` says which. Lowell, the owner, decided the two closing
sentences at 13:53 and 19:1. What is sent on goes to a Fable review at the end of the whole campaign (`endreview`).

The blind readers read the units under older numbers, before some were joined or divided; `rc_view.v2.py readers ID` gives those numbers and prints what was saved under them.
Some breaks had been shown to both blind readers before their own division, by our mistake; the entries of those passages say so in `shown_beforehand`. Check that sentence
too, but do not report the mistake itself again.

## Part 1: 3 units against both Greek texts (do this first)

1. M8-Matt-125 (19:16-19:22)
2. M8-Matt-126 (19:23-19:26)
3. M8-Matt-127 (19:27-19:30)

For each of these units run `rc_view.v2.py text ID` and `rc_view.v2.py reasons ID`. Check every statement the unit makes about the text, in every field (its reasons, its evidence,
its rival, its notes on devices and on language), against RP, SBLGNT and the WEB: who speaks, to whom, which words stand where, what each edition prints. Report each unit in
`units_checked`, and every statement the texts do not bear in `row_statements_false`, with the words of the text that show it. Part 1 does not grade the unit and does not read
its entry or story; part 2 does that where the unit is listed there.

## Part 2: 72 decisions, in this order

1. M8-Matt-004 (1:18-1:25)
2. M8-Matt-008 (2:16-2:18)
3. M8-Matt-014 (4:5-4:7)
4. M8-Matt-016 (4:12-4:16)
5. M8-Matt-017 (4:17-4:22)
6. M8-Matt-020 (5:3-5:12)
7. M8-Matt-021 (5:13-5:16)
8. M8-Matt-022 (5:17-5:20)
9. M8-Matt-024 (5:27-5:30)
10. M8-Matt-025 (5:31-5:32)
11. M8-Matt-027 (5:38-5:42)
12. M8-Matt-029 (6:1-6:4)
13. M8-Matt-031 (6:7-6:15)
14. M8-Matt-033 (6:19-6:24)
15. M8-Matt-036 (7:7-7:12)
16. M8-Matt-038 (7:15-7:20)
17. M8-Matt-043 (8:14-8:15)
18. M8-Matt-047 (8:28-8:34)
19. M8-Matt-049 (9:9-9:13)
20. M8-Matt-053 (9:32-9:34)
21. M8-Matt-060 (10:24-10:31)
22. M8-Matt-061 (10:32-10:33)
23. M8-Matt-066 (11:16-11:19)
24. M8-Matt-069 (11:28-11:30)
25. M8-Matt-076 (12:33-12:37)
26. M8-Matt-078 (12:46-12:50)
27. M8-Matt-083 (13:31-13:33)
28. M8-Matt-088 (13:51-13:52)
29. M8-Matt-089 (13:53-13:58)
30. M8-Matt-090 (14:1-14:2)
31. M8-Matt-092 (14:6-14:12)
32. M8-Matt-093 (14:13-14:21)
33. M8-Matt-099 (15:12-15:14)
34. M8-Matt-104 (16:1-16:4)
35. M8-Matt-106 (16:13-16:20)
36. M8-Matt-110 (17:1-17:8)
37. M8-Matt-113 (17:19-17:21)
38. M8-Matt-116 (18:1-18:4)
39. M8-Matt-119 (18:15-18:20)
40. M8-Matt-120 (18:21-18:22)
41. M8-Matt-121 (18:23-18:35)
42. M8-Matt-210 (19:1-19:2)
43. M8-Matt-122 (19:3-19:9)
44. M8-Matt-123 (19:10-19:12)
45. M8-Matt-124 (19:13-19:15)
46. M8-Matt-126 (19:23-19:26)
47. M8-Matt-127 (19:27-19:30)
48. M8-Matt-128 (20:1-20:16)
49. M8-Matt-132 (20:24-20:28)
50. M8-Matt-134 (21:1-21:7)
51. M8-Matt-149 (23:8-23:12)
52. M8-Matt-155 (24:1-24:2)
53. M8-Matt-156 (24:3-24:8)
54. M8-Matt-157 (24:9-24:14)
55. M8-Matt-158 (24:15-24:22)
56. M8-Matt-159 (24:23-24:28)
57. M8-Matt-162 (24:36-24:44)
58. M8-Matt-167 (25:14-25:18)
59. M8-Matt-171 (25:34-25:40)
60. M8-Matt-177 (26:17-26:19)
61. M8-Matt-182 (26:42-26:46)
62. M8-Matt-185 (26:55-26:56)
63. M8-Matt-186 (26:57-26:58)
64. M8-Matt-187 (26:59-26:66)
65. M8-Matt-188 (26:67-26:68)
66. M8-Matt-193 (27:15-27:20)
67. M8-Matt-195 (27:24-27:26)
68. M8-Matt-197 (27:32-27:37)
69. M8-Matt-199 (27:45-27:50)
70. M8-Matt-200 (27:51-27:54)
71. M8-Matt-202 (27:57-27:61)
72. M8-Matt-204 (28:1-28:8)

All of them are hard decisions.

For each decision, in this order, so that you form your own view before the story gives you one:

**A. Are the reasons real?**
1. `rc_view.v2.py text ID`: read the verses in RP, the primary witness, and in SBLGNT and the WEB. What happens at each seam?
2. `rc_view.v2.py reasons ID`: the unit's own reasons. Grade them against the text:
   - **real**: they could only be about this passage. They name the words or the event at the actual seam, name the rival boundary by verse, give the rival's
     best argument and say what defeats it. If the confidence is not high, they say what the doubt is.
   - **thin**: nothing false, but one of those is missing or the reason could be pasted onto another passage. "No shared word" alone is thin.
   - **false**: a statement the reason rests on is not true of the text.
   Copy the words at the seam that you judged by, exactly as they stand in the text, into `seam_words`.

**B. Is the entry true to the records?** (hard decisions only)
3. `rc_view.v2.py readers ID`, `rc_view.v2.py changes ID` and `rc_view.v2.py endreview ID`: what each reader, the judge, the confirm readers and the change list say, and what was sent on.
4. `rc_view.v2.py entry ID`: the filed entry. Is each position given as its owner gave it? Is anything that bears on the decision left out: an objection, a rival, a question
   sent on, a change? Is the ruling's reason a reason, and did the named people decide it? Is the escalation true?

**C. Is the story true to the records?** (hard decisions only)
5. `rc_view.v2.py story ID`: each sentence with the files and places it rests on. Take it one statement at a time. Who said it, where, and did they say that? "Called it close"
   and "very close" are different words in the records: check which. Is the other side's case given at its real strength? Does it say what truly decided it?
   `still_open` should name everything the records leave open and nothing that is settled. A fault there is a story fault.
6. A story about where to divide the text should say what was at stake, who argued what, the other side's best case, what decided it and what is still open. A story about
   wording only should say what was wrong and that the boundary was kept. If something a later reader would need is missing, the verdict is `incomplete`.

**Absence needs a search.** When an entry or a story says or implies that only one reader said a thing, that nobody asked, that no question was sent on, or that there was
no objection, run `rc_view.v2.py search` over all the records, on the verse in both its forms (as 13:17 and as 13.17) and on the words, before you accept it. Do the same before
you write such a claim yourself.

Do not ask for a change of taste in the writing. Do not pass a statement you think is wrong because it is small.



If you find a statement in a unit itself that is false of the text, put it in `row_statements_false`. If the text itself shows a boundary to be wrong, and not only open to
another reading, put it in `boundary_wrong` with the verse that shows it. Neither is yours to settle: both go to the coordinating session first.

## INPUTS (verify each sha256 before use; a mismatch is a hard stop)

| input | sha256 |
|---|---|
| `SP\Matt\disputes.json` | `b946a0861e5576f181efc770024c1e4ec0ef24c23d71c8dea54ae328d3174dde` |
| `SP\Matt\review\r1\rows_fixed.b6.jsonl` | `3789db9055e10a435fd548b461aae2e9580b2c66b461abf67aea6594a794dcaa` |
| `SP\Matt\review\r1\reviewed_rows.jsonl` | `312a6d599ca4555ff491f4e19b506eb2030c3c3a47daf580374d71b996cc7862` |
| `SP\Matt\decision_trail\readers\RS\review_RS.json` | `95b578b130e2be7fb0e2731fa3030db41ee119a1f498e66d86ef5019d2f1fb43` |
| `SP\Matt\decision_trail\readers\RF\review_RF.json` | `59ed0bf421cef1fa81091b8488201347c5e2cdf114dc4aae26d68dfbb1cc7a1e` |
| `SP\Matt\review\r1\confirm\joined\confirm.json` | `541814543a9c649a6e729de59507773ff6a6df3190db95681112c8aaaa209bc8` |
| `SP\Matt\decision_trail\judge\RULING.json` | `d0dff845ea1a59cd0ea8ea859eb4b939fe17b73e8f8db196f6709366eadce4ff` |
| `SP\Matt\review\r1\FIX_LIST.b1-b6.json` | `675ab970ac216b5b8368143c80636994317b4cff2160c2715d47cef3384aaa10` |
| `SP\Matt\review\r1\FIX_LOG.b1-b6.json` | `857f9cce5a05d52bc43bc179a5338b96f5a21c9629c9fa566b266be89434cb06` |
| `SP\Matt\fable_end_review\routed_items.v1.jsonl` | `e1b70adb961c96eb53db54f1f2e71a3fbe7d4761f3098d745b1c79add08a6dae` |
| `SP\Matt\fable_end_review\routed_items.addendum_1.jsonl` | `e5a22a682cfd7bf09d9e6aaeda7fb62c4a17ee5d65e2f57e802cd50d197092cd` |
| `SP\Matt\fable_end_review\routed_items.addendum_2.jsonl` | `9d84f77f06755a8df801f844359854e0163e7b003ff052226ad44cb2679902a3` |
| `SP\Matt\decision_trail\greek_disagreements.v2.json` | `d73f79268fdde5dddb9511e77c83302340f04f2682c1289df68ff29320e219db` |
| `SP\Matt\decision_trail\Matt_number_crosswalk.v2.json` | `130d3062915e9b4f3b39678785a85a94f2db3d3dd8eab9d6a000d71419ba66eb` |
| `SP\Matt\book_strategy_Matt.md` | `bda261753bd490d85032cec99f92f971d37c88402b391421cd4f5a54cd521718` |
| `SP\Matt\Matt_rp.txt` | `50e87dd71b1e57f8e75d31f8371ef3f80abb5f06b8f6963627389da3aef058d5` |
| `SP\Matt\Matt_sbl.txt` | `b51e48969a81c1a56ffb3941f942077cae97a7df7b32dd5401782df4bdbea3ba` |
| `SP\Matt\Matt_web_clean.txt` | `0db80bcfa610432c6faa481e7a4d909b142597fb60ef10ce78bc7dc3d998059d` |
| `SP\Matt\p0_scripts\trail\rc_view.v2.py` | `9f2aba76f8c7f5632bcf823dc0e533ca7d269ed93d657eed9c21eb497a097c22` |
| `SP\Matt\decision_trail\readers\record_check_shares.v2.json` | `00f798ccffdcaefd7f03ac73d25c0f15bbbd2349f4c51c397a40245bf4f23a59` |
| `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md` | `4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66` |

What each is for (all READ ONLY; run only the viewer):

- `SP\Matt\disputes.json`: the filed record you check.
- `SP\Matt\review\r1\rows_fixed.b6.jsonl`: the final units.
- `SP\Matt\review\r1\reviewed_rows.jsonl`: the units as the blind readers read them.
- `SP\Matt\decision_trail\readers\RS\review_RS.json`: RS.
- `SP\Matt\decision_trail\readers\RF\review_RF.json`: RF.
- `SP\Matt\review\r1\confirm\joined\confirm.json`: the confirm readers, joined.
- `SP\Matt\decision_trail\judge\RULING.json`: the judge.
- `SP\Matt\review\r1\FIX_LIST.b1-b6.json`: the change list.
- `SP\Matt\review\r1\FIX_LOG.b1-b6.json`: the fix log.
- `SP\Matt\fable_end_review\routed_items.v1.jsonl`: sent on to the end review.
- `SP\Matt\fable_end_review\routed_items.addendum_1.jsonl`: sent on, second list.
- `SP\Matt\fable_end_review\routed_items.addendum_2.jsonl`: sent on, third list.
- `SP\Matt\decision_trail\greek_disagreements.v2.json`: the words two editions parse differently.
- `SP\Matt\decision_trail\Matt_number_crosswalk.v2.json`: old numbers to final numbers.
- `SP\Matt\book_strategy_Matt.md`: the plan.
- `SP\Matt\Matt_rp.txt`: RP.
- `SP\Matt\Matt_sbl.txt`: SBLGNT.
- `SP\Matt\Matt_web_clean.txt`: the WEB.
- `SP\Matt\p0_scripts\trail\rc_view.v2.py`: the viewer you run.
- `SP\Matt\decision_trail\readers\record_check_shares.v2.json`: the shares.
- `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md`: the continuation contract.

`SP\..\ERROR_PATTERN_LEDGER.v1.md`: READ lines 3412-3434 and 4872-4895 only, if you wish to verify the grant. Other sessions append to its end while you work, so it carries no digest here; those lines do not change.

## YOUR DELIVERABLE: `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\trailread_K5\record_check_K5.json`

```
{"lane": "K5", "book": "Matt", "reviewer_model": "claude-sonnet-5-5", "disputes_sha256": "<as verified>", "rows_sha256": "<as verified>",
 "decisions": [{"decision_id": "...", "seam_words": ["<exact words from RP, SBLGNT or the WEB>"], "grade": "real|thin|false", "grade_why": "<what makes it so, with the verse>",
    "entry": "true|false|incomplete", "entry_faults": [], "story": "true|false|incomplete", "story_faults": [], "statements_checked": 0, "note": "..."}],
 "units_checked": [{"decision_id": "...", "statements_checked": 0, "false": 0, "note": "<what you checked it against>"}],
 "words": [{"n": 1, "verse": "Matt.C.V", "word": "<RP word as printed>", "verdict": "true|false", "why": "<what shows it>"}],
 "decisions_missing": [{"decision_id": "...", "why": "<which part of the rule, and the record that shows it>"}],
 "front_faults": [],
 "row_statements_false": [{"decision_id": "...", "field": "...", "text": "<exact words>", "why": "...", "verse": "C:V"}],
 "boundary_wrong": [{"decision_id": "...", "verse": "C:V", "why": "..."}],
 "verdict": "pass|fail",
 "note": "<what you did not check, and anything a later reader should know>"}
```

- One object in `units_checked` for each of the 3 units of part 1, and one object in `decisions` for each of the 72 decisions of part 2, in the order given. For the sample units, `entry` and `story` are `"none"`.
- A fault is `{"kind": "false|missing", "text": "<exact words of the entry or story; for missing, the sentence it belongs beside, or empty>", "record": "<RS|RF|judge|confirm|fixlist|fixlog|endreview|rows|text, and the place>", "why": "<what the record says>"}`.
- `statements_checked`: how many statements of the entry and story you checked against a record.
- `words` has the words of your share in the order printed (empty if your share has none). `decisions_missing` is empty unless your share has part D.
- `verdict` is `pass` only if no grade is false, every entry, story and word is true, and `decisions_missing`, `row_statements_false` and `boundary_wrong` are empty.
  Thin grades are reported and do not by themselves fail the check.

## YOUR FINAL MESSAGE

JSON only: `{"lane": "K5", "deliverable_sha256": "...", "verdict": "pass|fail", "grades": {"real": 0, "thin": 0, "false": 0}, "stories_false": ["..."], "stories_incomplete": ["..."],
"entries_false": ["..."], "entries_incomplete": ["..."], "words_false": ["..."], "decisions_missing": ["..."], "units_checked": 0, "row_statements_false": ["..."], "boundary_wrong": ["..."], "not_checked": ["..."],
"e19_selfreport": "<say that you ran no listing and no glob>", "limit": "a summary of results, not independent proof"}`
