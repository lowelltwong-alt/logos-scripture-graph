# W9-005, 20:7-20:10: what the first judge decided on this row

finding: L1F-W9-007
by: L1F
kind: CONCERN
field: boundary_rationale
objection:
  - Row W9-005: 'The onset therefore rests on the clause, the new subject and the change to future verbs'; its strongest_rejected_alternative rejects 20:4-20:10 on 'a change from the aorists of 20:4 to future verbs'.
  - Rev_rp.txt Rev.20.6, the last verse before the onset, already holds ἔσονται and βασιλεύσουσιν; W9_word_study.v1.jsonl rows rp:Rev.20.6:20 and rp:Rev.20.6:28 give V-FDI-3P and V-FAI-3P, and rp:Rev.20.7:6 gives V-FPI-3S (each tier REPORTED, src A:REV.csv; read by s4_morph.py).
  - The row itself quotes the future of 20:6 as its far side. The futures begin inside W9-004 at 20:6, so no change of tense falls at 20:6/20:7; the onset is left with the temporal clause, the new subject and the RP pilcrow. Row W9-004 sets the futures of 20:7 and 20:8 'beside the aorists of the onset' and likewise passes over 20:6.
disposition: correction
reason: Upheld. W9-005 rested its onset at 20:7 on three grounds, the third being a change to future verbs, and rejected the rival row 20:4-20:10 on a change from the aorists of 20:4 to futures. The futures begin in 20:6, the verse before the seam (rp:Rev.20.6:20 V-FDI-3P and rp:Rev.20.6:28 V-FAI-3P, REPORTED; SBLGNT twins future too), and the last aorist indicative before the seam is rp:Rev.20.5:6. So no tense changes at 20:6/20:7. Strongest point the other way: 20:6 is a beatitude and not narration, so a reader may say that narration turns future only at 20:7; the corrected sentence keeps that reading open by speaking of 'the future verbs of the narration'. Does medium still hold? The onset keeps the temporal clause, which is the one such conjunction in 19:11-21:9, the new subject, and an RP pilcrow that decides nothing. Two grounds and a named rival fit medium and not high; I leave medium, and say in seam_decision_20_6__20_7 that the case is moderate. Corrections 9 and 10 install this in the rationale and in the rival paragraph.

finding: L2-W9-003
by: L2
kind: CONCERN
field: boundary_rationale
objection:
  - The row rests its onset at 20:7 on three grounds, the third being 'the change to future verbs'. Rev_rp.txt Rev.20.6, the verse before the onset, ends ἀλλ’ ἔσονται ἱερεῖς τοῦ θεοῦ καὶ τοῦ χριστοῦ, καὶ βασιλεύσουσιν μετ’ αὐτοῦ χίλια ἔτη: rp:Rev.20.6:20 (V-FDI-3P) and rp:Rev.20.6:28 (V-FAI-3P) are already future (tier REPORTED, src A:REV.csv for the code and C:TEGMC for its decode), and the row itself quotes the second of them as the far-side close. No tense changes at 20:6/20:7: rp:Rev.20.7:6 (V-FPI-3S) carries the future on.
  - The same ground is used in strongest_rejected_alternative to reject the rival row 20:4-20:10 ('a change from the aorists of 20:4 to future verbs'): the change falls inside that rival's first half, between rp:Rev.20.5:6 (V-AAI-3P) and rp:Rev.20.6:20 (V-FDI-3P), so it is no reason to cut at 20:6/20:7. A reader may hold that 20:6 is a beatitude and that narration turns future only at 20:7; the correction keeps that reading open and states the bytes. The clause at rp:Rev.20.7:1 (CONJ) and the new subject rp:Rev.20.7:8 (N-NSM) remain as grounds.
disposition: correction
reason: Upheld. 'The change to future verbs' was the third ground of W9-005's onset at 20:7, but rp:Rev.20.6:20 and rp:Rev.20.6:28 are already future (REPORTED, twins agreeing) and rp:Rev.20.7:6 carries the future on; the tense changes between 20:5 and 20:6. Strongest point the other way, which L2 itself gives: a reader may hold that the beatitude of 20:6 stands outside the narration. The installed text keeps that open ('the future verbs of the narration') and adds the bytes of 20:6. The onset keeps its temporal clause and its new subject (rp:Rev.20.7:1-2 and the Satan stem at 20:7). L2's text is installed as written; the same ground in the rival paragraph is corrected by correction 10.

finding: L2-W9-004
by: L2
kind: CONCERN
field: boundary_evidence_refs
objection:
  - boundary_evidence_refs[2] (rp:Rev.20.8-Rev.20.9) says 'future verbs in 20:8'. s05_build.py over the extract: the verb rows of Rev.20.8 are rp:Rev.20.8:1 (V-FDI-3S), rp:Rev.20.8:2 (V-AAN), rp:Rev.20.8:17 (V-2AAN); one is future, the other two are aorist infinitives (tier REPORTED, src A:REV.csv for the code and C:TEGMC for its decode). The plural overstates what 20:8 holds; the aorists of 20:9 (rp:Rev.20.9:1 (V-2AAI-3P), rp:Rev.20.9:8 (V-AAI-3P), rp:Rev.20.9:19 (V-2AAI-3S), rp:Rev.20.9:28 (V-2AAI-3S)) stand as the entry says.
disposition: correction
reason: Upheld. boundary_evidence_refs[2] of W9-005 said 'future verbs in 20:8'. The verse has one future (rp:Rev.20.8:1, V-FDI-3S) and two aorist infinitives (rp:Rev.20.8:2 V-AAN, rp:Rev.20.8:17 V-2AAN), each REPORTED; the aorists of 20:9 stand as the entry says. Strongest point the other way: the plural may have been meant loosely for 20:7-20:8 together, where two futures do stand; but the entry is tokened 20:8-20:9 and names 20:8. It is a count stated wrongly, so it is corrected; the other seven entries are unchanged.

## A point the first judge settled between the two Greek reviewers
finding_id:
  - L2-W9-003
verses: Rev.20.7-Rev.20.10
finding: boundary_rationale: 'the change to future verbs' (L2: CONFLICTS; L2O: HOLDS)
what: DISAGREEMENT
ruling: upheld
reason: Different verdicts on one claim. L2O tested rp:Rev.20.7:6 and rp:Rev.20.8:1 and found them future, which is so; it did not read the verse before the seam. L2 read rp:Rev.20.6:20 and 20.6:28 as well. The claim is about a change at the seam, so L2's verdict is the one upheld.
