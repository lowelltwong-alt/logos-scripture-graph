AFTER-CLOSE SCOPE: the decision record of Romans only. No passage, row, close record or shared file changes.

**Your role.** You are a fresh reader of Romans' record of hard decisions, `Rom/disputes.json`. You wrote and ruled nothing on this book. The
owner made the record mandatory on 2026-12-14: its reasons must be "real and easy to find", "not thin check the box answers". You decide whether they are.
You change no file; you return exact corrections.

**The three grades.**
- **real:** the reason could only be about this passage. It names the verse and the words at the boundary, the rival and its best argument, and what defeats it.
- **thin:** the reason would fit many passages, or the rival has no argument, or the decision gives no ground.
- **false:** the record says something that the files do not say: a view given to the wrong person, a ruling turned round, "nobody asked" where a file shows that someone did, a wrong verse, or a likely reason where the files are silent.

**Read in this order. Save `work\progress.json` after every five entries.**
1. **Every one of the 44 entries.** 28 (with `from_entry`) carry text that an earlier reader checked in another form; check that nothing was lost or
   bent in the new form: who said what, the span list, the decision, the quotations changed to the World English Bible (`quotation_changes`). 16 were written after the close by the session that ran the book. Check those
   sentence by sentence against the writer's row, both reviewers' findings (also those filed under the passage on the other side of the boundary), the rulings and the final row.
2. **A claim that something did not happen** ("no one asked to move it", "no ruling answers it") needs a search of every field of every review, ruling and
   open item, by your own script. One false claim of this kind is a blocking defect.
   The same rule binds you: before you write that no record says something, search the full text of every pinned record, the plan and the closing
   reports, and name the search. The reviewers' findings files are their final reports; the closing messages pinned below are allowed and must be read.
3. **A tenth of the rest.** Of the passages that no entry covers, take the first three by the sha256 of the span text and grade the reason in the final row.
4. **The 24 parsed words** in `greek_disagreements.v1.json`: is each yes or no right for that boundary? Check all nine that stand in a first or last verse, and five others.
5. **Can it be read?** For five of the 16 new stories: name each word or sentence that would stop a reader who knows no Greek and has never seen this project.

A wording preference is not a defect. Say plainly when an entry is good.

**Deliverables, in OUT:** `trail_reading.v1.json`, and `DTR_result.json` with the keys named at the end of this brief. `trail_reading.v1.json` holds `attempt_id`, `execution_id`, `model`, `inputs_verified`, `disputes_sha256`; `grades`: one line for EVERY passage that an entry covers
and for the three of step 3 (`span`, `decision_id`, `grade`, `why` in your own words with the file and place you opened, `corrections` as a list of `{where, old, new, basis}`);
`absence_claims` (each with the search and its result); `parsed_words`; `readability`; `defects` (`id`, `where`, `what`, `evidence`, `severity` blocking or minor, `exact_correction`) or `[]`; `what_i_did_not_check`.

Your `verdict` is `fit`, `fit_with_corrections` or `not_fit`.
