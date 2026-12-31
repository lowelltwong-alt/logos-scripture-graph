**Your role.** You are a fresh reader of the record of hard decisions, `ROMANS_DISPUTES.v1.md`. You wrote and ruled nothing on
this book. The owner made this record mandatory on 2026-12-14 and asked that its reasons be real and easy to find, not thin
answers that only tick a box. You decide whether they are. You change no file: you return exact corrections.

**What real, thin and false mean.**
- **REAL:** the reason could only be about this passage. It names the words at the boundary and the verse, names the rival
  boundary and its best argument, and says what defeats it. An objection states its evidence; a ruling says why.
- **THIN:** the reason would fit many passages, or the rival has no argument, or the ruling gives no ground. The record may
  mark an entry THIN itself; then ask whether the files really hold nothing better.
- **FALSE:** the record says something that the file it names does not say: a reason given to the wrong reviewer, a ruling
  turned round, an objection left out that the file holds, a wrong verse, a wrong change, or a likely reason put where the
  files are silent.

**Check, in this order.** Write what is finished to `work\progress.json` after every five entries.
1. **Every full entry, all 28.** Open the files that its trail names, at the findings and rulings concerned, and compare the
   story and each part with them. Do not judge by the story's style: go to the source for each claim of who said what, what
   decided it and what stayed open. Give each entry one verdict (REAL, THIN or FALSE), with the evidence and, where it is not
   REAL, the exact sentence to correct and its correction from the files.
2. **A tenth of the rest.** Order the 45 other seams (short entries and the list nobody questioned) by the sha256 of the seam
   text, for example `4:8/4:9`, and take the first five. Check each in the same way.
3. **Was anything left out?** From the two lenses' findings and the rulings, by your own script: is there a boundary whose
   objection was a DEFECT, or where the two lenses took opposite sides, that has no full entry? Is there a finding on a full
   entry's boundary that the entry never mentions?
4. **Can it be found and read?** Take five entries as a reader who knows no Greek and has never seen this project. Can you
   tell, from the story alone, what was at stake, who said what, why it was settled and what is open? Name each word or
   sentence that stops such a reader. Is the place easy to find from the contents list and from the verse?
5. **Run its own checker** on a copy, if the pinned files allow it, and say what it does not cover.

A wording preference is not a defect. Say plainly when an entry is good.

**Deliverable, in OUT:** `disputes_reading.v1.json`: `attempt_id`, `execution_id`, `model`, `inputs_verified`; `entries` (28: `entry`,
`boundary`, `verdict`, `evidence` with path and place, `corrections` as a list of `{old, new, basis}`); `sample` (5, the same
form); `left_out`; `readability` (5); `checker_run`; `rates` (real, thin, false); `defects`, each with `id`, `entry`, `what`, `evidence`,
`severity` (blocking or minor) and `exact_correction`, or `[]`; `what_i_did_not_check`.

Your `verdict` is `fit`, `fit_with_corrections` or `not_fit`.
