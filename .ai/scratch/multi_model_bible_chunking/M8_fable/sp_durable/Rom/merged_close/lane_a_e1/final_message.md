# Merged close lane A, Romans: final message

Corpus rows_v1_final.jsonl, sha256 e575a241384a. Model claude-opus-5-5, grader_fallback (OW-25).

**Verdicts**
- Postcheck: fit_to_assemble. Nothing blocking.
- Final check: fit_to_close, on the evidence this lane read.
- Items 20, 21, 22 and 23: each fit to accept, with reservations.

**High or medium residuals:** none. Seven low ones are listed in postcheck.json (wording, scope of a sweep, one omitted disclosure).

**Named question classed close_blocker: NQ-6.** The dry run has 10 of 78 gates unmet. Two wait for this pair of lanes.
Eight are orchestrator work: one pending parameter, the close evidence, and six gates on the end-review packet.

**One thing no gate catches (PF-1).** The close parameters pin an older landed manifest with 181 outputs. A later one
lists 249. If it is not rebuilt and pinned again, the retention manifest and the receipt will leave out 68 outputs, among
them the adjudication, both late confirming lanes and two of the part files behind the corpus.

**Also open**
- Ten notes from the confirming lanes TF5 and TF6 are in no routed item (NQ-13).
- The spend statement is empty in the receipt preview (items 19 and OW-28).
- The transcript audit is owed and not met: 84 attempts, 0 transcripts.
- The campaign-end Fable review is deferred (OW-28). Items 10, 11, 17, 20, 21 and 22 are marked deferred for their Fable arm.
- Items 1, 14, 16, 18, 19 and 25 fall due at the close act.

**Limits**
- I read 51 rows whole and 18 in rationale and rejected rival. The other 17 were tested by script only.
- One reader gave all the verdicts of this lane. Agreement with lane B is one voice.
- I did not open the apparatus, any receipts file or any transcript. Licence files were not compared.
- I ran no listing and no glob on SP. My slips are in lane_meta.json: three wildcards over my own files, two existence
  tests, two SP files opened that the brief does not name, and helper scripts written through a here-document.
