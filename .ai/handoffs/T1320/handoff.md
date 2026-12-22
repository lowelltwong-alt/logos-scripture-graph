# Task Handoff

## Task

- task_id: T1320
- title: Original-language anchor-and-verify pilot (six passages)
- phase: phase_4
- status: complete_pending_merge

## Agent

- agent_name: claude
- mode: build
- stage: final
- updated_at: 2026-12-22T17:10:09+00:00
- handoff_id: 79634b0552dfd18a

## Files read

- OSHB, SBLGNT and UXLC canonical source views; M8 greek_substrate RP CSVs; WEB USFM zip; M8 book_chunks for Gen, Ps, Dan, Joel, Rom, Phlm (read only); M8 reviews/Gen; .ai/handoffs/T544 Psalms crosswalk (design reference); SBLGNT raw zip apparatus for Romans.
- No M9 file was read.

## Files changed

- data/candidate/original_language_evidence/pilots/T1320_anchor_and_verify/ (tools, anchors, crosswalks, lifts, triage, correspondence, fixtures, calibration, PILOT_REPORT.md, manifest.yaml, build_receipt.json, validation_report.json)
- .ai/tasks/T1320.task.yaml, .ai/handoffs/T1320/handoff.md, .ai/control/handoff_ledger.jsonl, .ai/control/roadmap_events.jsonl

## Decisions made

- WEB-to-MT crosswalk built from OSHB's KJV-versification notes; the count rule is kept as an independent check (agrees on 4,419 of 4,424 verses; Ps 13 is the count rule's error).
- Triage flags numbering only at zone edges.
- Calibration compares M8 with both blind readers and reports reader-to-reader agreement.
- BSB and Reina-Valera 1909 not used: they wait on the owner's per-file yes (OW-31) and allowed-use decision.

## Validation run

- command: python -I tools/build_pilot.py --check; python -I tools/build_correspondence.py --check; python -I tools/validate_pilot.py; python scripts/validate_task_scope.py --task-id T1320
- result: GREEN; 13/13 planted failures caught
- failures: validate_all.py members that also fail on unchanged main (see PR)

## Known risks

- Calibration sample is six passages; readers are the same model family as M8 and know famous passages from training.
- SBLGNT digital Romans lacks the doxology; print edition not checked.
- The note-honouring check shares its source with the builder.

## Open questions

- Owner: relative calibration threshold; review of 3 unsupported seams and 14 re-examine chunks, or full lift; printed SBLGNT Rom 16; BSB and RV1909 yes.

## Next agent instruction

If the owner approves the full lift: extend WINDOWS in build_pilot.py book by book (closed books only), fix the brief generator to state the '!nn' address format, and add a Hebrew/Greek review lane for re-examine seams. Do not edit book_chunks.
