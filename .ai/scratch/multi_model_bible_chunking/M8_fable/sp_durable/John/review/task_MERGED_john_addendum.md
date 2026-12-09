

**John duties (added for this book's first merged pair; they add to the brief above and remove nothing from it).**

**J1. Close-gate item 1, the LF-support sample (key `item_1_lf_sample` in `final_check.json`).** The sample file
`John\close\lf_support_sample.v1.json` holds the frame (every row an LF primary final marked `support`) and the sample (every
5th of the id-sorted frame). Run `campaign\close_kit\build_lf_support_sample.py --book John --check` from SP and record what it
prints. Then audit each sampled row on the corpus bytes with an adversarial lens: does the boundary the row draws hold against
the witnesses, and does the support the reading lens gave it survive? Record `{sample_sha256, corpus_sha256, frame_size,
sample_size, rows: [{row_id, defect: true|false, severity, defect_class, lf_attributable: true|false, finding, byte_evidence}],
defects, lf_attributable_defects, digits}`. `digits` is one sentence of the form "d of n sampled LF-supported rows defective, k
LF-attributable", with its object named.

**J2. Close-gate item 14, the repair bytes (key `item_14_repair_bytes` in `final_check.json`).** The orchestrator made the last
repair, FIXUP-7, under OW-40 rule 3, and struck the final rows from it; you did not make either. By script, (a) compare
`John\fixup\draft_rows_fixup6_applied.jsonl` with `John\fixup\draft_rows_fixup7_applied.jsonl` and list every row and field
whose bytes differ; for each, find the entry in the FIXUP-7 manifest's `changes` that states it and say whether the after bytes
are exactly what that entry states; say whether any byte differs that no entry states, and whether any entry's change is
missing. (b) Compare `draft_rows_fixup7_applied.jsonl` with `rows_v1_final.jsonl`: does every difference fall in a field the
final manifest's `change_rule` names, with the value it names? Record `{fixup6_sha256, fixup7_sha256, final_sha256,
per_change: [{row_id, field, manifest_entry, matches: true|false, evidence}], unstated_changes, missing_changes,
final_vs_fixup7: {fields_differing, outside_change_rule}, verdict: "match"|"mismatch"}`.

**J3. Close-gate item 25, the repaired rows (key `item_25_repaired_rows` in `final_check.json`).** For each row in
{{ITEM25_ROWS}}, give your verdict on the corpus bytes: `{row_id, changed: true|false, verdict: "sound"|"defect", severity,
finding, byte_evidence}`. For a changed row, test the change itself: is the new text the row's own, true to the witness, and
consistent with its neighbours' boundaries? For a neighbour, test the seam it shares with the changed row. Record also
`rows_reviewed` and `defects`. Any high or medium defect is also a residual above. Two blind lanes reading these rows is what
makes the repair bytes meet the floor of section 19; the confirming lane that read them before you did is a third reader, not
one of yours.

**J4. In the close-gate assessment**, items {{DUE_ITEMS}} are entered `met: false` with type `DUE_AT_CLOSE_ACT`: the
orchestrator fills items 1, 14 and 25 into the close-evidence file from your J1-J3 keys after both lanes land, and items 16,
18 and 19 at the close act (the book-close status update, the playbook and learning-log entries, and the quality-over-budget
statement are written then). Your `evidence` for each says where your finding is, or, for 16, 18 and 19, what you checked
exists now. If J1, J2 or J3 finds the item NOT met, say so in `evidence` and in `final_message.md`; never write it as met.
