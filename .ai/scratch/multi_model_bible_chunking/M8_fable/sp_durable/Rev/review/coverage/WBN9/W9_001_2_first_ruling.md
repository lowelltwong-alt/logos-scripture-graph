# W9-001, 19:11-19:16: what the first judge decided on this row

finding: L1F-W9-001
by: L1F
kind: CONCERN
field: boundary_rationale
objection:
  - Row W9-001 boundary_rationale states without limit that 'the verbs whose subject is the rider are present or future in form' and lists four of them.
  - Rev_rp.txt Rev.19.15 holds ἵνα ἐν αὐτῇ πατάξῃ τὰ ἔθνη, a purpose clause whose verb has the rider as subject; W9_word_study.v1.jsonl row rp:Rev.19.15:12 gives parse_code V-AAS-3S (aorist subjunctive), tier REPORTED, src A:REV.csv (read by s4_morph.py).
  - The same extract gives the four listed verbs and Rev.19.16 index 1 as V-PAI-3S or V-FAI-3S (REPORTED, A:REV.csv), so the statement holds for the indicative verbs only.
disposition: correction
reason: Upheld. W9-001 said without limit that the verbs whose subject is the rider are present or future. Rev 19:15 holds a purpose clause whose verb, with the rider as subject, is an aorist subjunctive (rp:Rev.19.15:12, V-AAS-3S, REPORTED; twin sbl:Rev.19.15:11 the same). Limited to the indicatives the sentence is true of all five: rp:Rev.19.11:21, 19.11:23, 19.15:17, 19.15:24 and 19.16:1 are present or future. The other indicatives of 19:11-19:16 have other subjects by my reading (INFERRED): the seer at 19.11:1, no one at 19.12:21, the name at 19.13:6, the armies at 19.14:7, the sword at 19.15:5. Strongest point the other way: a subjunctive in a purpose clause tells no narrated event, so the row's observation survives; that is why one word is added and the sentence is not withdrawn.

finding: L2-W9-001
by: L2
kind: DEFECT
field: boundary_rationale
objection:
  - Rev_rp.txt Rev.19.15 holds the clause ἵνα ἐν αὐτῇ πατάξῃ τὰ ἔθνη (sliced by s05_build.py). Its verb is word row rp:Rev.19.15:12 (V-AAS-3S), aorist active subjunctive, third singular (tier REPORTED, src A:REV.csv for the code and C:TEGMC for its decode); its SBLGNT twin sbl:Rev.19.15:11 (V- 3AAS-S--) is aorist active subjunctive too (tier REPORTED, src B:87-Re-morphgnt.txt).
  - The subject of that verb is the rider by my reading of the bytes (INFERRED): a third singular beside the pronoun that takes up the sword; Rev_web_clean.txt Rev.19.15 has 'that with it he should strike the nations'. The row's sentence says the verbs whose subject is the rider are present or future in form and lists rp:Rev.19.11:21 (V-PAI-3S), rp:Rev.19.11:23 (V-PAI-3S), rp:Rev.19.15:17 (V-FAI-3S) and rp:Rev.19.15:24 (V-PAI-3S); those four labels hold, the general statement does not.
  - s03_analyze.py J1 lists the verb rows of 19:11-19:16 from the extract. The finite forms whose subject is the rider by my reading (INFERRED) are rp:Rev.19.11:21 (V-PAI-3S), rp:Rev.19.11:23 (V-PAI-3S), rp:Rev.19.15:12 (V-AAS-3S), rp:Rev.19.15:17 (V-FAI-3S), rp:Rev.19.15:24 (V-PAI-3S) and rp:Rev.19.16:1 (V-PAI-3S): every indicative among them is present or future, and the one subjunctive is aorist. The correction limits the sentence to the indicatives and adds no Greek.
disposition: correction
reason: Upheld, and its remedy is the one installed. The layer gives the verb of the purpose clause in 19:15 as aorist subjunctive in both parsings (rp:Rev.19.15:12 V-AAS-3S; sbl:Rev.19.15:11 V- 3AAS-S--; both REPORTED), against the row's unlimited 'present or future'. Adding 'indicative' makes the sentence true of every finite indicative with the rider as subject (rp:Rev.19.11:21, 19.11:23, 19.15:17, 19.15:24, 19.16:1) and adds no Greek. Strongest point the other way is L2O's: name the subjunctive in the row. I do not, because L2O's wording ('include present and future forms') would turn a claim about all such verbs into a claim about some, and lose the observation the row was making about the description of the rider.

finding: L2O-W9-001
by: L2O
kind: DEFECT
field: boundary_rationale
objection:
  - Rev_rp.txt Rev.19.15 carries the purpose clause with πατάξῃ (rp:Rev.19.15), whose unexpressed third-person subject is the rider, with the sword as the instrument (INFERRED reading of the bytes).
  - W9_word_study.v1.jsonl word row rp:Rev.19.15:12: parse_code V-AAS-3S (REPORTED, A:REV.csv), an aorist subjunctive; its SBLGNT twin sbl:Rev.19.15:11 reads the same form with code V- 3AAS-S-- (REPORTED). MEASURED by s5_layer.py over the extract: the finite and non-finite verbs of 19:11-19:16 are 22, and the row's claim that the rider's verbs are present or future names four and omits this one.
disposition: correction
reason: Upheld as to the defect; a different remedy is installed. L2O is right that the row's sentence about the rider's verbs passes over the aorist subjunctive of 19:15 (rp:Rev.19.15:12, V-AAS-3S; twin sbl:Rev.19.15:11). Its rewrite names that verb and says the rider's verbs 'include present and future forms'. Strongest point for it: it puts the exception in front of the reader. I install the one-word limit of L1F and L2 instead ('the indicative verbs'), because it keeps a claim that is true of all five indicatives with the rider as subject and so keeps what the row observed, where 'include' would be true of almost any passage.

## A point the first judge settled between the two Greek reviewers
finding_id:
  - L2-W9-001
  - L2O-W9-001
verses: Rev.19.11-Rev.19.16
finding: boundary_rationale: the remedy for the same sentence ('the indicative verbs' in L2; 'include present and future forms ... beside the aorist subjunctive' in L2O)
what: DISAGREEMENT
ruling: upheld
reason: The lenses agree on the layer rows and differ on the correction. L2's is upheld (correction 1): limited to indicatives the claim is true of all five verbs with the rider as subject, by the rows named above; L2O's weakens 'all' to 'some'. L2O's finding is upheld as to the defect.
