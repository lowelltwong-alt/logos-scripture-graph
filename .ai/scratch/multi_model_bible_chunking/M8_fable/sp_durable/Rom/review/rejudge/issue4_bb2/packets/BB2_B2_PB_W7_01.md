# Part ruling PB_W7, whole (1 of 1)

## attempt_id
rom_review_pbb_b_a1

## execution_id
rom_review_pbb_b_a1#e1

## book
Rom

## lane
PB

## part
W7

## model_ordered
a-model

## rows_file
path: Rom/writer/W7_rows.jsonl
sha256: cce5ce5150bb7699e98664b3a299e11e7f797dd1bba0107324b34f77c6c5ef22

## lens_inputs
lane: L1
path: Rom/review/landed/lens_L1_W7.json
sha256: 26352ea9ec19cc2ccd0d3cfd916aa51f3a79e85c552bce3ce57118c139f0b40d

lane: L2
path: Rom/review/landed/lens_L2_W7.json
sha256: caee13e93fa9e4094ef9bd2f8df4ea2a58811947512fae671721e7179eafe53d


## verdict
ACCEPT_WITH_CORRECTIONS

## rulings
finding_id: L1-W7-001
lane: L1
disposition: correction
ref: 1
reason: Upheld and re-measured: participle endings stand at 12:14 (one) and 12:15 (two), in oblique cases; only the nominative plural endings are absent there.

finding_id: L1-W7-002
lane: L1
disposition: correction
ref: 3
reason: Upheld: the same refuted claim in W7-005's signal list.

finding_id: L1-W7-003
lane: L1
disposition: correction
ref: 4
reason: Upheld: the near side of 12:16/12:17 was not stated. It is now stated with the measured inclusio that carries the seam (class S6-d).

finding_id: L1-W7-004
lane: L1
disposition: correction
ref: 8
reason: Upheld: a reading of 12:20 as continued scriptural wording was tiered MEASURED, and the witnesses differ at the connective.

finding_id: L1-W7-005
lane: L1
disposition: correction
ref: 5
reason: Upheld: 'returns' is wrong against 12:20's imperatives, 'the writer's own voice' fixes a quotation extent, and 'answer' was MEASURED. Corrections 5, 6 and 7.

finding_id: L1-W7-006
lane: L1
disposition: correction
ref: 9
reason: Upheld under class R: 13:1-7's reception note is re-tiered to the strategy's listing and report.

finding_id: L1-W7-007
lane: L1
disposition: correction
ref: 10
reason: Upheld in substance; the tier is the class ruling's (R-4, ASSUMED), which supersedes the lens's proposed text.

finding_id: L1-W7-008
lane: L1
disposition: correction
ref: 11
reason: Upheld: a grammatical label carried under a quotation's tag (class T-a).

finding_id: L1-W7-009
lane: L1
disposition: dismissed
ref: null
reason: The seams inside 12:9-12:21 meet class S6-d on the bytes: the evil stem stands at 12:17 and 12:21 only within 12:9-12:21 in both witnesses, so the inclusio opens at W7-006's first verse and closes at its last; W7-005 is low and W7-006 medium_low, neither high; and with correction 4 both sides of the opening edge are stated. No seam moves.

finding_id: L1-W7-010
lane: L1
disposition: correction
ref: 12
reason: Upheld: a reading carried under a quotation's tag (class T-b).

finding_id: L2-W7-001
lane: L2
disposition: correction
ref: 1
reason: Same defect as L1-W7-001, confirmed from the staged parsings (one accusative participle at 12:14, two genitive participles at 12:15).

finding_id: L2-W7-002
lane: L2
disposition: correction
ref: 3
reason: Same defect as L1-W7-002.

finding_id: L2-W7-003
lane: L2
disposition: correction
ref: 2
reason: Upheld: the quoted clause of 12:13 is headed by an accusative, not a dative; the verse opens the fourth verse-initial article form of the run.

finding_id: L2-W7-004
lane: L2
disposition: for_end_review
ref: null
reason: Whether the closing formula of 11:36 is a member of the DOXOLOGY family is device-inventory content, which is not among my inputs; the row's seam rests on the amen and the plan's parent seam either way.

finding_id: L2-W7-005
lane: L2
disposition: correction
ref: 11
reason: Same defect as L1-W7-008.

finding_id: L2-W7-006
lane: L2
disposition: correction
ref: 4
reason: Upheld: participles resume at 12:17, so form does not mark 12:16/12:17; the row now says so and rests the seam on the measured inclusio.

finding_id: L2-W7-007
lane: L2
disposition: for_end_review
ref: null
reason: W7-003's ground for rejecting its rival does not discriminate between the candidates, but the seam 12:2/12:3 is the strategy's own rival seam and is held at medium_low with the frontier flag. A weighing and wording question.

finding_id: PB-W7-001
lane: PB
disposition: for_end_review
ref: null
reason: Neither lens flagged them and this lane did not sweep every sentence: other sentences in W7-002, W7-008 and W7-009 put a reading verb under a MEASURED or EXTRACTED tag, and several MEASURED tags mark slices cut by script rather than sweeps.


## corrections_in_order
n: 1
row_id: W7-004
field: boundary_rationale
old: 12:14 and 12:15 carry no participle ending (MEASURED)
new: 12:14 and 12:15 carry no nominative plural participle ending (MEASURED); the participles they do carry stand in oblique cases, an accusative at 12:14 and two genitives at 12:15 (INFERRED)
- from_findings:
  - L1-W7-001
  - L2-W7-001
reason: The row's MEASURED claim is refuted as written: 12:14 has one participle and 12:15 has two, in oblique cases. What the sweep shows is the absence of the nominative plural endings that run through 12:9-12:13 and 12:16-12:19. The fact is restated as measured and the case labels are tiered INFERRED (class T-a).

n: 2
row_id: W7-004
field: boundary_rationale
old: , the last of the dative-headed run (MEASURED)
new: , in the last verse of the run 12:10-12:13, whose four verses each open on an article form in RP by the review's sweep (MEASURED), dative by form (INFERRED); the quoted clause itself is headed by an accusative article (INFERRED)
- from_findings:
  - L2-W7-003
reason: The quoted closing clause of 12:13 is headed by an accusative, so it is not itself a member of the dative-headed run; the verse is. The measured surface fact is the verse-initial article forms; the case label is a grammatical category and is tiered INFERRED (class T-a).

n: 3
row_id: W7-005
field: observed_substrate_signals
- old:
  - imperatives 12:14, 12:16 (MEASURED)
  - no participle endings 12:14-12:15 (MEASURED)
  - sbl_variant_sites 12:14, 12:15 (EXTRACTED)
  - rp_sbl_differences 12:14, 12:15 (EXTRACTED)
- new:
  - imperatives 12:14, 12:16 (MEASURED)
  - no nominative plural participle endings 12:14-12:15 (MEASURED)
  - sbl_variant_sites 12:14, 12:15 (EXTRACTED)
  - rp_sbl_differences 12:14, 12:15 (EXTRACTED)
- from_findings:
  - L1-W7-002
  - L2-W7-002
reason: Same refuted claim as correction 1, in the neighbouring row's signal list: 12:14-12:15 do carry participle endings, in oblique cases.

n: 4
row_id: W7-006
field: boundary_rationale
old: Onset: 12:17 opens
new: Onset, near side: 12:16 ends on a finite second-person plural imperative after three nominative participles (INFERRED), and nominative participles resume at 12:17, so form does not mark the seam (INFERRED); the seam rests on the evil stem, which stands at 12:17 and 12:21 and nowhere else in 12:9-12:21 in either witness (MEASURED), an inclusio (INFERRED). Onset, far side: 12:17 opens
- from_findings:
  - L1-W7-003
  - L2-W7-006
reason: Class S6-d asks a row that opens inside 12:9-12:21 to state both sides of its opening edge and to rest on a measured strategy §8 rule 3 signal. The near side was missing. The inclusio is measured: the stem stands at the row's first and last verse and nowhere else in the parent, in both witnesses.

n: 5
row_id: W7-006
field: boundary_rationale
old: returns to the second-person singular imperative in the writer's own voice,
new: continues the second-person singular imperative of 12:20, in the argument's own voice on either extent of the 12:19-20 quotation (INFERRED),
- from_findings:
  - L1-W7-005
reason: 12:20 already carries second-person singular imperatives, so 12:21 does not return to them; and the phrase 'the writer's own voice' decided where the quotation of 12:19-20 ends. The wording now holds on either extent (strategy §8 rule 4).

n: 6
row_id: W7-006
field: boundary_rationale
old: its evil and good stems answer 12:17 and 12:9 (MEASURED)
new: its evil and good stems stand also at 12:17 and at 12:9 (MEASURED)
- from_findings:
  - L1-W7-005
reason: Class T-b: 'answer' is a reading and cannot be MEASURED; the swept fact is where the stems stand.

n: 7
row_id: W7-006
field: boundary_evidence_refs
- old:
  - rp:Rom.12.17 (asyndetic prohibition, evil stem opens) (MEASURED)
  - rp:Rom.12.19 (CITATION formula gegraptai gar, legei kyrios) (EXTRACTED)
  - rp:Rom.12.20 (RP inferential connective) (EXTRACTED)
  - sbl:Rom.12.20 (SBLGNT contrastive connective inside a sign span) (EXTRACTED)
  - rp:Rom.12.21 (antithesis closes in the writer's own voice) (INFERRED)
  - rp:Rom.13.1 (asyndetic imperative on a new subject) (INFERRED)
- new:
  - rp:Rom.12.17 (asyndetic prohibition, evil stem opens) (MEASURED)
  - rp:Rom.12.19 (CITATION formula gegraptai gar, legei kyrios) (EXTRACTED)
  - rp:Rom.12.20 (RP inferential connective) (EXTRACTED)
  - sbl:Rom.12.20 (SBLGNT contrastive connective inside a sign span) (EXTRACTED)
  - rp:Rom.12.21 (antithesis closes in the argument's own voice) (INFERRED)
  - rp:Rom.13.1 (asyndetic imperative on a new subject) (INFERRED)
- from_findings:
  - L1-W7-005
reason: Goes with correction 5: the evidence entry carried the same phrase.

n: 8
row_id: W7-006
field: strongest_rejected_alternative
old: 12:20 continues the scriptural wording of 12:19 with a connective in both witnesses (MEASURED)
new: 12:20 opens on a connective in each witness, the two quoted in the rationale (MEASURED), which ties it to 12:19 whether its wording is a second quotation or the argument's application (INFERRED)
- from_findings:
  - L1-W7-004
reason: The witnesses open 12:20 on different connectives, and whether 12:20 continues the scriptural wording is a reading (class T-b). The measured fact is the connective in each witness; the tie is tiered INFERRED and decides no quotation extent.

n: 9
row_id: W7-007
field: device_notes
old: 13:1-7 carries divided political-theological reception and an interpolation theory (INFERRED); both are metadata, reported and not adjudicated, and move no seam (INFERRED).
new: Strategy §8 rule 7 lists 13:1-7 as carrying divided reception (EXTRACTED); strategy §7 names an interpolation theory and a political-theology reception for it (REPORTED). The traditions that hold each reading are not named, because no reception source is staged (UNAVAILABLE). Both are metadata, reported and not adjudicated, and move no seam (INFERRED).
- from_findings:
  - L1-W7-006
reason: Class R (R-1, R-2, R-3): the listing is the strategy's (EXTRACTED), the description in the strategy's own terms is REPORTED with its section named, and the unnamed traditions are UNAVAILABLE.

n: 10
row_id: W7-002
field: device_notes
old: The cultic vocabulary of 12:1 (sacrifice, spiritual service) carries divided reception (INFERRED)
new: The cultic vocabulary of 12:1 (sacrifice, spiritual service) carries divided reception (ASSUMED)
- from_findings:
  - L1-W7-007
reason: Class R-4: 12:1 is not on the strategy's rule 7 list, so the claim goes beyond the strategy's words and is ASSUMED. The lens's own replacement text is superseded by the class ruling and is not applied as written.

n: 11
row_id: W7-009
field: boundary_rationale
old: draws the first-person plural hortatory '
new: draws the first-person plural hortatory (INFERRED) '
- from_findings:
  - L1-W7-008
  - L2-W7-005
reason: Class T-a: the mood and person label is a grammatical category and needs its own INFERRED tag; the quoted bytes keep theirs.

n: 12
row_id: W7-003
field: boundary_rationale
old: Close: 12:8 ends the list of gifts, RP '
new: Close: 12:8 ends the list of gifts (INFERRED), RP '
- from_findings:
  - L1-W7-010
reason: Class T-b: 'ends the list' is a reading and was carried under the quotation's tag; it is tiered INFERRED.


## expected_rows_sha256_after
90e257d133aafa1a9e9765f14823a5cf599fc12b09805b70b2b936e42e7900b2

## fixup_orders
(none)

## dismissed
finding_id: L1-W7-009
lane: L1
reason: The seams inside 12:9-12:21 meet class S6-d on the bytes: the evil stem stands at 12:17 and 12:21 only within 12:9-12:21 in both witnesses, so the inclusio opens at W7-006's first verse and closes at its last; W7-005 is low and W7-006 medium_low, neither high; and with correction 4 both sides of the opening edge are stated. No seam moves.


## for_end_review
finding_id: L2-W7-004
lane: L2
what: the family membership W7-001 gives the closing formula of 11:36
why: Inventory content this lane cannot read; no seam depends on it.

finding_id: L2-W7-007
lane: L2
what: the ground on which W7-003 rejects its rival at 12:2/12:3
why: Wording and weighing only; the seam and its confidence follow the disposition (OW-40).

finding_id: PB-W7-001
lane: PB
what: remaining reading verbs under MEASURED or EXTRACTED in W7, and the tier of script-cut slices
why: A complete list needs a scripted sweep with the class T validator rule; no seam or byte fact depends on them.


## target_answers
target: 9-11 (9:5 punctuation; 9:6-29; 10:5-8; 11:25-27; 11:33-36)
- rows:
  - W7-001
follows_disposition: True
- evidence:
  - Only 11:33-36 of this target lies in part W7. W7-001 is 11:33-11:36, the whole of parent P25, a doxology row that ends on the amen of 11:36.
  - The row says the quotations at 11:34-35 carry no formula and that a formula census cannot find them (UNAVAILABLE), as the disposition states.
  - Its high confidence rests on the parent seams and the amen, not on a reading; the family membership of the closing formula is sent to the end review (L2-W7-004).

target: 12:1-15:13 (13:1-7; 14:1-15:13)
- rows:
  - W7-002
  - W7-003
  - W7-007
  - W7-008
  - W7-009
follows_disposition: True
- evidence:
  - 12:2/12:3: W7-002 (12:1-12:2) and W7-003 (12:3-12:8) are both medium_low with the frontier flag true, as expected for the rival seam.
  - 13:1-7: W7-007 is 13:1-13:7, the whole of parent P28, opening on the asyndetic onset and the new subject; its confidence is medium. After correction 9 the interpolation theory and the political-theology reception are given as the strategy's report, with no tradition named and no seam resting on them.
  - 13:10/13:11: W7-008 (13:8-13:10) and W7-009 (13:11-13:14) are both medium_low with the frontier flag true, as expected for the rival seam.
  - 14:1-15:13 lies in part W8.


## verification
claim: all 23 pinned inputs of the brief match their sha256
how: work/s1_setup.py hashes each pinned path named in the brief: matched 23 of 23, no mismatch
result: confirmed

claim: rows W7-004 and W7-005: 12:14 and 12:15 carry no participle ending
how: work/t.py with work/c_w7.json, ending sweeps over Rom_rp.txt and Rom_sbl.txt 12:9-12:21: oblique participle endings stand at 12:14 (one) and 12:15 (two) in both witnesses; the staged parsing lines 5455, 5463 and 5467 (rp) give an accusative plural participle at 12:14 and two genitive plural participles at 12:15
result: refuted

claim: nominative plural participle endings are absent from 12:14-12:15 and present on both sides
how: work/t.py with work/c_w7.json: endings at 12:9, 12:10, 12:11 (twice), 12:12 (three), 12:13 (twice), 12:16 (three), 12:17 (twice), 12:18 and 12:19 in both witnesses, none at 12:14 or 12:15
result: confirmed

claim: the evil stem stands at 12:17 and 12:21 and nowhere else in 12:9-12:21, in both witnesses
how: work/t.py with work/c_w7.json, stem sweep over Rom_rp.txt and Rom_sbl.txt 12:9-12:21: 12:17 (twice) and 12:21 (twice) only
result: confirmed

claim: the good stem stands at 12:9 and 12:21
how: work/t.py with work/c_w7.json, stem sweep over Rom_rp.txt 12:9-12:21: hits at 12:9 and 12:21
result: confirmed

claim: RP 12:10, 12:11, 12:12 and 12:13 each open on an article form, and the last clause of 12:13 is headed by a different article form
how: work/t.py with work/c_w7.json, first and last words of Rom_rp.txt 12:10-12:13 printed
result: confirmed

claim: 12:20 opens on a different connective in each witness
how: work/t.py with work/c_w7.json, first words of Rom_rp.txt 12:20 and Rom_sbl.txt 12:20 printed; the SBLGNT opening stands inside a variant sign pair
result: confirmed

claim: every Greek quotation in the W7 rows stands in the verse it cites
how: work/t.py citecheck on W7_rows.jsonl against Rom_rp.txt and Rom_sbl.txt: 86 Greek runs before a cite token, 0 outside the cited verse
result: confirmed

claim: apply_part_ruling.py takes this ruling's 12 corrections in order, each old matching exactly once, and prints the rows digest recorded in expected_rows_sha256_after
how: apply_part_ruling.py --part W7 --ruling work/draft_ruling_PB_W7.json --digest-only: rc 0, printed digest 90e257d133aafa1a9e9765f14823a5cf599fc12b09805b70b2b936e42e7900b2; b2.py's own in-memory application of the same corrections gives 90e257d133aafa1a9e9765f14823a5cf599fc12b09805b70b2b936e42e7900b2 (the same)
result: confirmed

claim: every Greek-script run in this deliverable is an exact substring of Rom_rp.txt or Rom_sbl.txt
how: work/b2.py: each Greek-script run of every string in the deliverable is searched in the two witness files (a run not found whole is searched piece by piece at its punctuation): 0 runs, 0 not found
result: confirmed


## unresolved_uncertainty
what: Class A and class N sweeps are the orchestrator's byte work and are not in these corrections.
why_it_matters: expected_rows_sha256_after is the digest of the landed rows with these 12 corrections only; if a sweep is applied first, the corrections must be re-run on the swept rows and the digest will differ.

what: The case labels in corrections 1 and 2 are tiered INFERRED although the staged parsings support them at REPORTED.
why_it_matters: A fact tiered below its evidence is not a defect under class T; the end review may raise the tier and cite the parsing product.

what: The device inventory is not among my inputs.
why_it_matters: L2-W7-004 (family membership of the closing formula at 11:36) could not be re-measured and goes to the end review.

what: Whether 12:20 is a second quotation or the argument's application is left open.
why_it_matters: Corrections 5 and 8 are worded to hold on either extent; a staged quotation source could settle it later, and no seam rests on it.


## e19_selfreport
I ran no listing and no glob, and no existence check or recursive search: every file was opened by its exact path from the brief or under my own OUT, and each content search named one exact file. I opened no transcript, .output file or compaction summary.

## limit
one BOSS ruling on one part; candidate-only, non-authorizing research
