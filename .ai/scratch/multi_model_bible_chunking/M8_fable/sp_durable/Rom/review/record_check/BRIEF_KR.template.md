# RECORD CHECK BRIEF: are the reasons for these hard decisions in Romans real? Lane @@K@@, execution `@@ATT@@#e1`

LANE-MODEL: claude-sonnet-5-6

@@NHARD@@ of the passages in your share were hard decisions. For every hard decision a record was kept: who argued what, what was decided and why, and a short plain story of it for someone who was not there.
You check that record. You did not write the passages, review them or write the stories. The owner's words for what is wanted: "make sure those reason are real and easy to find. not thin check the box answers".
A person who trusts a false story is worse off than one with no story, so look for what is wrong and say it plainly. This brief is binding.

**Your share.** @@SHARE@@ Other readers check the other shares. Do not open any other share.

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: @@SP@@\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 @@CONTRACT@@
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: @@OUT@@

## E-19: paths and folders

- Your OUT directory is `@@OUT@@`. It already exists, with `work\` in it. Write straight into it, and nowhere else. Never run git, never write a receipt, never touch a registry.
- Never run any existence check, listing, glob or recursive search against OUT or any other directory. A shell wildcard is a glob.
- Apart from this brief and your own files, every path you may read is in the table under PINNED INPUTS; the ledger lines that your launch message names may be read too. Open each by that exact path. The records name other files of the campaign: do not open those. State in your final message that you ran no listing and no glob.
- Never open a session or agent transcript, an `.output` file or a compaction summary, even your own. If your context is compacted, re-read this whole brief first, then your own files under OUT, and go on with the first step that has no file yet. Say in your final message that it happened.
- Run Python with `python -B` and with `PYTHONDONTWRITEBYTECODE=1`, `PYTHONUTF8=1` set, only as the two commands this brief gives. No network.

AFTER-CLOSE SCOPE: @@SCOPE@@

## PINNED INPUTS

SP = `@@SP@@`. These are the sha256 digests of the files as this brief was built.

| File | sha256 |
|---|---|
@@TABLE@@

How each one is used:
@@USES@@

The lookup: `python -B "@@SP@@\Rom\review\rom_text_lookup.py"` followed by one of these.
- `verse 9:24 11:16-18` prints verses in both Greek editions and in English, as printed.
- `word ἐρεῖς "ἐρεῖς οὖν" καλε*` counts forms, phrases and beginnings of words in both Greek editions and names their verses. Accents and capitals do not matter. It finds forms, not dictionary words, so ask for every form or stem. One call may hold many.
- `web called "for this reason"` does the same in the English.

## WHO IS WHO

- **The writers** were Opus models (claude-opus-5-5). Each wrote one part of the letter, W1 to W9.
- **The first reviewer** (L1 in the records) was an Opus model. **The second reviewer** (L2), a Fable model, read the Greek.
- **The judge of a part** (`part_boss`) and **the judge of the whole book** (`boss`) were Fable models. Only they, and the owner, decided disputes.
- **The fix-up author** changed wording after a ruling. **The close lane** checked the finished book.
- **Lowell** is the owner. On 2026-12-22 Lowell decided two places: 9:19-29 is one passage, and 11:16-24 is one passage.
- The stories were written by the Opus model that ran the work.

In the records, `->` names the file and line a step was taken from, and "tied to this unit by" says why the step is listed there. "routed to the end-of-campaign review" means that nobody has ruled yet.
A record dated before 2026-12-22 may describe a passage that has since been joined to another. Judge it as of its own date; its date is no fault.

## THE CHECK

**Work in few replies.** Every reply you make reads your whole context again, so the number of replies sets the cost. About ten are enough: put many tool calls into one reply, and ask the lookup many things in one call. This is not a limit: if you need more, take them.
Read every file whole, with the Read tool, by its exact path. What your tools showed you is measured, and so is the order of the two steps: under 99% the check is not used. If a tool shows only part of a file, read the rest by line range before you go on.
A line that begins with `~` goes on from the line above it.

**Step 1. Are the reasons real?** In one reply read @@F1@@ and the contract. For each of your @@NALL@@ passages look at the verses: what happens at each edge? Look up what you doubt. Then grade the passage's own reasons against the text:
- **real**: they could only be about this passage. They name the words or the event at the actual edge, name the best rival by verse, give its best argument and say what defeats it. If the confidence is not high, they say what the doubt is.
- **thin**: nothing false, but one of those is missing, or the reason could be pasted onto another passage. "No shared word" alone is thin.
- **false**: a statement the reason rests on is not true of the text.

Save all the grades in one file, `@@OUT@@\G.json`, **before you open any other file of the packet**, and do not change it afterwards.

**Step 2. Is the record true?** Only now, in one or two replies, read all the other files of your share: @@F2@@.
The files numbered 1 to @@NREC@@ print everything that is recorded for each passage, step by step; the step "disputes record" holds the record itself, with its number after `/entries/`. `@@K@@_records_rest.md` gives each record's title, rival and list of who held what.
Your @@NR@@ records are: @@RECS@@.
A record can stand under several passages. Check it once, and give one verdict.
1. **The entry** (everything in a record except its story). Is every reason it was listed true? Is anything that bears on the decision left out: an objection, a rival, a question sent on, a change? Is the ruling's reason a reason, true of the text, and did the named people decide it? Is the escalation true? Does `still_open` name everything the steps leave open, and nothing that is settled?
2. **The story.** Take it one statement at a time. Who said it, where, and did they say that? "Close" and "very close" are different words in the records. Is the other side's case given at its real strength? Does it say what truly decided it? A story about where to divide says what was at stake, who argued what, what decided it and what is still open. A story about wording only says what was wrong and that the boundary was kept. If something a later reader would need is missing, the verdict is `incomplete`.
3. **Every statement about the text** in the entry or the story (this word stands there, this is the only place, this person speaks first): look it up. When a count or an "only" is claimed, look for every form of the word, in both editions.
4. **Absence needs a search.** When a record says that only one person said a thing, that nobody asked, or that there was no objection, look through every step of that passage before you accept it. Do the same before you write such a claim yourself.
@@NEW@@
Do not ask for a change of taste in the writing. Do not pass a statement you think is wrong because it is small.
Then save `@@OUT@@\E.json`.

## FACTS YOU NEED

1. RP (Robinson-Pierpont) is the primary Greek witness. SBLGNT is the second, and must be disclosed where the two differ and it bears on an edge. RP prints the doxology at 14:24-26, where SBLGNT does not print it. Verse 16:24 stands in both; SBLGNT prints it between signs that point to a variant reading.
2. The text file gives the Greek in small letters. A capital in a word the record quotes is not a fault.
3. The words in brackets say how a statement was known: MEASURED (counted by a script), EXTRACTED (read off a file), INFERRED (a judgment). A judgment called EXTRACTED, or the reverse, is a finding only if it misleads about the edge.
4. Low confidence, honestly held, is not a fault. A difference between your own cut and the passage is not a fault either; if the text plainly supports other edges, say so under `boundary_wrong`.
5. "UNAVAILABLE" means that nobody said. That is an honest answer, not a fault.
6. The book's plan and the scripts' own files are not in your share. A statement that rests on them alone goes into `not_checked`. A claim about the whole letter (only, first, every, a count) is settled with the lookup.

## THE FILES YOU WRITE

`G.json`, one object for each passage, in this order: @@IDS@@.

```json
{"reviewer_model": "claude-sonnet-5-6", "grades": [{"decision_id": "@@ID1@@", "grade": "real", "why": "<which words at which edge, which rival, what defeats it; at least a full sentence>", "seam_words": ["<words at the edge you judged by, copied exactly as the reasons file or the text file prints them>"], "finding": null}]}
```

`E.json`, one `records` object for each record, in this order: @@RNOS@@. Every fault is a finding.

```json
{"reviewer_model": "claude-sonnet-5-6",
 "records": [{"record_no": @@R1@@, "entry": "true", "story": "false", "statements_checked": 9, "note": "<what you looked up>"}],
 "findings": [{"id": "@@K@@-01", "decision_id": "@@RID1@@", "record_no": @@R1@@, "where": "story", "kind": "false", "text": "<the exact words at fault; for something missing, the sentence it belongs beside>", "record": "<whose words or which verse shows it, quoted>", "why": "<a sentence>",
               "fixes": [{"old": "<the exact words as they stand>", "new": "<the words that should stand there>"}]}],
 "row_statements_false": [{"decision_id": "@@ID1@@", "text": "<exact words of the reasons file>", "verse": "C:V", "why": "<a sentence>"}],
 "boundary_wrong": [{"decision_id": "@@ID1@@", "verse": "C:V", "why": "<a sentence>", "proposed": ["C:V-C:V"]}],
 "new_sentences": @@EXNEW@@,
 "choices": @@EXCH@@}
```

- The values above show the form only. An empty list stays as `[]`.
- `entry` and `story` are `"true"`, `"false"` or `"incomplete"`, in quotation marks; `"true"` exactly when there is no finding about that part.
- `where` is one of: `title`, `listed_because`, `rival`, `positions`, `escalation`, `ruling/by`, `ruling/decision`, `ruling/reason`, `ruling/evidence`, `before_after`, `outcome`, `still_open`, `would_change_it`, `story`, `reasons`. `kind` is `false`, `missing` or `thin`. Number the findings @@K@@-01, @@K@@-02 and so on.
- **Fixes go in word for word.** The record is corrected with your `new` words exactly as you write them, so write them as they should stand, and be sure that they are true. `old` must stand word for word in that part of that record; leave it empty to add.
- **A grade of `thin` or `false` needs a finding** with `where` `reasons`. Choose its id when you grade, put it in the grade's `finding`, and write the finding into `E.json`. The passages themselves are closed, so there `old` is empty, and `new` gives the words that should stand in the record's reason. `record_no` is the record of that passage@@ONLY1@@.
- `decision_id` in a finding is a passage under which that record stands.
@@NEWFORM@@
## FINISH

Run this as one line:

`python -B "@@SP@@\Rom\review\record_check\assemble_record_check_rom.py" --todo "@@PK@@\todo_@@K@@.json" --packet "@@PK@@" --dir "@@OUT@@" --attempt @@ATT@@ --out "@@OUT@@\record_check_@@K@@.json"`

It checks that every passage and every record has one answer and that each quoted text stands where you say, and it writes the file. If it refuses, correct the file it names and run it again. A grade may change there only in its form, never in its verdict. Do not write or edit `record_check_@@K@@.json` by hand.

A fail is a useful answer: do not soften it. If you cannot finish, say where you stopped: a part-check is reported as a part-check.

## YOUR FINAL MESSAGE

JSON only: `{"attempt_id": "@@ATT@@", "grades": {"real": 0, "thin": 0, "false": 0}, "entries_not_true": [0], "stories_not_true": [0], "findings": 0, "new_sentences_not_true": [0], "row_statements_false": 0, "boundary_wrong": ["..."], "record_check_sha256": "...", "context_compacted": 0, "unresolved_uncertainty": [{"what": "...", "why_it_matters": "..."}], "not_checked": ["..."], "e19_selfreport": "ran no listing, no glob, no recursive search; read only the exact paths named"}`.
