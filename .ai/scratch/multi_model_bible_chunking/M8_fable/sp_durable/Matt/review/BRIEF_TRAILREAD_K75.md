# Matthew record check: lane K75 (execution matt_trailread_K75_a1#e1)

LANE-MODEL: claude-sonnet-5-6

Matthew was divided into 202 reading units. For every hard decision (193 of them) a record was kept: who argued what, what was decided and why, and a short
plain story of it for a reader who was not there. You check part of that record. You did not write the units, review them, rule on them or write the stories. The owner's
words for what is wanted: "make sure those reason are real and easy to find. not thin check the box answers". A person who trusts a false story is worse off than one with
no story, so look for what is wrong and say it plainly. Work to the highest standard you have.

## E-19: paths and folders

- Your OUT directory is `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\trailread_K75`. It already exists, and so does `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\trailread_K75\work\`. Write your deliverable to `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\trailread_K75\record_check_K75.json` and working files
  (your notes, your own small scripts) to `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\trailread_K75\work\`. Write nowhere else. Never run git, never write a receipt.
- Never run an existence check, a listing, a glob or a recursive search. Every path you need is written here; open each by that exact path.
- If your context is compacted, re-read this whole brief first, then your own files under OUT, and go on from the last saved decision.
- You may run `python -B C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Matt\p0_scripts\trail\rc_view.v5.py` with any of its commands, and scripts of your own saved in `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\trailread_K75\work\`. Everything else is READ ONLY.
- Budget: about 40 tool calls. Write your deliverable in one write, at the end.

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\trailread_K75

## Who is who in the records

RS is the first blind reader, a Sonnet model; RF is the second, a Fable model. Each read the whole book without sight of the other, divided it for itself first, and then
read the writer's units. The judge, a Fable model, ruled on the places where the two readers disagreed, after dividing the text for itself first. C1 to C6 are the confirm
readers, Sonnet models, who read the changed units after the fixes; `confirm` is their joined record. The writer is the Opus model that divided the book. ORCH is the session
that ran the work, also Opus: it applied the changes in the change list (`fixlist`, `fixlog`). The stories were written by Opus story writers from a file of facts that a
script drew from these records, and ORCH corrected some sentences by hand or by script; each entry's `story_by` says which. Lowell, the owner, decided the two closing
sentences at 13:53 and 19:1. What is sent on goes to a Fable review at the end of the whole campaign (`endreview`).

The blind readers read the units under older numbers, before some were joined or divided; `rc_view.v5.py readers ID` gives those numbers and prints what was saved under them.
Some breaks had been shown to both blind readers before their own division, by our mistake; the entries of those passages say so in `shown_beforehand`. Check that sentence
too, but do not report the mistake itself again.

## How you read (the orchestrating session's ruling; a script measures it when you land)

1. First, in one call, save your whole share as the lean viewer prints it:
   `python -B C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Matt\p0_scripts\trail\dump_share.v5.py K75 C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\trailread_K75\work\views`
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

## Your 1 decisions, in this order

1. M8-Matt-032 (6:16-6:18) - sample unit, part A only

It is a sample unit: one of the 9 units that were not hard decisions. It has no entry and no story, so give it part A only. The viewer says so in those two parts; read the other five all the same. If its reasons hold a false statement, report it in `row_statements_false`, not as a fault of an entry.

For each decision, in this order, so that you form your own view before the story gives you one:

**A. Are the reasons real?**
1. `rc_view.v5.py text ID`: read the verses in RP, the primary witness, and in SBLGNT and the WEB. What happens at each seam?
2. `rc_view.v5.py reasons ID`: the unit's own reasons. Grade them against the text:
   - **real**: they could only be about this passage. They name the words or the event at the actual seam, name the rival boundary by verse, give the rival's
     best argument and say what defeats it. If the confidence is not high, they say what the doubt is.
   - **thin**: nothing false, but one of those is missing or the reason could be pasted onto another passage. "No shared word" alone is thin.
   - **false**: a statement the reason rests on is not true of the text.
   Copy the words at the seam that you judged by, exactly as they stand in the text, into `seam_words`.

**B. Is the entry true to the records?** (hard decisions only)
3. `rc_view.v5.py readers ID`, `rc_view.v5.py changes ID` and `rc_view.v5.py endreview ID`: what each reader, the judge, the confirm readers and the change list say, and what was sent on.
4. `rc_view.v5.py entry ID`: the filed entry. Is each position given as its owner gave it? Is anything that bears on the decision left out: an objection, a rival, a question
   sent on, a change? Is the ruling's reason a reason, and did the named people decide it? Is the escalation true?

**C. Is the story true to the records?** (hard decisions only)
5. `rc_view.v5.py story ID`: each sentence with the files and places it rests on. Take it one statement at a time. Who said it, where, and did they say that? "Called it close"
   and "very close" are different words in the records: check which. Is the other side's case given at its real strength? Does it say what truly decided it?
   `still_open` should name everything the records leave open and nothing that is settled. A fault there is a story fault.
6. A story about where to divide the text should say what was at stake, who argued what, the other side's best case, what decided it and what is still open. A story about
   wording only should say what was wrong and that the boundary was kept. If something a later reader would need is missing, the verdict is `incomplete`.

**Absence needs a search.** When an entry or a story says or implies that only one reader said a thing, that nobody asked, that no question was sent on, or that there was
no objection, run `rc_view.v5.py search` over all the records, on the verse in both its forms (as 13:17 and as 13.17) and on the words, before you accept it. Do the same before
you write such a claim yourself.

Do not ask for a change of taste in the writing. Do not pass a statement you think is wrong because it is small.



If you find a statement in a unit itself that is false of the text, put it in `row_statements_false`. If the text itself shows a boundary to be wrong, and not only open to
another reading, put it in `boundary_wrong` with the verse that shows it. Neither is yours to settle: both go to the coordinating session first.

## INPUTS (verify each sha256 before use; a mismatch is a hard stop)

| input | sha256 |
|---|---|
| `SP\Matt\disputes.json` | `c7352fc0fe2a13b6ba08f77fb09eebfe30efe7b841b4fd159b8a593a1c22a0ec` |
| `SP\Matt\review\r1\rows_fixed.b8.jsonl` | `03ee831704b5696e5798655cf9415e542697be14ae184e3a4d5c3b8e06ce964a` |
| `SP\Matt\review\r1\reviewed_rows.jsonl` | `312a6d599ca4555ff491f4e19b506eb2030c3c3a47daf580374d71b996cc7862` |
| `SP\Matt\decision_trail\readers\RS\review_RS.json` | `95b578b130e2be7fb0e2731fa3030db41ee119a1f498e66d86ef5019d2f1fb43` |
| `SP\Matt\decision_trail\readers\RF\review_RF.json` | `59ed0bf421cef1fa81091b8488201347c5e2cdf114dc4aae26d68dfbb1cc7a1e` |
| `SP\Matt\review\r1\confirm\joined\confirm.json` | `541814543a9c649a6e729de59507773ff6a6df3190db95681112c8aaaa209bc8` |
| `SP\Matt\decision_trail\judge\RULING.json` | `d0dff845ea1a59cd0ea8ea859eb4b939fe17b73e8f8db196f6709366eadce4ff` |
| `SP\Matt\review\r1\FIX_LIST.b1-b8.json` | `20c36cfd719eb2deaab27de483365a1a486e86038d1c906a03837155f969dd26` |
| `SP\Matt\review\r1\FIX_LOG.b1-b8.json` | `7e7cb437d78784a13666415811bab7314d0e9b1623cb0a9d19a4b221c6958f75` |
| `SP\Matt\fable_end_review\routed_items.v1.jsonl` | `e1b70adb961c96eb53db54f1f2e71a3fbe7d4761f3098d745b1c79add08a6dae` |
| `SP\Matt\fable_end_review\routed_items.addendum_1.jsonl` | `e5a22a682cfd7bf09d9e6aaeda7fb62c4a17ee5d65e2f57e802cd50d197092cd` |
| `SP\Matt\fable_end_review\routed_items.addendum_2.jsonl` | `502b0b12eacf5e435a5e2995ac672ab255820625358dfbd033aa8bbb40b57174` |
| `SP\Matt\fable_end_review\routed_items.addendum_3.jsonl` | `8f92375af65c338915d63c405a810ccfceb51ece36a56ffb6ef55ea6efcbed89` |
| `SP\Matt\fable_end_review\routed_items.addendum_4.jsonl` | `087dac3fb9cf8579f8c3b7c7555b1ba0ab1d494d5179885f26a2cf02a3612265` |
| `SP\Matt\fable_end_review\routed_items.addendum_5.jsonl` | `57bf83b3460dbd3dc11c10cb26eb8fd8d6582a099a199d1d53daf00d5c1d00e7` |
| `SP\Matt\fable_end_review\routed_items.addendum_6.jsonl` | `77cc864c343187c08b702d0dcb2dc7faea5600c94ea241885e0c1d77e419896d` |
| `SP\Matt\fable_end_review\routed_items.addendum_7.jsonl` | `f2d3d3c630f65d5356956a80e0cc5b400c2fc139e32edf75977ff07ce27031a3` |
| `SP\Matt\fable_end_review\routed_items.addendum_8.jsonl` | `8a069e4b322f61e957d1f420d6f774b07b344913fb556dc4c77f6e524c7740be` |
| `SP\Matt\decision_trail\greek_disagreements.v5.json` | `d0636aeae0a773d3b6a72fb27e2355bd6e9b6666555d60e81e40e3782228c913` |
| `SP\Matt\decision_trail\Matt_number_crosswalk.v2.json` | `130d3062915e9b4f3b39678785a85a94f2db3d3dd8eab9d6a000d71419ba66eb` |
| `SP\Matt\book_strategy_Matt.md` | `bda261753bd490d85032cec99f92f971d37c88402b391421cd4f5a54cd521718` |
| `SP\Matt\Matt_rp.txt` | `50e87dd71b1e57f8e75d31f8371ef3f80abb5f06b8f6963627389da3aef058d5` |
| `SP\Matt\Matt_sbl.txt` | `b51e48969a81c1a56ffb3941f942077cae97a7df7b32dd5401782df4bdbea3ba` |
| `SP\Matt\Matt_web_clean.txt` | `0db80bcfa610432c6faa481e7a4d909b142597fb60ef10ce78bc7dc3d998059d` |
| `SP\Matt\p0_scripts\trail\rc_view.v5.py` | `800e7a352edbca2c6c4a1236084d1b55d4ffb05fc7439af0f8bfd0c85bb454c5` |
| `SP\Matt\p0_scripts\trail\dump_share.v5.py` | `b6cea5a6ef2a9400d6c4d2ca779a0394e389d13a07b9bd6a006b3eabeba7d75e` |
| `SP\Matt\decision_trail\readers\lean_reading_plan.k75.v1.json` | `9ce4e68bdef26311a011f848b4619af1e7d66cc50b2532262bec184a79bf5bab` |
| `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md` | `4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66` |

What each is for (all READ ONLY; run only the viewer):

- `SP\Matt\disputes.json`: the filed record you check.
- `SP\Matt\review\r1\rows_fixed.b8.jsonl`: the final units.
- `SP\Matt\review\r1\reviewed_rows.jsonl`: the units as the blind readers read them.
- `SP\Matt\decision_trail\readers\RS\review_RS.json`: RS.
- `SP\Matt\decision_trail\readers\RF\review_RF.json`: RF.
- `SP\Matt\review\r1\confirm\joined\confirm.json`: the confirm readers, joined.
- `SP\Matt\decision_trail\judge\RULING.json`: the judge.
- `SP\Matt\review\r1\FIX_LIST.b1-b8.json`: the change list.
- `SP\Matt\review\r1\FIX_LOG.b1-b8.json`: the fix log.
- `SP\Matt\fable_end_review\routed_items.v1.jsonl`: sent on to the end review.
- `SP\Matt\fable_end_review\routed_items.addendum_1.jsonl`: sent on, list 2.
- `SP\Matt\fable_end_review\routed_items.addendum_2.jsonl`: sent on, list 3.
- `SP\Matt\fable_end_review\routed_items.addendum_3.jsonl`: sent on, list 4.
- `SP\Matt\fable_end_review\routed_items.addendum_4.jsonl`: sent on, list 5.
- `SP\Matt\fable_end_review\routed_items.addendum_5.jsonl`: sent on, list 6.
- `SP\Matt\fable_end_review\routed_items.addendum_6.jsonl`: sent on, list 7.
- `SP\Matt\fable_end_review\routed_items.addendum_7.jsonl`: sent on, list 8.
- `SP\Matt\fable_end_review\routed_items.addendum_8.jsonl`: sent on, list 9.
- `SP\Matt\decision_trail\greek_disagreements.v5.json`: the words two editions parse differently.
- `SP\Matt\decision_trail\Matt_number_crosswalk.v2.json`: old numbers to final numbers.
- `SP\Matt\book_strategy_Matt.md`: the plan.
- `SP\Matt\Matt_rp.txt`: RP.
- `SP\Matt\Matt_sbl.txt`: SBLGNT.
- `SP\Matt\Matt_web_clean.txt`: the WEB.
- `SP\Matt\p0_scripts\trail\rc_view.v5.py`: the lean viewer.
- `SP\Matt\p0_scripts\trail\dump_share.v5.py`: the tool that saves your share whole: run it once, as the brief says.
- `SP\Matt\decision_trail\readers\lean_reading_plan.k75.v1.json`: the shares.
- `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md`: the continuation contract.

`SP\..\ERROR_PATTERN_LEDGER.v1.md`: READ lines 3412-3434 and 4872-4895 only, if you wish to verify the grant. Other sessions append to its end while you work, so it carries no digest here; those lines do not change.

## YOUR DELIVERABLE: `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\trailread_K75\record_check_K75.json`

```
{"lane": "K75", "book": "Matt", "reviewer_model": "claude-sonnet-5-6", "disputes_sha256": "<as verified>", "rows_sha256": "<as verified>",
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

- One object in `decisions` for each of the 1 decisions, in the order given. For the sample units, `entry` and `story` are `"none"`.
- A fault is `{"id": "K75-F1", "decision_id": "...", "kind": "false|missing", "where": "<the field it stands in>", "text": "<exact words of the entry or story; for missing, the sentence it belongs beside>", "fixes": [{"old": "<exact words that stand there now>", "new": "<the words that should stand in their place>"}], "record": "<RS|RF|judge|confirm|fixlist|fixlog|endreview|rows|text, and the place>", "why": "<what the record says>"}`.
  Number the faults F1, F2, F3 and so on through your whole report. `where` is the name of the field: `story`, `still_open`, `would_change_it`, `outcome`, `escalation`, `ruling/reason`,
  or `positions/2/view` for the third position (counted from 0). One fault is about one field; if the same mistake stands in two fields, report it twice.
- **Every fault needs `fixes`, in your own words.** Your words may be put into the record exactly as you write them, so write what should stand there: true to the records and complete.
  `old` is copied exactly, from within one printed line, and stands in that field only once. For something missing, `old` is the sentence it belongs beside, and `new` is that
  sentence with the missing words added. Do not propose a fix that you have not checked against a record.
- In `story`, `still_open` and `would_change_it`, write like the text around it: plain words, whole sentences, verses as 12:9. No Greek, no quotation marks, no decision numbers and no codes or
  file names. Say "the Sonnet reader", "the Fable reader", "the judge", "the confirm reader" and "the writer". Do not use the words row, lane, tier, packet, pilcrow or fix list there.
- If you grade a reason `thin` or `false`, also report what is wrong with it as a fault, with `where` as `ruling/reason`, and end `grade_why` with one sentence: either "<the fault's id> supplies
  what was missing", if your own fix would make the reason real, or what would still be missing after it. The grade itself is for the reason as it stands now.
- `statements_checked`: how many statements of the entry and story you checked against a record.
- `words` has the words of your share in the order printed (empty if your share has none). `decisions_missing` is empty unless your share has part D.
- `verdict` is `pass` only if no grade is false, every entry, story and word is true, and `decisions_missing`, `row_statements_false` and `boundary_wrong` are empty.
  Thin grades are reported and do not by themselves fail the check.

## YOUR FINAL MESSAGE

JSON only: `{"lane": "K75", "deliverable_sha256": "...", "verdict": "pass|fail", "grades": {"real": 0, "thin": 0, "false": 0}, "stories_false": ["..."], "stories_incomplete": ["..."],
"entries_false": ["..."], "entries_incomplete": ["..."], "words_false": ["..."], "decisions_missing": ["..."], "units_checked": 0, "row_statements_false": ["..."], "boundary_wrong": ["..."], "not_checked": ["..."],
"e19_selfreport": "<say that you ran no listing and no glob>", "limit": "a summary of results, not independent proof"}`
