# Part ruling PB_W6, whole (1 of 1)

## attempt_id
rom_review_pbb_b_a1

## execution_id
rom_review_pbb_b_a1#e1

## book
Rom

## lane
PB

## part
W6

## model_ordered
a-model

## rows_file
path: Rom/writer/W6_rows.jsonl
sha256: 401912f5f78ecd9e4710dfa5e3fe7885a41a7acb200f13cdad488f26e74536d9

## lens_inputs
lane: L1
path: Rom/review/landed/lens_L1_W6.json
sha256: 28c070df9d42d01b144a56000216995ba07de02e9ac4247ea9765ca93308b3a9

lane: L2
path: Rom/review/landed/lens_L2_W6.json
sha256: 3565de49cd9d7aa629c106afa026326772177b0f086417ed44f7fe5128b2e2c6


## verdict
ACCEPT_WITH_CORRECTIONS

## rulings
finding_id: L1-W6-001
lane: L1
disposition: correction
ref: 1
reason: Upheld: strategy §5 records 9:33/10:1 as a rival parent seam, and the row gave it as a row merge under EXTRACTED. Exact text given.

finding_id: L1-W6-002
lane: L1
disposition: for_end_review
ref: null
reason: The unit_type of the mixed 10:1-4 row turns on strategy §6, which is not in my copy of the strategy; no seam, tier or byte fact changes.

finding_id: L1-W6-003
lane: L1
disposition: correction
ref: 4
reason: Upheld and re-measured: the universal adjective stem stands at 10:11, 10:12 (twice), 10:13, 10:16 and 10:18 in RP, so it does not stop at 10:13.

finding_id: L1-W6-004
lane: L1
disposition: correction
ref: 5
reason: Upheld: with the near-side MEASURED support refuted and two stems crossing the row's seams, medium is lowered to medium_low and the frontier flag set (corrections 5 and 6). No seam moves: both seams are citation-formula seams the plan allows as row candidates.

finding_id: L1-W6-005
lane: L1
disposition: for_end_review
ref: null
reason: The finding rests on the device inventory's formula list at 10:18/10:19, which is not among my inputs and cannot be re-measured here.

finding_id: L1-W6-006
lane: L1
disposition: correction
ref: 7
reason: Upheld: 'answered by' under MEASURED is a reading tiered as a byte fact (class T-b). Split by exact text.

finding_id: L1-W6-007
lane: L1
disposition: for_end_review
ref: null
reason: The row's close at 11:24 is fixed by the plan's parent seam 11:24/11:25 (grade A); the finding sets the question at 11:24 against a strategy §2 ruling I do not hold. Wording only.

finding_id: L1-W6-008
lane: L1
disposition: correction
ref: 13
reason: Upheld under class R: the row said the readings 'belong to their traditions' and named none (R-5), and tiered the division INFERRED where the strategy lists it (R-1).

finding_id: L1-W6-009
lane: L1
disposition: correction
ref: 14
reason: Upheld under class R, same passage as L1-W6-008.

finding_id: L2-W6-001
lane: L2
disposition: for_end_review
ref: null
reason: The seam 10:4/10:5 is held at medium_low with the frontier flag; the finding is that the row opens on a citation formula while rejecting a rival on the ground that a citation formula opens no row. That is an inconsistency of argument, not a byte error, and the strategy's target asks for 10:5 to be held with its expositions, which the row does.

finding_id: L2-W6-002
lane: L2
disposition: correction
ref: 3
reason: Upheld and re-measured: RP and SBLGNT differ at the third word of 10:14 and agree in the first two. The quotation is cut to the shared words.

finding_id: L2-W6-003
lane: L2
disposition: correction
ref: 4
reason: Same defect as L1-W6-003, measured independently by the second lens; one correction serves both.

finding_id: L2-W6-004
lane: L2
disposition: correction
ref: 10
reason: Upheld in part: the sentence joined a witness fact and a reading under EXTRACTED (class T-mix) and is split. The lens's further point rests on a toolkit rule that is not among my inputs; it is recorded in unresolved_uncertainty, and strategy §8 rule 5's disclosure is already in the row.

finding_id: L2-W6-005
lane: L2
disposition: correction
ref: 12
reason: Upheld: the addressee change is a reading and was tiered EXTRACTED with the seam grade (class T-mix). Split by exact text.

finding_id: L2-W6-006
lane: L2
disposition: for_end_review
ref: null
reason: 11:24/11:25 is a plan parent seam graded A and a hard row boundary (strategy §8 rule 1); that the row does not weigh the gar and the word link across it changes no seam and no fact.

finding_id: PB-W6-001
lane: PB
disposition: correction
ref: 2
reason: Own finding under class R: W6-002's description of the two readings of 10:4 was tiered INFERRED; R-4 makes it ASSUMED, and R-1 and R-3 give the listing and the unnamed traditions their tiers.

finding_id: PB-W6-002
lane: PB
disposition: correction
ref: 8
reason: Own finding under class T: the twin of L1-W6-006 in the same row's rationale.

finding_id: PB-W6-003
lane: PB
disposition: correction
ref: 9
reason: Own finding under class R-4: a divided-reception claim outside the rule 7 list tiered INFERRED.

finding_id: PB-W6-004
lane: PB
disposition: correction
ref: 11
reason: Own finding under class R-4: a divided-reception claim outside the rule 7 list tiered INFERRED.

finding_id: PB-W6-005
lane: PB
disposition: for_end_review
ref: null
reason: Neither lens flagged them and this lane did not sweep every sentence: other sentences in W6-005, W6-006, W6-007 and W6-008 put a reading verb (answers, closes, resumes) under a MEASURED or EXTRACTED tag. Class T makes that a defect, but an unswept set cannot be ruled as exact corrections.


## corrections_in_order
n: 1
row_id: W6-001
field: strongest_rejected_alternative
old: The strategy records the rival seam 9:33/10:1 at parent level, and its nearest row form is one row for 9:30-10:4, taking 10:1 as a turn inside one account of Israel's failure (EXTRACTED).
new: The strategy records the rival seam 9:33/10:1 at parent level (EXTRACTED). Under that rival P21 would open at 10:1 and 9:30-9:33 would stay with the preceding parent after the 9:25-9:29 catena (INFERRED); it is not taken here because the plan fixes 9:29/9:30 as the parent seam and a parent seam is a hard row boundary (strategy §8 rule 1) (EXTRACTED). A row-level rival is one row for 9:30-10:4, taking 10:1 as a turn inside one account of Israel's failure (INFERRED).
- from_findings:
  - L1-W6-001
reason: Strategy §5 records the rival 9:33/10:1 as a parent seam (grade C); the row restated it as a row merge and tiered its own restatement EXTRACTED. The strategy's fact is now stated as the strategy gives it, and the row's own restatement is tiered INFERRED (class T-c, T-mix).

n: 2
row_id: W6-002
field: device_notes
old: The noun heading 10:4 carries a divided reading, termination in some traditions and goal or fulfilment in others, and this row adjudicates neither (INFERRED).
new: Strategy §8 rule 7 lists 10:4 as carrying divided reception (EXTRACTED). The two readings of its heading noun, termination and goal or fulfilment, are described here beyond the strategy's words (ASSUMED); the traditions that hold each reading are not named, because no reception source is staged (UNAVAILABLE), and this row adjudicates neither (INFERRED).
- from_findings:
  - PB-W6-001
reason: Class R (R-1, R-3, R-4): 10:4 is on the rule 7 list; a description of the readings beyond the strategy's words is ASSUMED and names no tradition. The row tiered the description INFERRED.

n: 3
row_id: W6-003
field: boundary_rationale
old: "Πῶς οὖν ἐπικαλέσονται" (rp:Rom.10.14)
new: "Πῶς οὖν" (rp:Rom.10.14)
- from_findings:
  - L2-W6-002
reason: The third word of 10:14 is an RP/SBLGNT variant site (an SBLGNT sign stands on it); the first two words are the same in both witnesses. The far-side quotation is cut to those two words so the onset evidence rests on no variant word (strategy §8 rule 5).

n: 4
row_id: W6-004
field: boundary_rationale
old: 10:13 closes the exposition on an unformulated promise to anyone who invokes the Lord, and the universal adjective that runs through 10:11-10:13 stops there by this lane's sweep (MEASURED)
new: 10:13 closes the exposition on an unformulated promise to anyone who invokes the Lord (INFERRED), and the universal adjective that runs through 10:11-10:13 is absent from 10:14 and 10:15 and returns at 10:16 and 10:18 by the review's sweep of RP (MEASURED)
- from_findings:
  - L1-W6-003
  - L2-W6-003
reason: The row's MEASURED claim that the universal adjective stops at 10:13 is refuted by sweep: the stem stands again at 10:16 and 10:18. The byte fact is restated as measured, and the reading that 10:13 closes the exposition is tiered INFERRED (class T-b).

n: 5
row_id: W6-004
field: confidence
old: medium
new: medium_low
- from_findings:
  - L1-W6-004
reason: The row's one MEASURED near-side support is refuted (correction 4); the invoking stem crosses its opening seam (10:12, 10:13, 10:14) and the hearing stem crosses its closing seam (10:14, 10:16, 10:17, 10:18); W6-003 already holds the shared 10:13/10:14 seam at medium_low. Medium is not earned.

n: 6
row_id: W6-004
field: frontier_flag_considered
old: False
new: True
- from_findings:
  - L1-W6-004
reason: Goes with correction 5: every medium_low and low row of the batch carries the frontier flag true, and this seam is a frontier seam for the same reasons.

n: 7
row_id: W6-007
field: strongest_rejected_alternative
old: because the election noun of 11:5 is answered by the elect of 11:7 (MEASURED)
new: because the election stem stands in 11:5 and 11:7 (MEASURED), and the election of 11:7 takes up the remnant of 11:5 (INFERRED)
- from_findings:
  - L1-W6-006
reason: Class T-b and T-mix: 'is answered by' is a reading and cannot be MEASURED; the swept surface fact (the stem at 11:5 and 11:7) keeps MEASURED and the reading is split off as INFERRED.

n: 8
row_id: W6-007
field: boundary_rationale
old: and nowhere else in 11:1-11:10, which binds 11:5 to 11:7 across the bare question (MEASURED)
new: and nowhere else in 11:1-11:10 (MEASURED), which binds 11:5 to 11:7 across the bare question (INFERRED)
- from_findings:
  - PB-W6-002
reason: Same sentence pattern as L1-W6-006 in the same row: 'binds' is a reading (class T-b); the sweep result keeps MEASURED and the reading is tiered INFERRED.

n: 9
row_id: W6-006
field: device_notes
old: The remnant and election carry divided reception, reported neutrally and not adjudicated (INFERRED).
new: The remnant and election carry divided reception (ASSUMED), reported neutrally and not adjudicated (INFERRED).
- from_findings:
  - PB-W6-003
reason: Class R-4: 11:1-4 is not on the strategy's rule 7 list, so a claim of divided reception here goes beyond the strategy's words and is ASSUMED; it names no tradition.

n: 10
row_id: W6-008
field: strongest_rejected_alternative
old: SBLGNT reads a different particle there, which would loosen the join (EXTRACTED).
new: SBLGNT reads a different particle there (EXTRACTED), which would loosen the join (INFERRED).
- from_findings:
  - L2-W6-004
reason: Class T-mix: the witness difference is a pinned fact; 'would loosen the join' is a reading and is tiered INFERRED. The disclosure strategy §8 rule 5 asks for is already in the row.

n: 11
row_id: W6-008
field: device_notes
old: The reception of Israel's stumble and fullness is divided and is named here as metadata only, not adjudicated (INFERRED).
new: The reception of Israel's stumble and fullness is divided (ASSUMED) and is named here as metadata only, not adjudicated (INFERRED).
- from_findings:
  - PB-W6-004
reason: Class R-4: 11:11-15 is not on the strategy's rule 7 list; the claim of divided reception is ASSUMED and names no tradition.

n: 12
row_id: W6-010
field: boundary_rationale
old: That is an addressee change from the singular reader to a plural one, at the parent seam 11:24/11:25 graded A in strategy §5 (EXTRACTED).
new: That is an addressee change from the singular reader to a plural one (INFERRED), at the parent seam 11:24/11:25 graded A in strategy §5 (EXTRACTED).
- from_findings:
  - L2-W6-005
reason: Class T-mix: the addressee change is a grammatical reading (INFERRED); only the seam grade is the strategy's content (EXTRACTED).

n: 13
row_id: W6-011
field: device_notes
old: The 'all Israel' clause carries divided reception, whose readings belong to their traditions as metadata and are not adjudicated (INFERRED). No reception source is staged, and the source behind the 11:26-11:27 quotation is not staged either (UNAVAILABLE).
new: Strategy §8 rule 7 lists Israel in 11:25-32 as carrying divided reception (EXTRACTED); no reading is adopted here and none is adjudicated (INFERRED). The traditions that hold each reading are not named, because no reception source is staged (UNAVAILABLE). The source behind the 11:26-11:27 quotation is not staged either (UNAVAILABLE).
- from_findings:
  - L1-W6-008
reason: Class R (R-1, R-3, R-5): the division is the strategy's listing (EXTRACTED), 'belong to their traditions' with none named is removed, and the unnamed traditions are stated as UNAVAILABLE.

n: 14
row_id: W6-012
field: device_notes
old: Israel's place in 11:28-11:32 carries divided reception, named as metadata and not adjudicated (INFERRED). No reception source is staged (UNAVAILABLE).
new: Strategy §8 rule 7 lists Israel in 11:25-32 as carrying divided reception (EXTRACTED); no reading is adopted here and none is adjudicated (INFERRED). The traditions that hold each reading are not named, because no reception source is staged (UNAVAILABLE).
- from_findings:
  - L1-W6-009
reason: Class R (R-1, R-3): same form as correction 13 for the second row inside the listed passage.


## expected_rows_sha256_after
e993d05ca85c651f103a1b7aa44471480bdf938644cdf139354389932af3d599

## fixup_orders
(none)

## dismissed
(none)

## for_end_review
finding_id: L1-W6-002
lane: L1
what: unit_type of W6-002 (10:1-10:4), a row that holds a personal statement and an argument
why: A label question under strategy §6, which this lane does not hold; nothing measured changes with it (OW-40).

finding_id: L1-W6-005
lane: L1
what: whether the alla_lego formula at 10:18 and 10:19 is a family member, and how W6-005 names it
why: Inventory content I cannot read; a claim I cannot re-measure is not ruled into a correction.

finding_id: L1-W6-007
lane: L1
what: how W6-010 describes closing on the question of 11:24
why: Wording against a section of the strategy this lane cannot read; the parent seam fixes the row end either way (OW-40).

finding_id: L2-W6-001
lane: L2
what: W6-003 opens at a citation formula with gar (10:5) and rejects a rival because a citation formula opens no row
why: A weighing and wording question; the seam follows the strategy's disposition for 10:5-8 and is already medium_low and frontier (OW-40).

finding_id: L2-W6-006
lane: L2
what: W6-011 does not weigh the gar at 11:25 or the word link across 11:24/11:25
why: Completeness of argument at a hard boundary; wording only (OW-40).

finding_id: PB-W6-005
lane: PB
what: remaining sentences in W6 that join a reading verb to a MEASURED or EXTRACTED tag
why: A complete list needs a scripted sweep with the class T validator rule; no seam or byte fact depends on them.


## target_answers
target: 9-11 (9:5 punctuation; 9:6-29; 10:5-8; 11:25-27; 11:33-36)
- rows:
  - W6-001
  - W6-002
  - W6-003
  - W6-008
  - W6-009
  - W6-010
  - W6-011
  - W6-012
follows_disposition: True
- evidence:
  - 9:5 punctuation, 9:6-29 and 11:33-36 lie outside part W6 (W6 runs 9:30-11:32); nothing in W6 touches them.
  - 9:33/10:1: W6-001 (9:30-9:33) and W6-002 (10:1-10:4) both carry confidence medium_low with the frontier flag true, as the disposition expects for the C rival; after correction 1 the rival is stated as the strategy records it.
  - 10:5-8: W6-003 (10:5-10:13) holds 10:5 with its expositions in one row; no seam stands inside 10:5-10:8.
  - 11:11-24: W6-008 and W6-009 are medium_low and W6-010 is low, each with the frontier flag true; none is above the expected medium_low.
  - 11:25-27: W6-011 is 11:25-11:27, the quotation running through 11:27, and W6-012 opens at 11:28; P24's seam 11:24/11:25 is the row seam. After corrections 13 and 14 the 'all Israel' division is given as the strategy's listing with no reading adopted and no tradition named.


## verification
claim: all 23 pinned inputs of the brief match their sha256
how: work/s1_setup.py hashes each pinned path named in the brief: matched 23 of 23, no mismatch
result: confirmed

claim: row W6-004: the universal adjective of 10:11-10:13 stops at 10:13
how: work/t.py with work/c_w6.json, stem sweep over Rom_rp.txt 10:1-10:21: the stem stands at 10:4, 10:11, 10:12 (twice), 10:13, 10:16 and 10:18 and is absent from 10:14 and 10:15; Rom_sbl.txt agrees for 10:11-10:18
result: refuted

claim: the invoking stem crosses 10:13/10:14 and the hearing stem crosses 10:17/10:18
how: work/t.py with work/c_w6.json, stem sweeps over Rom_rp.txt: invoking stem at 10:12, 10:13 and 10:14; hearing stem at 10:14 (twice), 10:16, 10:17 (twice) and 10:18
result: confirmed

claim: the election stem stands at 11:5 and 11:7 and nowhere else in 11:1-11:10
how: work/t.py with work/c_w6.json, stem sweep over Rom_rp.txt 9:30-11:36: hits at 11:5, 11:7 and 11:28 only
result: confirmed

claim: RP and SBLGNT agree in the first two words of 10:14 and differ at the third
how: work/t.py with work/c_w6.json, first words of Rom_rp.txt 10:14 and Rom_sbl.txt 10:14 printed side by side; the SBLGNT third word carries a variant sign and a different ending
result: confirmed

claim: every Greek quotation in the W6 rows stands in the verse it cites
how: work/t.py greekcheck and citecheck on W6_rows.jsonl against Rom_rp.txt and Rom_sbl.txt: 159 Greek runs before a cite token, 0 outside the cited verse
result: confirmed

claim: every W6 row at medium_low or low carries frontier_flag_considered true, and W6-004 was the one medium row whose near-side support failed
how: work/t.py greekcheck confidence and frontier map over W6_rows.jsonl
result: confirmed

claim: apply_part_ruling.py takes this ruling's 14 corrections in order, each old matching exactly once, and prints the rows digest recorded in expected_rows_sha256_after
how: apply_part_ruling.py --part W6 --ruling work/draft_ruling_PB_W6.json --digest-only: rc 0, printed digest e993d05ca85c651f103a1b7aa44471480bdf938644cdf139354389932af3d599; b2.py's own in-memory application of the same corrections gives e993d05ca85c651f103a1b7aa44471480bdf938644cdf139354389932af3d599 (the same)
result: confirmed

claim: every Greek-script run in this deliverable is an exact substring of Rom_rp.txt or Rom_sbl.txt
how: work/b2.py: each Greek-script run of every string in the deliverable is searched in the two witness files (a run not found whole is searched piece by piece at its punctuation): 2 runs, 0 not found
result: confirmed


## unresolved_uncertainty
what: L2-W6-004 also cites a toolkit rule about arguing from neither witness alone; that rule is not among my inputs.
why_it_matters: Only the tier split was applied. If the rule asks more than disclosure, W6-008's rejected alternative may need a further change at the end review.

what: Class A and class N sweeps are the orchestrator's byte work and are not in these corrections.
why_it_matters: expected_rows_sha256_after is the digest of the landed rows with these 14 corrections only; if a sweep is applied first, the corrections must be re-run on the swept rows and the digest will differ.

what: The device inventory, pmarks_Rom.json and strategy sections 2 and 6 are not among my inputs.
why_it_matters: Findings that rest on them (L1-W6-002, L1-W6-005, L1-W6-007) are routed to the end review instead of being ruled on evidence I could not read.

what: Lowering W6-004 to medium_low is a judgement, not a measurement.
why_it_matters: It follows from a refuted MEASURED support and two stems crossing the row's seams; a round-2 BOSS may weigh the citation formulas at 10:15 and 10:16 differently.


## e19_selfreport
I ran no listing and no glob, and no existence check or recursive search: every file was opened by its exact path from the brief or under my own OUT, and each content search named one exact file. I opened no transcript, .output file or compaction summary.

## limit
one BOSS ruling on one part; candidate-only, non-authorizing research
