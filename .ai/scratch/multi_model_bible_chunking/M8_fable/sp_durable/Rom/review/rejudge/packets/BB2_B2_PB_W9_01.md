# Part ruling PB_W9, whole (1 of 1)

## attempt_id
rom_review_pbb_b_a1

## execution_id
rom_review_pbb_b_a1#e1

## book
Rom

## lane
PB

## part
W9

## model_ordered
a-model

## rows_file
path: Rom/writer/W9_rows.jsonl
sha256: cdd2d496c32e1530bfeafb5a8d02b7be31ca83685020060c7022cd8686c9b4ef

## lens_inputs
lane: L1
path: Rom/review/landed/lens_L1_W9.json
sha256: 5035fa1ddbe3a9cc6d96ef648515fcfd32687564d6e37341ecd8c8fbed1e7cb5

lane: L2
path: Rom/review/landed/lens_L2_W9.json
sha256: 127b726fa6099b0715fa3d0942cb8a80259148de884af592e02f66d2a7f7217e


## verdict
FIXUP

## rulings
finding_id: L1-W9-001
lane: L1
disposition: fixup_order
ref: FX-W9-05
reason: Upheld and re-measured: 15:27 is an RP/SBLGNT difference verse missing from the row's list, and the 15:23-24 sentence is completed in RP by a finite verb inside 15:24.

finding_id: L1-W9-002
lane: L1
disposition: fixup_order
ref: FX-W9-04
reason: Upheld under class ruling C1-R4: 15:30 is a device-onset verse inside a parent with no listed closure before it; the row must say so and rest the seam on device-independent warrant.

finding_id: L1-W9-003
lane: L1
disposition: fixup_order
ref: FX-W9-04
reason: Upheld and re-measured: the coming-to-you phrase and the Jerusalem service stand on both sides of 15:29/15:30 and were not recorded as evidence against the seam.

finding_id: L1-W9-004
lane: L1
disposition: fixup_order
ref: FX-W9-04
reason: Upheld: workflow words addressed to a reviewer stand in row fields and are removed; the purpose-clause count is corrected from the bytes.

finding_id: L1-W9-005
lane: L1
disposition: fixup_order
ref: FX-W9-06
reason: Upheld under class R: the reception note at 16:1-2 is re-tiered (listing EXTRACTED, description beyond the strategy ASSUMED, no tradition named).

finding_id: L1-W9-006
lane: L1
disposition: fixup_order
ref: FX-W9-01
reason: Upheld under class R: the reception note at 16:7 is split by tier when the row is rewritten for the merge.

finding_id: L1-W9-007
lane: L1
disposition: fixup_order
ref: FX-W9-01
reason: Upheld: the 16:16 material is written into the merged greeting row with its change of kind recorded inside; the one-verse row is removed (FX-W9-02).

finding_id: L1-W9-008
lane: L1
disposition: fixup_order
ref: FX-W9-01
reason: Upheld under class ruling S6-c: a one-verse greeting row at 16:16 is refused and merges into the greeting row before it. A span changes, so this is an order and not a correction.

finding_id: L1-W9-009
lane: L1
disposition: fixup_order
ref: FX-W9-03
reason: Upheld under class ruling S6-e: closing_appeal is 16:17-19 and 16:20 is its own row; W9-006 holds 16:20 on a reading, not on a measured byte fact.

finding_id: L1-W9-010
lane: L1
disposition: fixup_order
ref: FX-W9-07
reason: Upheld under strategy section 8 rule 4: the row fixes one extent of the scribe's voice where the bytes allow two; both are to be stated. No seam changes.

finding_id: L2-W9-001
lane: L2
disposition: fixup_order
ref: FX-W9-05
reason: Same defects as L1-W9-001, confirmed from the witness bytes and the staged parsing of 15:24.

finding_id: L2-W9-002
lane: L2
disposition: fixup_order
ref: FX-W9-04
reason: Upheld: the word links across 15:29/15:30 are measured (the phrase at 15:22, 15:23, 15:24, 15:29 and 15:32 in RP) and belong in the row as evidence against.

finding_id: L2-W9-003
lane: L2
disposition: fixup_order
ref: FX-W9-04
reason: Upheld and re-measured: RP has three hina clauses in 15:31-32 and SBLGNT two; 'two purpose clauses' fits SBLGNT only.

finding_id: L2-W9-004
lane: L2
disposition: fixup_order
ref: FX-W9-06
reason: Same defect as L1-W9-005.

finding_id: L2-W9-005
lane: L2
disposition: fixup_order
ref: FX-W9-01
reason: Upheld: the 16:7 note is split by tier in the rewritten greeting row; the name is sliced from each witness and no reading is adopted.

finding_id: L2-W9-006
lane: L2
disposition: fixup_order
ref: FX-W9-03
reason: Upheld: the gloss 'indicative form in SBLGNT' at 16:17 is against the staged SBLGNT parsing, which gives an imperative; and 16:20 becomes its own row under class ruling S6-e.

finding_id: L2-W9-007
lane: L2
disposition: for_end_review
ref: null
reason: A class question: about twenty tags in W9 mark a slice cut by script as MEASURED. Class T-a allows MEASURED for a surface form taken by script over a stated span; whether a cut slice is a sweep or a pinned text's content is not settled by the class ruling, and the same form recurs in W7.

finding_id: L2-W9-008
lane: L2
disposition: fixup_order
ref: FX-W9-01
reason: Same defect as L1-W9-008: the one-verse 16:16 row merges into the greeting row.


## corrections_in_order
(none)

## expected_rows_sha256_after
null

## fixup_orders
id: FX-W9-01
row_id: W9-004
- fields:
  - span
  - boundary_rationale
  - boundary_evidence_refs
  - strongest_rejected_alternative
  - observed_substrate_signals
  - device_notes
order: Extend this row to Rom.16.3-Rom.16.16, the whole of parent P37, and rewrite its fields from the bytes (class ruling S6-c: a one-verse greeting row at 16:16 is refused and merges into the greeting row before it). Inside the row record the change of kind at 16:16: a second-person plural command to greet one another, then a third-person greeting from the churches, both on the greeting stem of the list. State the close from both sides: near side 16:16, far side the appeal with vocative at 16:17 across the plan's parent seam 16:16/16:17. Carry over from W9-005 the SBLGNT disclosure and the sign site at 16:16. Do not carry over the claim that a one-verse row is a review prompt. At 16:7 split the tiers of the reception note under class R: the division is listed by strategy section 8 rule 7 (EXTRACTED); what the strategy itself says of the accent is REPORTED with strategy section 7 named; any description of the two readings of the phrase after the names beyond the strategy's words is ASSUMED and names no tradition, or is dropped; keep the statement that no reception source is staged (UNAVAILABLE). Adopt no reading. Confidence not above medium.
- exact_spans:
  - Rom.16.3-Rom.16.15
  - The accusative name at 16:7 reads "Ἰουνίαν" (rp:Rom.16.7) in RP and "⸀Ἰουνίαν" (sbl:Rom.16.7) in SBLGNT (EXTRACTED); the accent decides whether the name is read as feminine or masculine, and the phrase "ἐπίσημοι ἐν τοῖς ἀποστόλοις," (rp:Rom.16.7) is read by some as counting the pair among the apostles and by others as saying the apostles held them in esteem (as a divided reading in strategy sections 7 and 8) (REPORTED), and because no reception source is staged the attribution to particular traditions is not available here (UNAVAILABLE).
fact: Strategy section 5 gives P37 as 16:3-16:16. In RP the greeting stem stands in every verse of 16:3-16:16 except 16:4, and twice in 16:16, whose two sentences are a second-person plural command and a third-person greeting. 16:7 is on the strategy's rule 7 list; the accusative name there is printed with an SBLGNT sign in Rom_sbl.txt and without one in Rom_rp.txt.
verse: 16:16
- from_findings:
  - L1-W9-006
  - L1-W9-007
  - L1-W9-008
  - L2-W9-005
  - L2-W9-008

id: FX-W9-02
row_id: W9-005
- fields:
  - span
  - strongest_rejected_alternative
order: Remove this row. Its one verse, 16:16, is carried by W9-004 under FX-W9-01 (class ruling S6-c: a one-verse row is kept only for a doxology, a benediction or a thesis). Renumber chunk_index_in_book for the rows after it.
- exact_spans:
  - Rom.16.16-Rom.16.16
  - a one-verse row other than a doxology, benediction or thesis is a review prompt (strategy section 6) (EXTRACTED)
fact: W9-005 is a one-verse greeting_list row at 16:16 inside parent P37 (16:3-16:16); 16:16 is neither a doxology, a benediction nor a thesis.
verse: 16:16
- from_findings:
  - L1-W9-007
  - L1-W9-008
  - L2-W9-008

id: FX-W9-03
row_id: W9-006
- fields:
  - span
  - boundary_rationale
  - boundary_evidence_refs
  - strongest_rejected_alternative
  - observed_substrate_signals
  - device_notes
order: Cut this row to Rom.16.17-Rom.16.19 (closing_appeal) and write a new one-verse row Rom.16.20-Rom.16.20 (benediction) inside parent P38 (class ruling S6-e). For the 16:20 row: expected confidence medium (strategy section 7); disclose the rival that the first sentence of 16:20 is a promise with a future verb that closes the appeal of 16:17-19 (INFERRED), and say the row follows the strategy's disposition, not a measured byte fact against that rival; disclose that 16:20b, the grace clause after RP's mid-verse pilcrow, cannot be split on the verse face; state the far side 16:21 across the plan's parent seam 16:20/16:21. For the 16:17-19 row: state its close at 16:19 from both sides. Keep the C1-R1 statement at 16:17 as it stands (no listed closure is claimed; the plan's parent seam is named). In device_notes at 16:17 replace the gloss 'imperative in RP, indicative form in SBLGNT' with neutral wording: the same verb in a different form in each witness; if the forms are named, name them from the staged parsings (REPORTED), which give an imperative in both witnesses. Renumber chunk_index_in_book.
- exact_spans:
  - Rom.16.17-Rom.16.20
  - imperative in RP, indicative form in SBLGNT, as I gloss it (INFERRED)
fact: RP 16:20 holds two sentences: the first has the God of peace as subject, and the second is the grace clause. The class ruling S6-e gives closing_appeal as 16:17-19 and 16:20 as its own row, and lets a row depart from it only on a MEASURED byte fact; W9-006 holds 16:20 on a reading. At 16:17 the verb in question carries the parse code V-AAM-2P in the RP parsing (product line 7077) and a second-person plural code with the imperative mood letter in the SBLGNT parsing (product line 14135).
verse: 16:20
- from_findings:
  - L1-W9-009
  - L2-W9-006

id: FX-W9-04
row_id: W9-002
- fields:
  - boundary_rationale
  - strongest_rejected_alternative
  - device_notes
order: Keep the span 15:30-15:33, confidence medium and the frontier flag true. Rewrite the onset under class ruling C1-R4, because 15:30 is a device-onset verse inside parent P35 and not a parent start: say in these words that no listed closure stands before 15:30; let the appeal formula carry nothing; rest the seam only on device-independent warrant under strategy section 6, drawn from the bytes (the itinerary sentence is complete at 15:29, and 15:30 turns from report to request, both INFERRED). Record as evidence against the seam the measured links across it: the coming-to-you phrase at 15:22, 15:23, 15:24, 15:29 and 15:32 in RP, and the Jerusalem service at 15:25 and 15:31. Remove the workflow words: 'goes to MODEL (see unresolved items)' and '; for MODEL'. Correct 'two purpose clauses' to the count the bytes give: three hina clauses in RP (15:31 twice, 15:32) and two in SBLGNT (15:31, 15:32), quoting each from its own witness.
- exact_spans:
  - goes to MODEL (see unresolved items)
  - ; for MODEL.
  - two purpose clauses
fact: 15:30 is not a parent start (class ruling C1). In RP the phrase for coming to the readers stands at 15:22, 15:23, 15:24, 15:29 and 15:32 (SBLGNT lacks it at 15:24); Jerusalem stands at 15:25, 15:26 and 15:31 and the service stem at 15:25 and 15:31. The purpose conjunction stands three times in RP 15:30-15:33 (15:31 twice, 15:32) and twice in SBLGNT (15:31, 15:32).
verse: 15:30
- from_findings:
  - L1-W9-002
  - L1-W9-003
  - L1-W9-004
  - L2-W9-002
  - L2-W9-003

id: FX-W9-05
row_id: W9-001
- fields:
  - boundary_rationale
  - device_notes
order: In the list of RP/SBLGNT difference verses add 15:27, so that it reads 15:23, 15:24, 15:27, 15:28 and 15:29, and name the 15:27 difference in device_notes by verse and position (a two-word order difference inside an SBLGNT sign pair). Replace the claim that the 15:23-24 sentence is grammatically incomplete in both witnesses: it is left without a main clause in SBLGNT, and RP completes it with a finite verb inside 15:24 (INFERRED for the syntax; the RP word is quoted from Rom_rp.txt).
- exact_spans:
  - 15:23, 15:24, 15:28 and 15:29 are RP/SBLGNT difference verses
  - sentence is grammatically incomplete in both witnesses (INFERRED)
fact: RP 15:27 and SBLGNT 15:27 differ: two words stand in the opposite order inside an SBLGNT sign pair. RP 15:24 carries a first-person future verb with the coming-to-you phrase (parse code V-FDI-1S, RP parsing product line 6667); SBLGNT 15:24 has neither and ends on a dash.
verse: 15:27
- from_findings:
  - L1-W9-001
  - L2-W9-001

id: FX-W9-06
row_id: W9-003
- fields:
  - device_notes
order: Re-tier the reception note under class R: the division of 16:1-2 is listed by strategy section 8 rule 7 (EXTRACTED); a description of the two readings beyond the strategy's words is ASSUMED and names no tradition, or is dropped; keep the statement that no reception source is staged (UNAVAILABLE). Adopt no reading and rest no confidence on it.
- exact_spans:
  - Reception is divided on the service noun at 16:1 and on the patron noun "προστάτις" (rp:Rom.16.2) at 16:2: some readings take them as titles of an office or a formal patronage and others as general terms of service and help (as a divided reading in strategy section 8 rule 7) (REPORTED), and because no reception source is staged the attribution to particular traditions is not available here (UNAVAILABLE).
fact: 16:1-2 is on the strategy's rule 7 list; no reception source is staged.
verse: 16:1
- from_findings:
  - L1-W9-005
  - L2-W9-004

id: FX-W9-07
row_id: W9-007
- fields:
  - boundary_rationale
order: State both extents of the scribe's first-person voice as rivals (strategy section 8 rule 4): 16:22 alone, or 16:22 with 16:23, where the first-person pronoun form stands again as it does at 16:21. Tier the extents INFERRED and rest no seam on either; the row's span and confidence do not change.
- exact_spans:
  - Interior: 16:22 shifts to the first person of the scribe, "Ἀσπάζομαι ὑμᾶς ἐγὼ Τέρτιος," (rp:Rom.16.22) (greeting_aspazomai formula hit) (EXTRACTED), a change of voice on my reading (INFERRED), and 16:23 returns to the third person, "Ἀσπάζεται ὑμᾶς Γάϊος" (rp:Rom.16.23) (EXTRACTED).
fact: In RP the first-person singular genitive pronoun form stands at 16:21 (twice) and 16:23; 16:22 carries the first-person nominative pronoun before the scribe's name.
verse: 16:23
- from_findings:
  - L1-W9-010


## dismissed
(none)

## for_end_review
finding_id: L2-W9-007
lane: L2
what: whether a script-cut witness slice is tiered MEASURED or EXTRACTED, across the book
why: One book-wide rule is needed; no seam or byte fact depends on the tier word.


## target_answers
target: 15:14-33
- rows:
  - W9-001
  - W9-002
follows_disposition: True
- evidence:
  - Parent P35 is rowed as W9-001 (15:22-15:29) and W9-002 (15:30-15:33); the appeal at 15:30 is a row inside P35, as the disposition allows, and no row crosses a parent seam. P34 lies in part W8.
  - W9-002 ends on the peace benediction with amen at 15:33, the close the disposition names.
  - Both rows are at confidence medium, the grade expected at 15:29/15:30.
  - The disposition is followed, but the row at 15:30 does not yet say what class ruling C1-R4 requires (no listed closure stands before 15:30); FX-W9-04 orders that statement and the evidence against the seam. The seam itself does not move.

target: 16:1-27 (16:1-2; 16:7; 16:17-20; 16:20b; 16:24; 16:25-27 position; 14/15/16-chapter forms)
- rows:
  - W9-003
  - W9-004
  - W9-005
  - W9-006
  - W9-007
follows_disposition: False
- evidence:
  - Not followed at 16:20: the disposition expects a 16:20 row at medium, and W9-006 is 16:17-16:20 in one row. Class ruling S6-e makes 16:20 its own row; FX-W9-03 orders it.
  - Not followed in P37: W9-005 is a one-verse greeting row at 16:16, which class ruling S6-c refuses; FX-W9-01 and FX-W9-02 order the merge into 16:3-16:16.
  - Followed elsewhere: W9-003 is 16:1-16:2 (P36) and W9-007 is 16:21-16:24 (P39), each a whole parent; no row crosses a parent seam.
  - 16:1-2 and 16:7: no reading is adopted in either row; the name at 16:7 is sliced from each witness. The tiers of the two reception notes are re-ordered under class R (FX-W9-01, FX-W9-06).
  - 16:20b: the grace clause is not split from 16:20 on the verse face in any row; FX-W9-03 asks the new row to disclose it.
  - 16:24 and 16:25-27: W9-007 ends at 16:24 and discloses the SBLGNT sign site there; no row of the part cites anything after 16:24 or mentions 16:25-27 as a place where text stands (by script). The chapter forms move no seam.


## verification
claim: all 23 pinned inputs of the brief match their sha256
how: work/s1_setup.py hashes each pinned path named in the brief: matched 23 of 23, no mismatch
result: confirmed

claim: W9-005 is a one-verse row at 16:16 and W9-006 holds 16:20 inside 16:17-16:20
how: work/t.py view W9 over W9_rows.jsonl: spans Rom.16.16-Rom.16.16 (greeting_list) and Rom.16.17-Rom.16.20 (closing_appeal); work/b2.py finds each span string once in its row
result: confirmed

claim: the greeting stem runs through 16:3-16:16 and stands twice in 16:16
how: work/t.py with work/c_w89.json, stem sweep over Rom_rp.txt 16:1-16:24: every verse of 16:3-16:16 except 16:4, twice at 16:16; Rom_rp.txt 16:16 printed whole (two sentences)
result: confirmed

claim: RP 16:20 holds two sentences, the second the grace clause
how: work/t.py with work/c_w89.json: Rom_rp.txt 16:20 and Rom_sbl.txt 16:20 printed whole
result: confirmed

claim: row W9-006: the verb at 16:17 is an indicative form in SBLGNT
how: work/t.py with work/c_w89.json, lexical extract parsing product lines 7077 (rp:Rom.16.17:19, code V-AAM-2P) and 14135 (sbl:Rom.16.17:19, a second-person plural code whose mood letter is the imperative's)
result: refuted

claim: row W9-001: the 15:23-24 sentence is grammatically incomplete in both witnesses
how: work/t.py with work/c_w89.json: Rom_rp.txt 15:24 and Rom_sbl.txt 15:24 printed whole; RP carries a first-person future verb with the coming-to-you phrase (parsing product line 6667, V-FDI-1S), SBLGNT has neither and ends on a dash
result: refuted

claim: 15:27 is an RP/SBLGNT difference verse
how: work/t.py with work/c_fin.json: Rom_rp.txt 15:27 and Rom_sbl.txt 15:27 printed whole; two words stand in the opposite order, inside an SBLGNT sign pair
result: confirmed

claim: row W9-002: the interior has two purpose clauses
how: work/t.py with work/c_w89.json, word sweep over 15:30-15:33: the purpose conjunction stands at 15:31 (twice) and 15:32 in Rom_rp.txt, and at 15:31 and 15:32 in Rom_sbl.txt
result: refuted

claim: word links cross 15:29/15:30
how: work/t.py with work/c_w89.json, phrase and stem sweeps over 15:14-15:33: the coming-to-you phrase at 15:22, 15:23, 15:24, 15:29 and 15:32 in RP (15:22, 15:23, 15:29, 15:32 in SBLGNT); Jerusalem at 15:25, 15:26 and 15:31; the service stem at 15:25 and 15:31
result: confirmed

claim: the first-person pronoun form stands at 16:23 as at 16:21
how: work/t.py with work/c_w89.json, word sweep over Rom_rp.txt 16:21-16:24: 16:21 (twice) and 16:23; Rom_rp.txt 16:22 printed whole
result: confirmed

claim: every Greek quotation in the W9 rows stands in the verse it cites, and nothing after 16:24 is cited
how: work/t.py citecheck and greekcheck on W9_rows.jsonl against Rom_rp.txt and Rom_sbl.txt: 79 Greek runs before a cite token, 0 outside the cited verse; 0 mentions of 16:25-27
result: confirmed

claim: every Greek-script run in this deliverable is an exact substring of Rom_rp.txt or Rom_sbl.txt
how: work/b2.py: each Greek-script run of every string in the deliverable is searched in the two witness files (a run not found whole is searched piece by piece at its punctuation): 6 runs, 0 not found
result: confirmed


## unresolved_uncertainty
what: The verdict is FIXUP, so no rows digest can be given; expected_rows_sha256_after is null.
why_it_matters: OW-40 gives one fix-up execution. The seven orders are meant to be the complete set: two span changes (the 16:16 merge and the 16:20 row), one C1-R4 rewrite, and four field repairs.

what: I do not hold strategy section 6, the device inventory or pmarks_Rom.json.
why_it_matters: FX-W9-04 asks the writer to name the device-independent warrant under section 6, which this lane could not check; the RP pilcrow at 16:20 and the difference-verse list are taken from the brief's copy of the targets and from the witness bytes, not from pmarks.

what: The decoded text of the SBLGNT parse code at 16:17 was read from the code letters, not from the product's decode field, which my output cut short.
why_it_matters: FX-W9-03 therefore asks for neutral wording first and for named forms only from the staged parsings; the fix-up should read product line 14135 itself.

what: After the merge and the split the part still has seven rows, but their ids and chunk indexes shift.
why_it_matters: A round-2 BOSS should read the fix-up rows by span, not by the row ids used in this ruling.

what: The tier of script-cut slices (L2-W9-007) is left to the end review.
why_it_matters: It is a book-wide class question; the fix-up writer should keep the part's present usage so the class answer can be applied by one sweep.


## e19_selfreport
I ran no listing and no glob, and no existence check or recursive search: every file was opened by its exact path from the brief or under my own OUT, and each content search named one exact file. I opened no transcript, .output file or compaction summary.

## limit
one BOSS ruling on one part; candidate-only, non-authorizing research
