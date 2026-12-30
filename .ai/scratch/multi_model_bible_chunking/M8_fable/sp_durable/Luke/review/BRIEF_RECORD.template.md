# RECORD CHECK BRIEF: are the reasons for Luke's hard decisions real? (M8_fable, lean process, OW-49)

LANE-MODEL: {{MODEL}}

Luke was divided into {{N_ROWS}} passages. For every hard decision a record was kept: who argued what, what was decided and why, and a short plain
story of it for someone who was not there. You check that record. Attempt `{{ATTEMPT}}`, execution `{{EXECUTION}}`. You did not write the
passages, review them or write the stories. The owner's words for what is wanted: "make sure those reason are real and easy to find. not thin check the box answers".
A person who trusts a false story is worse off than one with no story, so look for what is wrong and say it plainly. This brief is binding.

{{SHARE}}{{EFFICIENCY}}
## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `{{OUT}}` already exists, with `work\` in it. Write straight into it.
**Never run any existence check, listing, glob or recursive search against it or any other directory.** A shell wildcard is a glob.

**EXACT-PATH LAW:** every path you may read is named in this brief. Open each by that exact path. The records name other files of this campaign: do not open those.
State in your final message that you ran no listing and no glob. Never open any session or agent transcript, `.output` file or compaction summary path, even if your context names one.

**If your context is compacted:** first re-read this brief whole by its exact path, then your own files, `{{OUT}}\G{{FIRST}}.json`, `{{OUT}}\E{{FIRST}}.json` and so on, then go on with the first
part that lacks one: a part with a G file and no E file has its records file read again. Nothing else may be used to rebuild. Say in your final message that it happened.

## GOVERNANCE

- SP is `{{SP}}`. It is read-only for you. Every file you write goes under `{{OUT}}`. Never run git, never write a receipt, never touch any registry.
- Run Python with `python -B`, with `PYTHONDONTWRITEBYTECODE=1` and `PYTHONUTF8=1` set, from script files or the commands named here, never as inline code. No network.

## PINNED INPUTS

These are the sha256 digests of the files as this brief was built.

{{PINS}}

The word lookup: `python -B SP\Luke\review\word_lookup.py {{WORDS}}` with `verse 5:12` (every word of a verse, both editions), `word G3014` (every verse of Luke where a word stands) or `rules` (run `rules` once, first).

## WHO IS WHO

The writers are runs of the Opus model that divided the book. The Sonnet blind reader and the Fable blind reader each read the whole book without sight of the other's work, in sittings (S1 to S3, and J for the two joins between them; F1 to F3).
Each saved its first divisions, packet by packet, before it was shown our rows and before it was shown the book plan (measured from the times in the runs' own records; `Q_sources.md` gives them). One judge, a fresh run of the same Fable model, ruled on
21:20 and 21:34 and on nothing else. Three confirm readers, Sonnet models, checked the changed rows after the first fix round. They had read the book plan first, and were asked at a list of places whether the thought turns there before they saw the rows of that part.
Two more checked wording about SBLGNT's signs after the second round, and one checked 3:23-38 again after one last corrected sentence. The coordinating session, Opus, ran the work and wrote the stories. No one has ruled above the readers on any other place: what is
sent on goes to a Fable review at the end of the campaign.

## THE CHECK

**First** read `SP\Luke\book_strategy_Luke.md` sections 3 and 5 to 7 (the plan's rules; a decision may rest on one), then `Q_marks.md`, the table of every first mark, then `Q_sources.md`: the packets with where each one ended, when each first list was saved, and the first lists as the readers saved them.

**Then work through your {{N_PARTS}} parts, {{FIRST}} to {{LAST}}, in order. Each part has two steps, and their order is checked from the record.** Open the files themselves, never a filtered or shortened copy. What your tools showed you is
measured, and a part-read is sent back. If a tool cuts a file short, read the rest by line range first.

**Step 1. Are the reasons real?** Read `Q{{FIRST}}_reasons.md` whole, and do not open its records file yet. For each passage look at the verses in RP, SBLGNT and the WEB: what happens at each edge? Then grade the passage's own reasons against the text:
- **real**: they could only be about this passage. They name the words or the event at the actual edge, name the best rival by verse, give its best argument and say what defeats it. If the confidence is not high, they say what the doubt is.
- **thin**: nothing false, but one of those is missing, or the reason could be pasted onto another passage. "No shared word" alone is thin.
- **false**: a statement the reason rests on is not true of the text.
Save `{{OUT}}\G{{FIRST}}.json` before you go on, and do not change it afterwards.

**Step 2. Is the record true?** Only now read `Q{{FIRST}}_records.md` whole. For each passage it gives what each reader, judge and confirm reader wrote, the changes asked for, then the filed entry, then the story. (A script has checked that every reader's and judge's
own words in the record file are word for word those in their own files. You check what the entry and the story make of them.)
1. **The entry.** Is every reason it was listed true? Is anything that bears on the decision left out: an objection, a rival, a question sent on, a change? Is the ruling's reason a reason, true of the text, and did the named people decide it? Is the escalation true? Does "Still open" name everything the records leave open, and nothing that is settled?
2. **The story.** Take it one statement at a time. Who said it, where, and did they say that? "Close" and "very close" are different words in the records. Is the other side's case given at its real strength? Does it say what truly decided it?
   A story about where to divide says what was at stake, who argued what, the other side's best case, what decided it and what is still open. A story about wording only says what was wrong and that the boundary was kept. If something a later reader would need is missing, the verdict is `incomplete`.
3. **Every statement about the text** in the entry or the story (this word stands there, this is the only place, this person speaks first): look it up. When a count or an "only" is claimed, look for every form of the word, in both editions.
4. **Absence needs a search.** When a story says that only one reader said a thing, that nobody asked, or that there was no objection, look through every line of that passage's records and `Q_marks.md` before you accept it. Do the same before you write such a claim yourself.
5. **Five things earlier records of this kind got wrong.** Hold every entry and story to them.
   - *Who did what.* That a reader asked for something, or only remarked on it, are two things. So are "drew a break", "listed it as unsure" and "called it close".
   - *Order and time.* "Before seeing ours" or "at first" stands only where `Q_sources.md` or the table of first marks shows it. A verdict given after reading our reasons is not a first mark.
   - *Causes nobody gave.* "Because", "so" and "that is why" need a record that gives that cause.
   - *Open doubts.* "Still open" names a place when the confidence is held down for it or a question about it was sent on. If a reader first called an edge unsure and later kept it, the entry or its story says so. "Nothing was left open" stands only where neither applies.
   - *Numbers.* Count again: readers, breaks, verses, occurrences.

Do not ask for a change of taste in the writing. Do not pass a statement you think is wrong because it is small. The passages with no entry ({{SAMPLE}}) are a fixed-rule tenth of the ones that were not hard: they have step 1 only.
Then save `{{OUT}}\E{{FIRST}}.json`, and only then open the next part.
{{LAST_STEP}}
## LUKE'S FACTS YOU NEED

1. RP (Robinson-Pierpont) is the primary Greek witness. SBLGNT is the second and must be disclosed where the two differ and it bears on an edge. Verse numbers follow the World English Bible. A sign in SBLGNT marks a place where editions vary, not a difference by itself.
2. No edition here prints words at 17:36, so it is not a verse of the book. SBLGNT does not print 23:17.
3. **Words SBLGNT puts in square brackets or between signs** (22:19-20, 22:43-44, 23:34, 24:40, 24:51-52): how to grade a row whose case rests on them was the owner's question. Lowell answered it on 2026-12-21: such passages are graded on the evidence for their breaks, with a note (fable_end_review/OWNER_ANSWERS.v1.json). No seam rests on those words. The textual standing of a
   passage is never a reason for an edge, a grade or a confidence. The record settles no disputed doctrine and takes no side in one; a sentence that does is a finding.
4. Low confidence, honestly held, is not a fault. A difference between your own cut and the passage is not a fault either; if the text plainly supports other edges, say so under `boundary_wrong`.
5. "UNAVAILABLE" under what would change a decision means that nobody said. That is an honest answer, not a fault.
6. Where a passage was divided or renumbered after the readers read it, the number given in a reader's record is the old one: 21:29-36 was M8-Luke-123, and is now M8-Luke-123 (21:29-33) and M8-Luke-149 (21:34-36). So the numbers do not follow the order of the text there.

## THE FILES YOU WRITE

`{{OUT}}\G{{FIRST}}.json` to `{{OUT}}\G{{LAST}}.json`, one entry for each passage of the part, in its order:

```
{"part": {{FIRST_N}}, "reviewer_model": "{{MODEL}}", "grades": [{"decision_id": "M8-Luke-001", "grade": "real", "why": "<which words at which edge, which rival, what defeats it; at least a full sentence>", "seam_words": ["<words at the edge you judged by, exactly as printed>"], "finding": null}]}
```

`{{OUT}}\E{{FIRST}}.json` to `{{OUT}}\E{{LAST}}.json`, one `records` entry for each passage that has an entry, and every fault as a finding:

```
{"part": {{FIRST_N}}, "reviewer_model": "{{MODEL}}",
 "records": [{"decision_id": "M8-Luke-001", "entry": "true", "story": "false", "statements_checked": 9, "findings": ["{{LANE}}-01"], "note": "<what you looked up>"}],
 "findings": [{"id": "{{LANE}}-01", "decision_id": "M8-Luke-001", "where": "story", "kind": "false", "text": "<the exact words at fault; for something missing, the sentence it belongs beside>", "record": "<whose words or which verse shows it, quoted>", "why": "...",
               "fixes": [{"old": "<the exact words as they stand>", "new": "<the words you would put there>"}]}],
 "row_statements_false": [{"decision_id": "M8-Luke-001", "text": "<exact words of the reasons file>", "why": "...", "verse": "Luke.C.V"}], "boundary_wrong": [{"decision_id": "M8-Luke-001", "verse": "Luke.C.V", "why": "...", "proposed": ["Luke.C.V-Luke.C.V"]}]}
```

- `entry` and `story` are `true`, `false` or `incomplete`; `true` only if it has no finding. `where` is `reasons`, `listed_because`, `escalation`, `ruling/reason`, `ruling/by`, `ruling/decision`, `before_after`, `outcome`, `still_open`, `would_change_it` or `story`. `kind` is `false`, `missing` or `thin`. Number the findings on from part to part.
- A grade of `thin` or `false` needs a finding too, written into that part's E file with `where` `reasons`; put its id in the grade's `finding` (choose the next free number when you grade). Its `fixes` give the words that should stand in the record's reason (`ruling/reason`), because the passages themselves are closed: `old` is then empty.
- The ids above show the form only; empty lists stay as `[]`.
- `old` must stand word for word in the entry or the story. In your notes write a verse as chapter, colon, verse.
{{LAST_FILE}}
## FINISH

Run `python -B SP\Luke\review\assemble_record_check.py --todo {{TODO}} --packet {{PACKET}} --dir {{OUT}} --attempt {{ATTEMPT}} --out {{OUT}}\record_check_{{LANE}}.json` as one line, with SP written out in full. It checks that every passage has one answer, that each
quoted text stands where you say, and writes the file. If it refuses, correct the file it names and run it again. Do not write or edit `record_check_{{LANE}}.json` by hand.

A fail is a useful answer: do not soften it. Budget: about {{CALLS}} tool calls. If you run short, say where you stopped: a part-check is reported as a part-check.

## YOUR FINAL MESSAGE

JSON only: `{"attempt_id": "{{ATTEMPT}}", "decisions": 0, "grades": {"real": 0, "thin": 0, "false": 0}, "entries_not_true": ["..."], "stories_not_true": ["..."], "findings": 0, "words_not_true": [0], "page_faults": 0, "missing_from_the_list": ["..."], "row_statements_false": 0, "boundary_wrong": ["..."], "word_lookups": 0, "record_check_sha256": "...", "context_compacted": 0,
"unresolved_uncertainty": [{"what": "...", "why_it_matters": "..."}], "not_checked": ["..."], "e19_selfreport": "ran no listing, no glob, no recursive search; read only the exact paths named"}`.
