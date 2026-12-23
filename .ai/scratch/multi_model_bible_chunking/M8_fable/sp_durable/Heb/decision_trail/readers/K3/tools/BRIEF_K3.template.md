# Hebrews record check: lane K3 (execution 1)

LANE-MODEL: {{MODEL}}

Hebrews was divided into 63 reading units. For every hard decision a record was kept: who argued what, what was decided and why, and a short plain story of it for a reader who was not
there. You check that record. You did not write the units, review them or write the stories. The owner's words for what is wanted: "make sure those reason are real and easy to find. not
thin check the box answers". A person who trusts a false story is worse off than one with no story, so look for what is wrong and say it plainly. Work to the highest standard you have.

**What reaches your screen is measured from this run's own record.** A decision counts as checked only if its whole packet was shown to you. Read each packet whole with the Read tool, one
file per call. Do not print packets through a script or in excerpts, and do not grade a decision from memory of another one.

## E-19: paths and folders

- Your OUT directory is `{{OUT}}`. It exists. Write only there.
- Every path you may open is in the table under INPUTS. Open each by that exact path. No directory listing, no glob, no search of folders. The records name other files of this campaign:
  do not open those. State in your final message that you ran none.
- Never open a session or agent transcript, an `.output` file or a compaction summary, even your own. If your context is compacted, re-read this whole brief first, then go on with the first
  packet that has no saved `dec_PNN.json`.
- Run Python with `python -B`. Of the inputs you may run only `search.py`. Never run git, never write a receipt.

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: {{CONTRACT}} sha256 {{CONTRACT_SHA}}
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: {{OUT}}

## Who is who in the records

- The **writer** is the Opus model that divided the letter; W1 to W8 are its lanes.
- **RF** is a full reader, a Fable model, and **RS** a full reader, a Sonnet model. Each read the whole letter without sight of the other. Both had read the plan of the book first. RF wrote its own
  division before it opened any unit of ours. RS had each of our units on its screen before it wrote its own reading of it. The stories call these two "both reviewers".
- **C1**, **C2** and **C3** are three confirm readers, Sonnet models. C1 read every changed row after the first fix round, C2 the rows changed after that, and C3, on 2026-12-21, all of them again.
  C1 and C2 were shown little of the Bible text; C3 was shown all of it. OW-40 is the owner's rule that allows two fix rounds, so what C3 found was not changed in the rows.
- **B1**, "the bare-text reader", a Sonnet model, divided the letter on 2026-12-21 from the bare text alone, with no plan, no units of ours and no count. The stories call it "a later reader, given
  only the bare text". For each break of ours the record says `agreed` (B1 drew it), `unsure` (B1 weighed it and left it out) or `not drawn` (B1 made no mark there). No row was changed because of it.
- **ORCH**, "the orchestrating session", is the Opus session that ran the work. It wrote the stories.
- No one has ruled on a boundary above the two full readers. What is sent on goes to Fable's review at the end of the whole campaign.

## What you check: {{N_DEC}} decisions

{{N_HARD}} of them are hard decisions with an entry and a story. {{SAMPLE}} are two of the {{N_REST}} units that were not hard decisions, drawn by a fixed rule: give them part A only.
The packets `P01.md` to `{{LAST_P}}` hold them in the order of the letter. Take them in that order. For each packet: read it whole, judge its decisions, and save `{{OUT}}\dec_PNN.json` (NN is the
packet's number; a list of the decision objects described below) before you open the next one.

In each packet a decision has five parts: A the Bible text, B the row's own reasons, C what every reader wrote, D the filed entry, E the story. Form your own view on A and B before you go on to C, D and E.
Where the entry repeats a reader's words, the packet prints them once, in part C, and says so in part D; a script has checked that they are the same words.

**A. Are the reasons real?** Read the verses in RP, the primary witness, in SBLGNT and in the WEB. What happens at each break? Then grade the row's reasons against the text:
- **real**: they could only be about this passage. They name the words or the event at the actual break, name the rival boundary by verse, give the rival's best argument and say what defeats it.
  If the confidence is not high, they say what the doubt is.
- **thin**: nothing false, but one of those is missing or the reason could be pasted onto another passage. "No shared word" alone is thin.
- **false**: a statement the reason rests on is not true of the text.
Copy the words at the break that you judged by, exactly as they stand in the text, into `seam_words`.

**B. Is the entry true to the records?** Is each position given as its owner gave it? Is anything that bears on the decision left out: an objection, a rival, a question sent on, a change, a break that B1 did
not draw? Is the ruling's reason a reason, and did the named people decide it? Is the escalation true? `still_open` says in one line what is open and what would settle it, or "Nothing": does it name
everything the records leave open, and nothing that is settled? A fault in it is an entry fault.

**C. Is the story true to the records?** Take it one statement at a time. Who said it, where, and did they say that? "Called it close" and "called it very close" are different words in the records: check
which. Is the other side's case given at its real strength? Does it say what truly decided it? Is everything still open named, and nothing open that is settled? A story about where to divide the text
should say what was at stake, who argued what, the other side's best case, what decided it and what is still open. A story about wording only should say what was wrong and that the boundary was kept.
If something a later reader would need is missing, the verdict is `incomplete`.

**Absence needs a search.** When an entry or a story says or implies that only one reader said a thing, that nobody asked, that no question was sent on, or that there was no objection, run
`python -B {{IN}}\search.py REGEX` over all the records, on the verse in both its forms (as 13:17 and as 13.17) and on the words, before you accept it. Do the same before you write such a claim yourself.

Do not ask for a change of taste in the writing. Do not pass a statement you think is wrong because it is small.

After the last packet, once each:

**D. Is a hard decision missing?** By the owner's rule a decision is hard if its confidence is low or medium_low; if anyone objected to it; if a reader disagreed (read it differently at first, or called it very
close); if its boundary moved; or if a question about it was sent on. For this book three more things count: B1 did not draw one of its breaks; B1 drew a break inside it; its case rests on a word that two editions
read differently. Check all 63 units against that by a script of your own over the files in `records`. A unit that meets the rule and has no entry goes into `decisions_missing`. A reader's list of Greek
words that the two editions parse differently is not a question sent on. A correction of wording that no reader asked for (asked by ORCH) is not an objection.

**E. The words the two editions read differently.** `W1.md` holds {{N_WORDS}} words, each with an answer on whether the boundary rests on it, the reason, and who said so. For each, look at the verses and at the row's
reasons and its rival. Is YES or NO right? Is the reason true of this passage? Is `rests_said_by` true to RF and RS in every field, and is anything either said about that word left out?

**F. The two readable files.** `D1.md` is `DISPUTES_Heb.md` without the parts that are made from one entry: the opening, section 1 on 13:10-13:17, and the last sections. `N1.md` is `NOTES.md`, whole. Check their
counts by script against the files in `records`, and their statements against the records. A statement about something that is not in your files (what a run cost, what was on another reader's screen, what
the owner said) you cannot check: list it once under `not_checked`, and do not call it a fault. What is wrong goes into `front_faults` or `notes_faults`.

**G. Three findings of C3.** On 10:32-10:39, 12:4-12:11 and 12:12-12:13 (`M8-Heb-041`, `M8-Heb-053`, `M8-Heb-054`) C3 found a fault and ORCH answered that C3 was mistaken. Look at both sides, at the text, at the
strategy (`records\book_strategy_Heb.md`) and at the row, and say for each who is right and why. For `M8-Heb-053` C3 has two findings: judge each.

`L1.md` holds every change of wording and the breaks that go to the end review; use it for parts D and F.

Known already, so not to be reported again: the label points in `records\label_corrections.v2.json` (a true statement with the wrong kind of label, left for the end review).

If you find a statement in a row itself that is false of the text, put it in `row_statements_false`. If the text itself shows a boundary to be wrong, and not only open to another reading, put it in
`boundary_wrong` with the verse that shows it. Neither is yours to settle: both go to the coordinating session first.

## INPUTS (verify each sha256 before use; a mismatch is a hard stop)

`IN` is `{{IN}}`.

| path | sha256 |
|---|---|
{{PINS}}

The files in `records` are for scripts and for `search.py`: do not print them whole.

## YOUR DELIVERABLE: `{{OUT}}\record_check_K3.json`

Build it by script from your `dec_PNN.json` files and your answers to parts D to G. UTF-8, LF line ends, one JSON object:

```
{"schema": "m8_record_check.v2", "book": "Heb", "lane": "K3", "reviewer_model": "{{MODEL}}",
 "disputes_sha256": "{{DISPUTES_SHA}}",
 "rows_sha256": "{{ROWS_SHA}}",
 "verdict": "pass|fail",
 "decisions": [{"decision_id": "...", "seam_words": ["<exact words from RP, SBLGNT or the WEB>"], "grade": "real|thin|false", "grade_why": "<what makes it so, with the verse>",
    "entry": "true|false|incomplete", "entry_faults": [], "story": "true|false|incomplete", "story_faults": [], "statements_checked": 0, "note": "..."}],
 "words": [{"n": 1, "verse": "Heb.C.V", "word": "<RP word as printed>", "verdict": "true|false", "why": "<what shows it>"}],
 "front_faults": [{"text": "<exact words>", "why": "<what the record says>", "fix": "..."}],
 "notes_faults": [{"text": "<exact words>", "why": "<what the record says>", "fix": "..."}],
 "decisions_missing": [{"decision_id": "...", "why": "<which part of the rule it meets>", "record": "<RF|RS|C1|C2|C3|B1|requests, and the words>"}],
 "c3_findings": [{"decision_id": "...", "finding": "<C3's words>", "right": "C3|ORCH|neither", "why": "<what shows it, with the place>"}],
 "row_statements_false": [{"decision_id": "...", "field": "...", "text": "<exact words>", "why": "...", "verse": "C:V"}],
 "boundary_wrong": [{"decision_id": "...", "verse": "C:V", "why": "...", "proposed": ["Heb.C.V-Heb.C.V"]}],
 "not_checked": ["..."],
 "note": "<anything a later reader should know>"}
```

- A fault in `entry_faults` or `story_faults` is `{"kind": "false|missing", "text": "<exact words of the entry or story; for missing, the sentence it belongs beside, or empty>",
  "record": "<RF|RS|C1|C2|C3|B1|requests|rows|text, and the place>", "why": "<what the record says, quoted>", "fix": "<the words you would put there>"}`. The verdict is `true` only if its list of faults is empty.
- `words` has all {{N_WORDS}} words in the order printed. For a `false`, `why` says which part is wrong, the record that shows it, and the words you would put there.
- `statements_checked` counts the separate statements of the entry and story that you checked against a record. For the two units without a story, `entry` and `story` are null and `statements_checked` is 0.
- One entry in `decisions` per decision, {{N_DEC}} in all, in the order of the letter.
- `verdict` is `pass` only if no grade is false, every entry, story and word is true, and `front_faults`, `notes_faults`, `decisions_missing`, `row_statements_false` and `boundary_wrong` are empty. Thin grades are
  reported and do not fail the check. Otherwise it is `fail`. A fail is a useful answer: do not soften it.
- Write a verse as chapter, colon, verse; write a span as `Heb.C.V-Heb.C.V`.
- Before you finish, check by script that the ids are the packets' ids in order, that every one of your `seam_words` stands in the verses of its unit or the verse beside it, and that every text you quote stands in the place you name.

## YOUR FINAL MESSAGE

JSON only: `{"lane": "K3", "deliverable_sha256": "...", "verdict": "pass|fail", "grades": {"real": 0, "thin": 0, "false": 0}, "stories_false": ["..."], "stories_incomplete": ["..."],
"entries_false": ["..."], "entries_incomplete": ["..."], "words_false": ["..."], "front_faults": 0, "notes_faults": 0, "decisions_missing": ["..."], "c3_findings": ["..."], "row_statements_false": ["..."],
"boundary_wrong": ["..."], "not_checked": ["..."], "e19_selfreport": "..."}`.
Say plainly what you did not check.
