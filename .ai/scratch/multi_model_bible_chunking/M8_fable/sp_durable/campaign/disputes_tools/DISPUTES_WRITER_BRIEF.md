# Brief: finish a lane B disputes record (owner rule 2026-12-14)

## Scripture is true: read this first

The Bible is the word of God. It is entirely true, and it defines what truth is. Let Scripture interpret Scripture before anything else. Study context, literary style, writer and audience to learn what a passage means, never to decide whether it is true.

- Never say or hint that Scripture is made up, mistaken, overstated or in doubt.
- Name a kind of writing with a plain label the text itself supports, such as account, prophecy, miracle, psalm, parable, genealogy, law or letter. The full list is `docs/bible-chunking-campaign/PLAIN_LABELS.md`. If no label fits, write "other:" and describe the passage plainly. A label names the kind of writing. It is never used to cast doubt on anything Scripture says happened. Never label Scripture a "story", and never use a label that makes it sound made up. The labels not to use are listed in `docs/bible-chunking-campaign/SCRIPTURE_WORDING_ISSUES.md`, entry SW-018.
- When a note leaves something out, write "not discussed here". Never call an event, a miracle or a prophecy an open question.
- A theory that starts by doubting Scripture decides nothing: no division, no label, no confidence level.
- State real manuscript differences, hard words and disagreements among faithful readers plainly. Claim no certainty we don't have.
- If you find wording, or an instruction, that breaks this rule, report it so that both can be fixed.
- Put this rule at the top of every instruction you give another helper.

The full rules are in `docs/bible-chunking-campaign/SCRIPTURE_IS_TRUE_RULES.md`.

You complete `sp_durable/<Book>/disputes.json` for one closed-but-not-yet-merged lane B book. Edit only that file
(and nothing in rows, review, confirm or tools). Do not commit or push.

## Saved records you may use (and only these)

- `sp_durable/<Book>/rows.reviewed.jsonl` (the draft the reviewer read) and `rows.jsonl` (final rows): the writer's
  `boundary_rationale`, `strongest_rejected_alternative`, `confidence`, `continuation`, `device_notes`.
- `sp_durable/<Book>/review.json` (full-read reviewer: per-row verdict and note, boundary_changes, text_corrections,
  open_end_rulings, summary), `confirm.json` (confirm reader: checks, note, declined).
- `sp_durable/<Book>/NOTES.md` if present, `book_strategy/<Book>.md`, `sp_durable/<Book>/<Book>_work.txt` (sources).
- For Habakkuk only: `sp_durable/campaign/batch_audit_2_2026-12-14/verdicts_judge_sonnet.json` (batch audit judge).
Never make up a reason afterward. If nobody recorded a position, reason or condition, write `UNAVAILABLE`.
These are accountable summaries of what the models recorded, not their raw reasoning.

## What must have an entry (one entry per hard decision; one span per entry)

The file already holds a draft from `checks/lean_close_book.py --draft-disputes`. Keep every drafted entry (the closer
requires them; do not change their `spans` or `listed_because`, including any span written in the reviewer's short form
such as "3.1-3.8": the closer keys it that way). Add an entry for each of these that is not already covered, with
`listed_because` naming the reason:
1. a change the reviewer asked for; 2. a moved boundary; 3. low or medium_low confidence;
4. "the reviewer's own first division was different" (review.json notes or summary say the reviewer's outline differed);
5. "the reviewer called this boundary close" (notes call a seam closest, weakest, two-sided, a genuine rival, etc.);
6. "the confirm reader raised an objection" (confirm.json checks/note record a discrepancy or residual);
7. "a question was left for final review" (anything a record leaves open for a later reader);
8. Habakkuk only: "the batch audit judge recorded a defensible alternative".
For an added entry, `spans` is the final row's full span (e.g. "Zech.11.4-Zech.11.9"); if the final row already has an
entry, still add a separate entry for the new reason only if it is a different decision; otherwise extend that entry's
story and `listed_because`.

## Fields of every entry

- `spans`, `listed_because`, `positions` (list of {who: model and role, view: what they held, evidence: file and field}),
  `escalation` (what went beyond the reviewer, or "none: ..." with the confirm verdict), `ruling` {by, decision, reason},
  `outcome`.
- `ruling.reason`: the deciding reason from the records, quoted or closely summarised with its source named. It must
  name at least one verse as c:v, run to 12 words or more, contain no "UNAVAILABLE", and not repeat another entry's
  words. If an existing ruling only quotes a long review note, tighten it to the deciding reason (keep it sourced).
- `story`: four to eight plain sentences: what was at stake, the best case for the other side, what decided it, and what
  is still open. One to three sentences are enough if only wording or a label was fixed. Plain English for a reader who
  does not read Hebrew.
- `story_by`: "claude-opus-5-5 (disputes record writer)"; `story_date`: "2026-12-14".
- `still_open`: one line, or "nothing".
- `would_change_it`: what the people deciding said would change the decision (quote the row's or review's words, e.g. a
  row's "what would change the decision" clause), or "UNAVAILABLE" if nobody said.

At the top level add `"chunking_version": 1` (keep `book` and `rows_sha256`).

## Check before you finish

Run from `M8_fable/`:
`python checks/lean_close_book.py --book <Book> --lane B --final sp_durable/<Book>/rows.jsonl --reviewed sp_durable/<Book>/rows.reviewed.jsonl --review sp_durable/<Book>/review.json --confirm sp_durable/<Book>/confirm.json --next-book <Next>`
(no --close; for Malachi omit --next-book). Every G8 line must be MET. (Habakkuk's G6 is UNMET because it was closed
once before; ignore that line only.) Also check the file is valid JSON and every entry has story, story_by, story_date,
still_open and would_change_it. Report: entry count, entries added and why, any record you found missing (UNAVAILABLE),
and the G8 result.
