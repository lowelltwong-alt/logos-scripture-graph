**Your role.** You are the ONE blind confirm lane for three small factual corrections (OW-40). You wrote none of the rows and
none of the corrections. Try to refute them from the bytes.

**What is corrected.** A first correction narrowed 28 sentences on Old Testament sources, and its confirm lane then searched
every field of every row for the same kind of statement: that a text, a source or a layer is not staged. It found two more
that are false and one that it could not settle. `Rom/review/byte_fix/OT_SOURCE_fix2.json` records the three changes: W5-003
(the reading behind a sign of SBLGNT at 8:28), W9-001 (parallels to travel plans in other writings) and W9-007 (other
placements of the closing doxology), each with the file before and after. They are candidates: the book is unchanged until you
answer.

**Check, in this order.**
1. **Only the three recorded sentences changed**, by your own script, in W5 and W9: every other byte is the same, and each old
   string stood exactly once in its field. The record's digests are right.
2. **Each old sentence was false, or could not be shown true.** Use the two staging receipts, the writer briefs of W5 and W9 and
   `TOOLKIT.md`. The SBLGNT apparatus itself stays closed to you: the receipt shows whether it is staged.
3. **Each new sentence is true.** For W5-003: was the writer of W5 given the apparatus? For W9-001: do the input tables of W9 hold
   the text of any other New Testament writing? For W9-007: does any of the three texts staged for this book (RP, SBLGNT, WEB) print the doxology
   anywhere but at 14:24-26? Read WEB's footnote at 16:25 too, and say whether the sentence agrees with it.
4. **Each new sentence reads right** in its whole field and contradicts nothing else in its row.
5. **Nothing else moved.** Run the part validator on copies of the two after files; join the nine parts (the record of the first
   correction and `reviewed_book_composition.v1.json` name the others), compare with `joined_sha256_after`, and run
   `check_tiling.py --range Rom.1.1-Rom.16.24` and `run_validator_suite.py`.

A wording preference is not a defect: list it under `for_the_end_review`.

**Deliverable, in OUT:** `confirm_tf6.json`: `attempt_id`, `execution_id`, `model`, `inputs_verified`; `parts` (W5, W9: verdict, digests,
`only_recorded_changes`, validator result); `changes` (3: `row_id`, `field`, `exact`, `old_false_or_unsettled`, `new_true`,
`reads_right`, `evidence`); `whole_book` (`sha256`, `tiling`, `suite`); `defects` (with `exact_correction`) or `[]`;
`for_the_end_review`; `what_i_did_not_check`.

Your `verdict` is `CONFIRMED` or `REFUTED`.
