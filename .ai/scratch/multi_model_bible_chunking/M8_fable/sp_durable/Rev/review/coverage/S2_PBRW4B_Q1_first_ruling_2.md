# The FIRST ruling on part W4: its entries on 7:1-8:5 (continued)
    how: s4.py over the extract
    result: confirmed
  - (3)
    claim: rp:Rev.6.14:15 is P-GPN and rp:Rev.6.14:16 is V-API-3P
    how: s4.py over the extract
    result: confirmed
  - (4)
    claim: rp:Rev.7.3:13 is V-AAS-1P (twin sbl:Rev.7.3:12, V- 1AAS-P--) and rp:Rev.7.3:2 is V-AAS-2P
    how: s4.py over the extract
    result: confirmed
  - (5)
    claim: rp:Rev.7.5:5 and rp:Rev.7.8:15 carry the same token, both V-RPP-NPF
    how: s4.py over the extract
    result: confirmed
  - (6)
    claim: RP indicatives of 7:15-7:17: four present, four future, eight in all; SBLGNT has futures at sbl:Rev.7.17:8 and :11
    how: s4.py over the extract; indicatives found: ['rp:Rev.7.15:2', 'rp:Rev.7.15:24', 'rp:Rev.7.15:9', 'rp:Rev.7.16:1', 'rp:Rev.7.16:4', 'rp:Rev.7.17:11', 'rp:Rev.7.17:18', 'rp:Rev.7.17:8']
    result: confirmed
  - (7)
    claim: rp:Rev.8.1:2 is V-AAI-3S and the only nominative-coded token of rp 8:1 is rp:Rev.8.1:8
    how: s4.py over the extract
    result: confirmed
  - (8)
    claim: rp:Rev.8.5:15 is V-2AAI-3S and the accusative tokens right after it are the two of the phrase to the earth (words 17 and 18)
    how: s4.py over the extract
    result: confirmed
  - (9)
    claim: the twin pair rp:Rev.7.11:5 / sbl:Rev.7.11:5 is parsed N-DSM by one edition and as a preposition by the other
    how: s4.py over the extract
    result: confirmed
  - (10)
    claim: pmarks_Rev.json rp_paragraph_starts: 65 entries, none at a chapter's first verse; from 7:13 to 8:3 only Rev.7.13 and Rev.8.3
    how: s4.py over pmarks_Rev.json
    result: confirmed
  - (11)
    claim: Rev.7.5 is a verse-start pilcrow and 7:5-7:8 carry two mid-verse offsets each (eight)
    how: s4.py over pmarks_Rev.json
    result: confirmed
  - (12)
    claim: sbl_variant_sites gives Rev.7.9 three sites and none at 7:10, 7:11 or 7:12
    how: s4.py over pmarks_Rev.json
    result: confirmed
  - (13)
    claim: SEAL_ERCHOU_PAIRS in 5:14-8:6 are 6:1, 6:3, 6:5 and 6:7, with no 6:9
    how: s4.py over rev_device_inventory.json
    result: confirmed
  - (14)
    claim: book_strategy_Rev.md line 46 (AUDITION): opens a row only with a new speaker or scene; line 231: eight mid-verse pilcrows mark list items and not units; line 171 lists no pilcrow at 8:1 or 8:2 under against
    how: s4.py over book_strategy_Rev.md by line
    result: confirmed
  - (15)
    claim: the silence clause quoted in W4-010 refs entry 3 ends rp 8:1
    how: s4.py: rp line ends with the quotation and a full stop
    result: confirmed
  - (16)
    claim: the last three words of rp 8:4 stand in rp 8:2 and not in rp 8:3
    how: s4.py over Rev_rp.txt
    result: confirmed
  - (17)
    claim: SBLGNT sign sites in 6:1-8:5: 41, each verse's count equal to pmarks_Rev.json (span_close not counted); 39 meet a token difference from RP at or beside the signed words; without one: ['Rev.7.4', 'Rev.7.16']; sites at a difference per corrected row: {'W4-002': 3, 'W4-003': 3, 'W4-004': 5, 'W4-006': 3, 'W4-008': 3, 'W4-009': 5, 'W4-011': 1}
    how: s4.py: token alignment of Rev_sbl.txt against Rev_rp.txt after stripping accents, case and punctuation (my own measure)
    result: confirmed
  - (18)
    claim: no lemma row of the extract carries an Abbott-Smith entry attached by K_AS_LEMMA_UNNUMBERED: the two lines that hold the string (the lemma row G6063 and one sbl_lemma_unlinked row) hold it only in a lexicon_unresolved_abbott_smith note
    how: s4.py substring scan of the extract with the context of each hit
    result: confirmed
  - (19)
    claim: the 22 corrections apply in order, each old matching exactly once (or the whole value), and the result is at expected_rows_sha256_after
    how: Rev/review/apply_part_ruling.py --part W4 --ruling work/ruling_draft.json --digest-only (rc 0, equals_expected true), and s4.py's own application to work/W4_rows_corrected.jsonl at the same digest
    result: confirmed
  - (20)
    claim: the corrected rows pass the pinned validators
    how: on work/W4_rows_corrected.jsonl: run_validator_suite.py hard_status GREEN (triage_flags 495); check_tiling.py --range Rev.6.1-Rev.8.5 GREEN; citation_sweep.py GREEN; check_marks.py GREEN; _validate_writer_part_rev.py --part W4 GREEN with no problem and no warning; each rc 0
    result: confirmed
  - (21)
    claim: all 32 pinned inputs are at the brief's digests
    how: s1.py: sha256 of each exact path; 32 of 32 match
    result: confirmed
unresolved_uncertainty:
  - (1)
    what: W4-011 (8:2-8:5): its span, its close sentences and its recorded rival 8:2-8:6 are as landed. Corrections 21 and 22 touch an interior sentence about the setting and a sign note. W4-010's sentences on the seam 8:1/8:2 are changed by corrections 19 and 20 (the mark sentence and refs entry 3).
    why_it_matters: A neighbouring row that cites the 8:2-8:5 row or its rival need not be re-read for this ruling; one that cites W4-010's mark sentence would. Nothing is open here; it is stated so that a re-reader knows which sentences moved.
  - (2)
    what: Classes named by the lenses and given no separate finding: one EXTRACTED over a file statement and the row's reading in the strongest_rejected_alternative of W4-005, W4-006 and W4-007 (L1F); the label framing participle at EXTRACTED in boundary_evidence_refs of W4-007 entry 3 and W4-008 entry 2 (L2O); descriptions such as a narrative verb with a new subject at EXTRACTED in W4-001 and W4-008 (L2O).
    why_it_matters: They are the same tier class as corrections 5, 11 and 15 and were not corrected, since no finding and no re-measured exact text covers them. What would settle it: one tier sweep over the named sentences, each re-measured.
  - (3)
    what: book_strategy_Rev.md line 171 lists no pilcrow at 8:1 or 8:2 under against for P15, while section 8 rule 9 bars a row from concluding from the absence at a chapter's first verse.
    why_it_matters: Correction 19 follows rule 9 for the row; the strategy's own line may need the same care in its next version. What would settle it: a wording change in the strategy's next version.
  - (4)
    what: L2 reports 16 twin pairs whose decoded case, gender or number differ only because one scheme gives none (15 indeclinable numerals and the vocative at 7:14); not re-measured here and not listed in end_review.
    why_it_matters: If the end review counts one-sided decodes as disagreements, they belong on its list. What would settle it: a declared rule on one-sided decodes.
  - (5)
    what: Process: the per-finding records in work/items.jsonl were written in one batch when the ruling was built, not after each finding; the lens deliverables were read whole as to findings, summaries, tool runs and uncertainties, and their per-row checks through a script view cut at 700 characters a field.
    why_it_matters: A resume from items.jsonl before the build would have found no saved unit; the deliverable is complete. Nothing further is needed for this ruling.
verdict: ACCEPT_WITH_CORRECTIONS
