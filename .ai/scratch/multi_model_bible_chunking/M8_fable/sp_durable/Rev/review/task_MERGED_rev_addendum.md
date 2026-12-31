
## Items this book adds

**J0 (models, OW-44).** The pair is lane A on {{LANE_A_MODEL}} and lane B on {{LANE_B_MODEL}}, blind to each other; a Fable boss rules on
their reconciliation. Name your own model in `final_check.json` and `lane_meta.json` exactly as your brief's LANE-MODEL line gives it. Do
not read, ask for or infer the other lane's work.
Three sentences of the task above do not apply to this book, because OW-42 superseded OW-25 for Revelation and OW-44 point 1 set this
pair: under "What this pass is not", the sentence that the model is the recorded fallback; under Verdict 2, the sentence that `model` is
the carrier's `declared_fallback_model`; and the sentence that `grader_role` is `grader_fallback (OW-25)`. In their place: `model` is the
id on your LANE-MODEL line, ONLY if that is the model you are in fact running as. If you know you are a different model, or cannot tell,
write what you know, say so in `limits`, and treat it as the task's last hard stop, with the LANE-MODEL value in the place of the
carrier's. `grader_role` is `blind merged-close lane, one of a Fable and Opus pair (OW-44 point 1)`. Record no fallback and no
downgrade for yourself: none is in force for this pair.

**J1 (gate item 1), the support sample.** `close\support_sample.v1.json` names every fifth row that both first lenses (L1 and L1F) read and
left without a defect. For each sampled row, re-derive both edges from the witness files and say whether the row's stated evidence
supports them. Record the rows, the finding on each, and the sha256 of the corpus you read.

**J2 (gate items 14 and 25), the repaired rows.** The rows are {{ITEM25_ROWS}}: the rows the fix-up rounds of W3 and W5 rebuilt and the rows
the late changes touched. Read each whole, with the row before it and the row after it. Say whether the repair did what its ruling
ordered, whether the new text is true, and whether a neighbour now disagrees with it.

**J3 (gate items {{DUE_ITEMS}}).** These fall due at the close act. Say for each what the files you may read already show, and what only the
orchestrator can supply. Do not grade an item MET on a promise.

**J4 (routed items).** An item in `fable_end_review\routed_items.v1.jsonl` is a question for the campaign-end review, not a hold. Report one
only if it states a factual byte error that still stands in the corpus.
