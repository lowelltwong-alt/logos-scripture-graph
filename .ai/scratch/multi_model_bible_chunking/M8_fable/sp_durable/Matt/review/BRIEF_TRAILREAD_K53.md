# Matthew record check: lane K53 (execution matt_trailread_K53_a1#e1)

LANE-MODEL: claude-sonnet-5-5

Matthew was divided into 202 reading units. For every hard decision (190 of them) a record was kept: who argued what, what was decided and why, and a short
plain story of it for a reader who was not there. You check part of that record. You did not write the units, review them, rule on them or write the stories. The owner's
words for what is wanted: "make sure those reason are real and easy to find. not thin check the box answers". A person who trusts a false story is worse off than one with
no story, so look for what is wrong and say it plainly. Work to the highest standard you have.

## E-19: paths and folders

- Your OUT directory is `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\trailread_K53`. It already exists, and so does `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\trailread_K53\work\`. Write your deliverable to `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\trailread_K53\record_check_K53.json` and working files
  (your notes, your own small scripts) to `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\trailread_K53\work\`. Write nowhere else. Never run git, never write a receipt.
- Never run an existence check, a listing, a glob or a recursive search. Every path you need is written here; open each by that exact path.
- If your context is compacted, re-read this whole brief first, then your own files under OUT, and go on from the last saved decision.
- You may run `python -B C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Matt\p0_scripts\trail\rc_view.v3.py` with any of its commands, and scripts of your own saved in `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\trailread_K53\work\`. Everything else is READ ONLY.
- Budget: about 40 tool calls. Write your deliverable in as few writes as you can; save it midway only if your context runs low.

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\trailread_K53

## Who is who in the records

RS is the first blind reader, a Sonnet model; RF is the second, a Fable model. Each read the whole book without sight of the other, divided it for itself first, and then
read the writer's units. The judge, a Fable model, ruled on the places where the two readers disagreed, after dividing the text for itself first. C1 to C6 are the confirm
readers, Sonnet models, who read the changed units after the fixes; `confirm` is their joined record. The writer is the Opus model that divided the book. ORCH is the session
that ran the work, also Opus: it applied the changes in the change list (`fixlist`, `fixlog`). The stories were written by Opus story writers from a file of facts that a
script drew from these records, and ORCH corrected some sentences by hand or by script; each entry's `story_by` says which. Lowell, the owner, decided the two closing
sentences at 13:53 and 19:1. What is sent on goes to a Fable review at the end of the whole campaign (`endreview`).

The blind readers read the units under older numbers, before some were joined or divided; `rc_view.v3.py readers ID` gives those numbers and prints what was saved under them.
Some breaks had been shown to both blind readers before their own division, by our mistake; the entries of those passages say so in `shown_beforehand`. Check that sentence
too, but do not report the mistake itself again.

## How you read (the orchestrating session's ruling; a script measures it when you land)

1. First, in one call, save your whole share as the lean viewer prints it:
   `python -B C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Matt\p0_scripts\trail\dump_share.v3.py K53 C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\trailread_K53\work\views`
   It writes, for each of your decisions in order, all seven parts (text, reasons, readers, changes, endreview, entry, story), each under a header line
   `===== M8-Matt-NNN : part =====`, into as few files as fit the Read tool (at most 40,000 characters each), and prints the list of files.
2. Read each of those files whole, once, with the Read tool, from its first line to its last. Do not skip a range and do not read only part of a file.
   The steps A to C below name the parts by the viewer's commands; you find each part in your files under its header.
3. Do not filter, cut, sample or shorten what the viewer prints: no head, tail, cut, sed, grep or awk on it, no pipe after it, no script of your own that runs the viewer and
   keeps part of what it prints, no "first and last verses only". The viewer already leaves out the fields a grade does not turn on (by the orchestrating session's ruling:
   book, model_id, chunk_index*, review_status, language, parent_collection, writer_*, non_authorizing*, strong_or_hebrew_tags_used and wj_or*), and it breaks a line longer than
   1,000 characters into lines that begin "    ... ", so that nothing is cut when you read it.
4. When you land, a script runs the same viewer on the same record and counts, for each of your decisions, every line of 25 characters or more of the seven parts in what your
   tool results showed you. A share under 99% is refused whole and goes to another reader; nothing is patched by hand. Earlier readers of this record were refused because
   they cut the viewer's output to save room. Your share is sized to fit whole: read all of it.
5. Use as few tool calls as you can: the dump once, each file once, the record files only where a claim needs checking, and your deliverable in as few writes as you can
   (once at the end is best). `search` is for checking a claim that something is absent; it prints snippets and does not count as reading a part.
6. For checks beyond the viewer: open every extra file you need for checks in one call, after reading your views.

## Your 10 decisions, in this order

1. M8-Matt-077 (12:38-12:45)
2. M8-Matt-078 (12:46-12:50)
3. M8-Matt-079 (13:1-13:9)
4. M8-Matt-080 (13:10-13:17)
5. M8-Matt-081 (13:18-13:23)
6. M8-Matt-082 (13:24-13:30)
7. M8-Matt-083 (13:31-13:33)
8. M8-Matt-084 (13:34-13:35)
9. M8-Matt-086 (13:44-13:46)
10. M8-Matt-087 (13:47-13:50)

All of them are hard decisions.

For each decision, in this order, so that you form your own view before the story gives you one:

**A. Are the reasons real?**
1. `rc_view.v3.py text ID`: read the verses in RP, the primary witness, and in SBLGNT and the WEB. What happens at each seam?
2. `rc_view.v3.py reasons ID`: the unit's own reasons. Grade them against the text:
   - **real**: they could only be about this passage. They name the words or the event at the actual seam, name the rival boundary by verse, give the rival's
     best argument and say what defeats it. If the confidence is not high, they say what the doubt is.
   - **thin**: nothing false, but one of those is missing or the reason could be pasted onto another passage. "No shared word" alone is thin.
   - **false**: a statement the reason rests on is not true of the text.
   Copy the words at the seam that you judged by, exactly as they stand in the text, into `seam_words`.

**B. Is the entry true to the records?** (hard decisions only)
3. `rc_view.v3.py readers ID`, `rc_view.v3.py changes ID` and `rc_view.v3.py endreview ID`: what each reader, the judge, the confirm readers and the change list say, and what was sent on.
4. `rc_view.v3.py entry ID`: the filed entry. Is each position given as its owner gave it? Is anything that bears on the decision left out: an objection, a rival, a question
   sent on, a change? Is the ruling's reason a reason, and did the named people decide it? Is the escalation true?

**C. Is the story true to the records?** (hard decisions only)
5. `rc_view.v3.py story ID`: each sentence with the files and places it rests on. Take it one statement at a time. Who said it, where, and did they say that? "Called it close"
   and "very close" are different words in the records: check which. Is the other side's case given at its real strength? Does it say what truly decided it?
   `still_open` should name everything the records leave open and nothing that is settled. A fault there is a story fault.
6. A story about where to divide the text should say what was at stake, who argued what, the other side's best case, what decided it and what is still open. A story about
   wording only should say what was wrong and that the boundary was kept. If something a later reader would need is missing, the verdict is `incomplete`.

**Absence needs a search.** When an entry or a story says or implies that only one reader said a thing, that nobody asked, that no question was sent on, or that there was
no objection, run `rc_view.v3.py search` over all the records, on the verse in both its forms (as 13:17 and as 13.17) and on the words, before you accept it. Do the same before
you write such a claim yourself.

Do not ask for a change of taste in the writing. Do not pass a statement you think is wrong because it is small.



If you find a statement in a unit itself that is false of the text, put it in `row_statements_false`. If the text itself shows a boundary to be wrong, and not only open to
another reading, put it in `boundary_wrong` with the verse that shows it. Neither is yours to settle: both go to the coordinating session first.

## INPUTS (verify each sha256 before use; a mismatch is a hard stop)

| input | sha256 |
|---|---|
| `SP\Matt\disputes.json` | `8d5d8b89d923790fb3fb2cd867821506799077525aae74e87e140d4492ab2236` |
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
| `SP\Matt\fable_end_review\routed_items.addendum_2.jsonl` | `502b0b12eacf5e435a5e2995ac672ab255820625358dfbd033aa8bbb40b57174` |
| `SP\Matt\decision_trail\greek_disagreements.v2.json` | `d73f79268fdde5dddb9511e77c83302340f04f2682c1289df68ff29320e219db` |
| `SP\Matt\decision_trail\Matt_number_crosswalk.v2.json` | `130d3062915e9b4f3b39678785a85a94f2db3d3dd8eab9d6a000d71419ba66eb` |
| `SP\Matt\book_strategy_Matt.md` | `bda261753bd490d85032cec99f92f971d37c88402b391421cd4f5a54cd521718` |
| `SP\Matt\Matt_rp.txt` | `50e87dd71b1e57f8e75d31f8371ef3f80abb5f06b8f6963627389da3aef058d5` |
| `SP\Matt\Matt_sbl.txt` | `b51e48969a81c1a56ffb3941f942077cae97a7df7b32dd5401782df4bdbea3ba` |
| `SP\Matt\Matt_web_clean.txt` | `0db80bcfa610432c6faa481e7a4d909b142597fb60ef10ce78bc7dc3d998059d` |
| `SP\Matt\p0_scripts\trail\rc_view.v3.py` | `23a67844a9e4ea163f615ea1e560d1e3c5c2fc7ec96ec9ae56482867fdfb55c5` |
| `SP\Matt\p0_scripts\trail\dump_share.v3.py` | `f59ade738a0726c26a46fd5ee8cf00476f705225d60684585b815b601a674002` |
| `SP\Matt\decision_trail\readers\lean_reading_plan.v3.json` | `8eba0e0485f6398b4c232bf5a31026088032ff0392f6b0c765ebdc818fa435ec` |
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
- `SP\Matt\p0_scripts\trail\rc_view.v3.py`: the lean viewer.
- `SP\Matt\p0_scripts\trail\dump_share.v3.py`: the tool that saves your share whole: run it once, as the brief says.
- `SP\Matt\decision_trail\readers\lean_reading_plan.v3.json`: the shares.
- `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md`: the continuation contract.

`SP\..\ERROR_PATTERN_LEDGER.v1.md`: READ lines 3412-3434 and 4872-4895 only, if you wish to verify the grant. Other sessions append to its end while you work, so it carries no digest here; those lines do not change.

## YOUR DELIVERABLE: `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\trailread_K53\record_check_K53.json`

```
{"lane": "K53", "book": "Matt", "reviewer_model": "claude-sonnet-5-5", "disputes_sha256": "<as verified>", "rows_sha256": "<as verified>",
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

- One object in `decisions` for each of the 10 decisions, in the order given. For the sample units, `entry` and `story` are `"none"`.
- A fault is `{"kind": "false|missing", "text": "<exact words of the entry or story; for missing, the sentence it belongs beside, or empty>", "record": "<RS|RF|judge|confirm|fixlist|fixlog|endreview|rows|text, and the place>", "why": "<what the record says>"}`.
- `statements_checked`: how many statements of the entry and story you checked against a record.
- `words` has the words of your share in the order printed (empty if your share has none). `decisions_missing` is empty unless your share has part D.
- `verdict` is `pass` only if no grade is false, every entry, story and word is true, and `decisions_missing`, `row_statements_false` and `boundary_wrong` are empty.
  Thin grades are reported and do not by themselves fail the check.

## YOUR FINAL MESSAGE

JSON only: `{"lane": "K53", "deliverable_sha256": "...", "verdict": "pass|fail", "grades": {"real": 0, "thin": 0, "false": 0}, "stories_false": ["..."], "stories_incomplete": ["..."],
"entries_false": ["..."], "entries_incomplete": ["..."], "words_false": ["..."], "decisions_missing": ["..."], "units_checked": 0, "row_statements_false": ["..."], "boundary_wrong": ["..."], "not_checked": ["..."],
"e19_selfreport": "<say that you ran no listing and no glob>", "limit": "a summary of results, not independent proof"}`
