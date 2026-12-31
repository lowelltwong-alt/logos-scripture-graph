# W5-011, 11:3-11:6: what the first judge decided on this row

finding: L1-W5-009
by: L1
kind: CONCERN
field: boundary_rationale
objection:
  - Rev_rp.txt 11:7 carries ποιήσει (rp:Rev.11.7), νικήσει (rp:Rev.11.7) and ἀποκτενεῖ (rp:Rev.11.7), read by this lane as futures (INFERRED), as is δώσω (rp:Rev.11.3), which W5-010 and W5-011 call a first-person future inside the speech begun at 11:1; the first narrative verb with a new subject after 11:1 is εἰσῆλθεν (rp:Rev.11.11), inside W5-012 (s06_toolsum.py byte checks).
  - book_strategy_Rev.md section 8 rule 6 names the end signals of a speech; none stands at 11:6/11:7 on the row's own reading, and the row's device_notes and W5-012's device_notes leave the speech's end open at 11:3, 11:6 or 11:10. The close-far warrant 'moves the narration' presumes the speech has ended at 11:6; the seam may still stand on the topic turn and the new participant τὸ θηρίον (rp:Rev.11.7), which the row also gives.
disposition: fixup_order
reason: Upheld as to the fact, folded into FX-W5-14: no narrative verb marks an end at 11:6/11:7 (future at 11:7 as at 11:3; extract rp:Rev.11.7:13 V-FAI-3S). The fact is installed once, in device_notes under section 8 rule 6; the words "moves the narration" in the close warrant are left to the end review as wording.

finding: L2-W5-006
by: L2
kind: CONCERN
field: boundary_rationale
objection:
  - W5_rows.jsonl line 11, boundary_rationale and boundary_evidence_refs [WARRANT-close:near] at rp:Rev.11.6: the close is described as the quoted three words 'and a clause of frequency'
  - Rev_rp.txt Rev.11.6: after the quoted words (words 26-28) come the frequency clause and then three more words that end the verse (words 32-34); Rev_sbl.txt Rev.11.6 sets those three words before the frequency clause, inside a sign span that runs to the verse end (words 30-35) (s04_build.py slices)
  - the paraphrase 'a clause of frequency' is what ends the verse in SBLGNT and is not what ends it in RP, the primary witness; the quoted words stop one word short of the sign, so section 8 rule 10 is met in its letter and the verse-end difference at this seam goes undisclosed
  - row W5-012 repeats the same wording at its onset far side (boundary_rationale and [WARRANT-onset:far]); one correction of the seam's description serves both
disposition: fixup_order
reason: Upheld. In RP, the primary witness, the verse does not end on the clause of frequency, and the signed word-order difference stands at the seam; the description is completed by an EXTRACTED sentence in both rows that describe the seam.

finding: L2O-W5-012
by: L2O
kind: CONCERN
field: boundary_rationale
objection:
  - Rev_rp.txt Rev.11.6 ends καὶ πατάξαι τὴν γῆν ὁσάκις ἐὰν θελήσωσιν ἐν πάσῃ πληγῇ
  - Rev_sbl.txt Rev.11.6 ends καὶ πατάξαι τὴν γῆν ⸂ἐν πάσῃ πληγῇ ὁσάκις ἐὰν θελήσωσιν⸃
  - The verse ends on a clause of frequency only in SBLGNT. In RP, the witness the row cites, the phrase ἐν πάσῃ πληγῇ stands after that clause and closes the verse. The near-side close is described in SBLGNT's order, and the signed difference at this seam is not disclosed
  - The same wording stands in the W5-011 refs entry for Rev.11.6 and in W5-012 (boundary_rationale and refs, far side of 11:6/11:7)
disposition: fixup_order
reason: Upheld; see L2-W5-006. The L2 form is installed: the row's sentence stays and an EXTRACTED sentence gives both witnesses' verse ends.

finding: L2O-W5-013
by: L2O
kind: CONCERN
field: boundary_rationale
objection:
  - Extract, both witnesses: at 11:5 the nominatives of the finite verbs are rp:Rev.11.5:2 and rp:Rev.11.5:19 (X-NSM) and rp:Rev.11.5:6 (N-NSN); at 11:6 rp:Rev.11.6:8 (N-NSM) is the subject of the purpose clause. The witnesses are in the accusative or genitive in 11:5
  - As a statement about the topic it stands; read as grammar, the sense section 8 rule 6 gives to 'subject', 11:5 contradicts it
disposition: for_fable_end_review
reason: The extract shows other nominatives in 11:5 (rp:Rev.11.5:2, rp:Rev.11.5:6). The row's sentence is INFERRED and reads as a statement about whom the passage is about; "subject" against "in view" is wording.

finding: L2O-W5-014
by: L2O
kind: CONCERN
field: strongest_rejected_alternative
objection:
  - Rev_rp.txt Rev.11.3 opens Καὶ δώσω and goes on καὶ προφητεύσουσιν ; Rev_sbl.txt Rev.11.3 has the same words
  - Extract rows rp:Rev.11.3:1 (V-FAI-1S) and rp:Rev.11.3:7 (V-FAI-3P) are futures, like rp:Rev.11.7:13 (V-FAI-3S). The future at 11:7 returns to the tense of this row's own first verse, so the move from present to future does not by itself part 11:7 from the row, and the row does not say so
disposition: fixup_order
reason: Folded into FX-W5-14: the installed sentence says the verb of 11:7 is still future as at 11:3, which is the caveat this finding asks.

finding: L2O-W5-015
by: L2O
kind: CONCERN
field: device_notes
objection:
  - book_strategy_Rev.md section 8 rule 6: where two endings remain possible, say so and name the signal for each. The row leaves three ends open (11:3, 11:6, 11:10) and names a signal only at 11:3
  - Rev_rp.txt Rev.11.7: ποιήσει with the new nominative τὸ θηρίον ; Rev.11.11: εἰσῆλθεν . Extract: rp:Rev.11.7:13 is V-FAI-3S and rp:Rev.11.11:12 is V-2AAI-3S, the same tenses in SBLGNT
disposition: fixup_order
reason: Upheld. Section 8 rule 6 asks the signal for each open ending; the installed text follows this lens with the 11:6 candidate stated as carrying no narrative verb.

## A point the first judge settled between the two Greek reviewers
finding_id:
  - L2O-W5-015
  - L2O-W5-014
verses: Rev.11.3-Rev.11.6
finding: device_notes: Question for Fable's end review: where the voice of 11:1 stops, at 11:3, 11:6 or 11:10 (INFERRED).
what: DISAGREEMENT
ruling: upheld
reason: L2 raised nothing on the row's open endings or its tense argument; L2O filed both. rp:Rev.11.3:1 V-FAI-1S, rp:Rev.11.3:7 V-FAI-3P, rp:Rev.11.7:13 V-FAI-3S (sbl:Rev.11.7:13 V- 3FAI-S--), rp:Rev.11.11:12 V-2AAI-3S (sbl:Rev.11.11:12 V- 3AAI-S--), all REPORTED. Section 8 rule 6 asks the signal for each ending. Order FX-W5-14.

## A point the first judge settled between the two Greek reviewers
finding_id:
  - L2-W5-006
  - L2O-W5-012
verses: Rev.11.3-Rev.11.6
finding: boundary_rationale: Close, near side: 11:6 closes the account of their powers with καὶ πατάξαι τὴν γῆν (rp:Rev.11.6) and a clause of frequency (INFERRED).
what: DISAGREEMENT
ruling: upheld
reason: L2 gave HOLDS on the lemma (G3740) and filed wording; L2O filed a byte concern. rp:Rev.11.6:29 ADV, G3740, twin sbl:Rev.11.6:33; rp:Rev.11.6:32 and rp:Rev.11.6:34 twin null (MEASURED twin rule W1). The lenses read the layer alike and differ only in class; the description is incomplete for RP at the seam. Orders FX-W5-15 and FX-W5-16.
