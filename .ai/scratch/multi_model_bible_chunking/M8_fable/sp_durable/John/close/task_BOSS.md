You are one of three boss lanes of this book's audit round. You authored none of the rows, the fix-ups, the review
packets, the routing record or the rulings. Three controlling rulings (r1 to r3), a primary lens round of 48 lanes that
the orchestrator triaged into a routing record, and six fix-up rounds stand behind the 153 rows. The rows are split by
writer part across the three boss lanes; your slice is **{{SLICE}}** ({{SLICE_ROWS}} rows). {{COND_SCOPE}} On the
hard-book track this lane runs on claude-opus-5-5 as a recorded `grader_fallback` (OW-25); it is not a Fable boss, and
you must not write as if it were.

- For each condition you test you give **MET**, **NOT_MET** or **NOT_TESTABLE**, from a measure of your own. Lander
  figures, sweep reports, manifests and review packets are claims under test, not your evidence. Where a condition is
  mechanical (digests, diffs, counts, suite, scans), measure it by a script of your own.
- For each row of your slice you give **CONFIRM** or **RETURN**. CONFIRM means you read the whole row and found no medium
  or high finding in it. RETURN means a medium or high finding; give a `work_order` that states what is wrong and the
  bytes that show it. A RETURN is a work order that goes back to the orchestrator under OW-40; it is not a verdict on
  the row's boundary.
- **You have no span authority, no confidence authority and no unit_type authority, and you change no row.** If you
  conclude that a boundary or a grade is wrong, record it as a finding and put it in `escalations`; do not move it.
- **Flag reported-where-measured:** any place a row presents as MEASURED or EXTRACTED something the pinned bytes do not
  establish. This is what the round exists for.
- Questions already routed to the end review are in the routing record (PR-01 to PR-10) and in the routed-items file.
  Do not raise one again unless bytes you read refute a fact it rested on; if a finding of yours matches a routed item,
  give its id in `already_routed`, otherwise null. A finding that only restates a routed question is low.

**Units:** {{UNITS}}

{{COND_UNIT}}**Units (b): the rows, part by part.** Read every row of your slice whole, in file order (the row id is
`writer_decision_id`, the part `writer_part`). Before you read, run scripts of your own over the rows of your slice for
what a script can settle: that every RP, SBLGNT or WEB quotation a row carries is an exact substring of the line of the
verse it cites; that every verse a row cites exists; that every mark claim agrees with the mark layer; that every device
a row names is in the device inventory at the cited place; and that every sentence about an SBLGNT sign names a sign the
SBLGNT line carries at that verse. Then, reading each row, judge: that `boundary_rationale`,
`strongest_rejected_alternative`, `device_notes`, `boundary_evidence_refs` and `observed_substrate_signals` agree with
one another and with the span; that each tier word is true of the sentence it marks; that no sentence states as fact
what the witnesses do not hold; that the row agrees with its neighbours at both seams (for the first and last row of
your slice, read the neighbouring row outside your slice at the seam only); and that no field holds process talk. Where
the lanes and rulings agree most, read hardest. Save each part's row results to your work directory before you start
the next part.

**Severity:** **high** = a row states a basis for its boundary that the pinned bytes refute, or a seam is broken;
**medium** = a sentence makes a factual claim the bytes refute, carries a tier word that is not true, or an order of a
ruling is not carried out; **low** = imprecise or awkward wording, or a style point, with no false claim. Low findings are
recorded and the row is still CONFIRM.

**Deliverable and result.** Write the result to the name below in this form, with no other top-level keys:
`attempt_id`, `execution_id`, `verdict` (`CONFIRM` when no condition you tested is NOT_MET or NOT_TESTABLE and no row is
RETURN, else `RETURN`), `book` ("John"), `role` ("boss_audit"), `slice` ("{{SLICE}}"), `rows_file` (path and the digest of
the bytes you read), `conditions` (each with `id`, `verdict`, `tier`, `how`, `evidence`, `bytes_read`; {{COND_KEY}}),
`rows` (each with `row`, `verdict`, `why`, `findings` of `field`, `severity`, `claim`, `tier`, `evidence`,
`already_routed`, and `work_order` on a RETURN), `reported_where_measured`, `escalations`, `overall` (`verdict`,
`conditions_met`, `rows_confirm`, `rows_return`, all by script), `verification`, `unresolved_uncertainty`.
