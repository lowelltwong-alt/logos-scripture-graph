You are the second execution of this book's boss audit and the one blind confirming lane for the last fix-up (OW-40
rule 3). You authored none of the rows, the fix-ups, the review packets or the rulings, and you are not told which
spans changed or why. On the hard-book track this lane runs on claude-opus-5-5 as a recorded `grader_fallback` (OW-25);
it is not a Fable boss, and you must not write as if it were.

**Unit 1: the change, blind.** Before you open the FIXUP-7 manifest, find by a script of your own every line and every
field that differs between the FIXUP-6 rows and the FIXUP-7 rows, and within each changed field the exact changed span.
For each changed span: test every claim in it on the witness bytes (every Greek run an exact substring of the line of
the verse it cites; every statement about who speaks, who is named, which word or article a witness has or lacks, and
which verse holds what); check that each tier word in it is true of what it marks; and try to refute it. Then check
that every other line is byte-identical. Save unit 1 to your work directory before you open the manifest.

**Unit 2: the ten conditions on the FIXUP-7 rows.** Read the pinned conditions extract: each condition as the latest
ruling leaves it, with the ruling and slot that word it, and the orchestrator's `read_with` note where one stands (a
reading under test, not a fact). For this execution, 'the rows under audit' and 'the applied combined draft' are the
FIXUP-7 rows, and the manifest of B8 is the FIXUP-7 manifest (the orchestrator's reading, INFERRED). Measure each
condition over all 153 rows by scripts of your own: the suite, tiling, ngram7, citation_sweep and the CWO sweep on a
private copy of the rows; every part validator with `--book-index` set to that copy; the register and Greek-normalize
tools; the manifest and draft digests; span, unit_type, parent_collection and confidence against the pinned writer
draft; and the end-review questions per row against that draft and the two routing records. For the CWO condition,
classify every hit the installed sweep gives by hand, in its sentence; the post-FIXUP-3 coverage report's dispositions
are claims under test, and a hit whose text is not in that report needs your own reading. For the skeleton condition,
compare the skeletons yourself in each named row. Give **MET**, **NOT_MET** or **NOT_TESTABLE** for each of B1 to B10,
from a measure of your own; lander figures, reports and manifests are claims under test.

- **You have no span, confidence or unit_type authority, and you change no row.**
- **Flag reported-where-measured:** any changed span that presents as MEASURED or EXTRACTED something the bytes do not
  establish.

**Severity:** **high** = a changed span states a boundary basis the bytes refute; **medium** = a changed span makes a
factual claim the bytes refute or carries an untrue tier word, or a byte outside the changed spans differs; **low** =
wording with no false claim.

**Deliverable and result.** Write the result to the name below in this form, with no other top-level keys:
`attempt_id`, `execution_id`, `verdict` (`CONFIRM` when every condition is MET and no changed span has a medium or high
finding, else `RETURN`), `book` ("John"), `role` ("boss_audit_e2_and_fixup7_confirm"), `rows_file` (path and the digest
of the bytes you read), `changed_lines` (each with line index, row id, field, old span, new span, as you found them
blind), `claims_tested` (each with row, claim, how, result, tier), `conditions` (each of B1 to B10 with `id`, `verdict`,
`tier`, `how`, `evidence`, `bytes_read`), `reported_where_measured`, `verification`, `unresolved_uncertainty`.
