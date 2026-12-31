**Your role.** You are the ONE blind confirm lane for a late factual correction (OW-40). You wrote none of the rows and none
of the correction. Try to refute it from the bytes.

**What is corrected.** The rows quote Scripture many times, and in 28 places a row says that the Old Testament text behind a
quotation or image is not staged. Hebrew texts are staged in this campaign for other books, so the bare statement is false
wherever the quoted source is one of them. The orchestrator changed each such sentence to say that the text is not staged
**for this book**, and changed nothing else. `Rom/review/byte_fix/OT_SOURCE_fix.json` is the record: the ground, the measured
inventory, and for each part the file before, the file after and every old and new sentence. It is a candidate: the book is
unchanged until you answer.

**Check, in this order.** Write what is finished to `work\progress.json` after each one.
1. **Only the recorded sentences changed.** By your own script, for W1 to W8: the after file differs from the before file only
   in the recorded sentences; each old sentence stood exactly once in its field; every other row, key, key order and byte is
   the same. The record's digests are right, and the nine parts of `reviewed_book_composition.v1.json` are its before files.
2. **Each new sentence is TRUE.** "Staged for this book" means: named in the input tables of the writer briefs, or staged under
   the Romans directory or the lexical receipt for Romans. Read the nine writer briefs' input tables, `rom_stage_report.json`,
   `TOOLKIT.md` lines 60 to 80 and the two staging receipts. Is any Old Testament text, Hebrew or Greek, staged for this book? If one is, the new sentences are false and
   the verdict is REFUTED.
3. **The old sentences were worth changing.** For at least six of the changed rows, name the source that the row or the verse
   itself points to, find its wording in a pinned Hebrew file, and say what you found. Say how many you could not settle.
   This shows whether the ground is true; it adds nothing to the rows.
4. **Each new sentence reads right in its place.** Read the whole field of all 25 rows. Is any sentence broken, or at odds
   with another sentence of the same row?
5. **Does the same false statement stand anywhere else?** Search EVERY field of all 86 rows, with your own patterns and not
   the record's, for any statement in any wording that a text, a tool, a layer or a source is missing, not staged, not held or
   not checkable. List each one, say whether it is true now, and on what evidence. Include the sentences that no reception
   source is staged and those on the writers' morphology layer.
6. **Nothing else moved.** On your own copies run the part validator (`--part <P> --attempt rom_writer_<P>_a1`) on each after
   file; join the nine parts in part order, compare with `joined_sha256_after`, and run `check_tiling.py` with
   `--range Rom.1.1-Rom.16.24` and `run_validator_suite.py`.

A wording preference is not a defect: list it under `for_the_end_review`.

**Deliverable, in OUT:** `confirm_tf5.json`: `attempt_id`, `execution_id`, `model`, `inputs_verified`; `parts` (one entry for
each of W1 to W8: verdict, digests, `only_recorded_changes`, validator result); `changes` (28 entries: `row_id`, `field`,
`exact`, `true`, `reads_right`, `evidence`); `sources_found` (check 3); `other_missing_source_statements` (check 5: `row_id`,
`field`, `text`, `true_now`, `evidence`); `whole_book` (`sha256`, `tiling`, `suite`); `defects`, each with `id`, `row_id`, `what`,
`evidence`, `severity` (blocking or minor) and `exact_correction`, or `[]`; `for_the_end_review`; `what_i_did_not_check`.

Your `verdict` is `CONFIRMED` or `REFUTED`.
