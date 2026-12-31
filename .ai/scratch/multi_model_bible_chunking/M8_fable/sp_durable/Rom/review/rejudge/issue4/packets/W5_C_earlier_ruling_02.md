# The earlier ruling (2 of 2)

## dismissed
finding_id: L1-W5-014
lane: L1
reason: Class ruling A: the attribution line is repaired by one sweep that is the orchestrator's byte work across all parts, and it is not a part order or a part correction. The finding is right about the line; it is closed here only because the class ruling has taken the remedy out of this ruling.


## for_end_review
finding_id: L1-W5-002
lane: L1
what: W5-001.device_notes: 'rP prints' should read 'RP prints' (both lenses give the same exact replacement).
why: A wording finding that changes no fact goes to the end review by this lane's brief.

finding_id: L1-W5-004
lane: L1
what: W5-002.device_notes: "sBLGNT's" should read "SBLGNT's" (both lenses give the same exact replacement).
why: A wording finding that changes no fact goes to the end review by this lane's brief.

finding_id: L1-W5-005
lane: L1
what: Whether W5-003 should stand at medium_low, as W5-002 does on their shared seam 8:27/8:28, now that the word link across that seam is recorded in both rows.
why: Both lenses raise it and L2 leaves it to the BOSS; no class ruling decides the confidence of a row with one weak ungraded edge and one graded-A edge.

finding_id: L1-W5-009
lane: L1
what: W5-004.device_notes: 'At 8:34 rP prints' should read 'RP prints' (both lenses give the same exact replacement).
why: A wording finding that changes no fact goes to the end review by this lane's brief.

finding_id: L1-W5-010
lane: L1
what: Whether W5-005 (8:35-8:39) should be typed diatribe_exchange, as its sibling W5-004 is, rather than argument.
why: The type's definition lives in strategy section 6, closed to this lane; a change of unit_type may bear on checks this lane cannot run.

finding_id: L2-W5-009
lane: L2
what: W5-001.device_notes: 'rP prints' should read 'RP prints'.
why: A wording finding that changes no fact goes to the end review by this lane's brief.

finding_id: L2-W5-010
lane: L2
what: W5-002.device_notes: "sBLGNT's" should read "SBLGNT's".
why: A wording finding that changes no fact goes to the end review by this lane's brief.

finding_id: L2-W5-011
lane: L2
what: W5-004.device_notes: 'At 8:34 rP prints' should read 'RP prints'.
why: A wording finding that changes no fact goes to the end review by this lane's brief.


## target_answers
target: 6-8 (7:7-25; 8:1 plus; 8:26-30 variants; 8:31-39 hymn)
- rows:
  - W5-001
  - W5-002
  - W5-003
  - W5-004
  - W5-005
follows_disposition: True
- evidence:
  - Only the 8:18-8:39 clauses of this target fall in part W5.
  - 8:17/8:18 (graded C): W5-001 is medium_low and says the C10 ceiling caps it at medium; the word link across that seam is now weighed against it (correction 1).
  - 8:26-30 variants: W5-002 and W5-003 disclose the difference verses and sign sites and leave the readings behind the signs UNAVAILABLE (both lenses checked them against the marks file; device_notes read by keyword).
  - 8:31-39: W5-004 and W5-005 lie inside P18 and no row crosses 8:30/8:31 or 8:39/9:1; the citation at 8:36 is row-internal (rationales read).
  - 8:31 opens P18 on a device-onset verse with no listed closure in 8:30; correction 9 installs the declared form of C1-R1 and removes the note that sent the question to MODEL.
  - No correction moves a seam, a span, a unit_type or a confidence.

target: 9-11 (9:5 punctuation; 9:6-29; 10:5-8; 11:25-27; 11:33-36)
- rows:
  - W5-006
  - W5-007
  - W5-008
  - W5-009
  - W5-010
follows_disposition: True
- evidence:
  - Only the 9:5 and 9:6-29 clauses of this target fall in part W5.
  - 9:5 punctuation: W5-006 reports the two readings, adopts neither and rests 9:5/9:6 on the amen in either reading; correction 11 removes the named traditions and the unequal weighting (class R).
  - 9:6-29 is one parent, P20, held by W5-007 to W5-010 with rows opening at 9:6, 9:14, 9:19 and 9:25; no single-row reading is used (spans read by s01).
  - Election readings: adjudicated nowhere and used for no seam. Lens L1 answered that the disposition is not met because two rows name no tradition; class ruling R decides the other way: no tradition is named in any row and each says why (corrections 7, 12, 13 and 15).
  - C1 inside P20: 9:14 opens after a citation end at 9:13, a listed closure; 9:19 is held on the verb both witnesses print (s05 tok), at medium_low with the frontier flag set; 9:25 opens on a dependent comparative and stands only because the disposition names it a row candidate (C1-R6), at medium_low with the link recorded against it (correction 17).
  - The edge 9:29/9:30 (graded C): W5-010 is medium_low and names the C10 ceiling; the carried row W6-001 (Rom.9.30-Rom.9.33, medium_low) opens after the citation end at 9:29, a listed closure, and the two rows give the same account of the seam (head of W6-001's rationale read).


## verification
claim: all 26 pinned inputs match the brief's digests
how: s01_setup.py: sha256 of each file's bytes by exact path
result: confirmed

claim: a word link crosses 8:17/8:18
how: s05_measure.py tok rp 8.17 -6:, tok rp 8.18 0:12 and 12:17: glory noun and second compound verb share a stem string; sufferings noun and first compound verb do not
result: confirmed

claim: the intercession verb of 8:26 returns at 8:27 (W5-002)
how: s05_measure.py tok rp 8.26 21:22 and tok rp 8.27 14:15; lex lemma 3553 and 3572 (extract lines 15081 and 15180, edition words, REPORTED): compound at 8:26, simplex at 8:27
result: refuted

claim: the knowledge verb stands at 8:26, 8:27 and 8:28 in both witnesses
how: s05_measure.py exact rp and sbl 8.18 8.30 oidamen,oiden: 8:22, 8:26, 8:27, 8:28 in each; lex lemma 3548, 3563, 3575 (extract lines 15076, 15171, 15239, edition words, REPORTED)
result: confirmed

claim: the aorist chain has two verbs in 8:29 and three in 8:30 (W5-003)
how: s05_measure.py tok rp 8.29 0:20 and tok rp 8.30 0:20: two forms in 8:29, six in 8:30 (three after a relative, three main verbs); the tense label was not re-read from the parse layer and stands at INFERRED
result: refuted

claim: the love stem list of W5-005 is complete for its stated sweep range 8:17-9:30
how: s05_measure.py stem rp 8.17 9.30 agap: 8:28, 8:35, 8:37, 8:39; stem egap: 9:13, 9:25 twice
result: refuted

claim: no edge of W5-008 rests on a difference between the witnesses
how: s05_measure.py tok rp 9.19 0:3 and tok sbl 9.19 0:3 cp: same three words, different order, SBLGNT inside signs U+2E02 and U+2E03; first word the same
result: refuted

claim: 9:25 opens on a comparative that follows the question of 9:24
how: s05_measure.py tok rp 9.25 0:2, tok sbl 9.25 0:2, ends rp 9.24 9.25 (9:24 endchar U+003B)
result: confirmed

claim: the near and far words of W5's rationales follow N-1
how: read of all ten rationales: near side is the text before the seam at onset and close alike
result: confirmed

claim: each of the thirteen evidence-ref entries of L2-W5-008 holds a reading under one tier word, and every corrected list item carries exactly one tier word
how: s05_measure.py field on W5-001 to W5-009 boundary_evidence_refs, read; s07_fix.py tiers on the ruling
result: confirmed

claim: every Greek run in every prose field of the ten W5 rows is a substring of a witness verse line, and every cited quotation stands in its cited verse
how: s03_part.py W5: 0 misses
result: confirmed

claim: the corrections apply and give the expected rows digest
how: s06_build.py W5 (the applier's own rule), then apply_part_ruling.py --part W5 --digest-only
result: confirmed

claim: every Greek-script run in this deliverable is an exact substring of a verse line of Rom_rp.txt or Rom_sbl.txt
how: s06_build.py: 4 Greek runs tested against the two witness files (0 sub-pieces tested where a run joined two quotations across punctuation); every Greek string entered through a copy placeholder from the rows, a lens file or a witness line, none was typed
result: confirmed


## unresolved_uncertainty
what: The part validator was not run on the corrected rows (this lane may not run it). The C1-R1 statement at 8:31, the class R notes and the thirteen re-tiered entries are text it has not seen.
why_it_matters: The applier's digest proves the corrections apply as written, not that the validator stays green.

what: Correction 12 states that book_strategy_Rom.md section 8 rule 7 lists the election readings of 9:6-29 as divided (EXTRACTED). The strategy is closed to this lane; the statement rests on lens L1's citation of that rule and on the target's own wording.
why_it_matters: If rule 7 does not list it, the tier word of that clause is ASSUMED, by class ruling R-4.

what: That 9:25 is named a row candidate by the section 7 disposition, which is what lets W5-010 open on a dependent comparative (C1-R6), is taken from both lenses' concordant reports.
why_it_matters: If the disposition does not name 9:25, C1-R6 asks for a merge of W5-009 and W5-010 into 9:19-9:29, which needs a writer; both rows record that rival.

what: W5-009 names an addressee change as the closure before 9:19. The change is the turn to the objector in 9:19 itself; the row also rests the seam on the verb both witnesses print and holds medium_low with the frontier flag set, which is what C1-R4 asks where no listed closure stands before.
why_it_matters: Whether a change of addressee that begins in the onset verse counts as a listed closure before it is not decided by this ruling; the row meets C1-R4 either way.

what: The lexeme keys and parse codes the lenses cite were not re-read: this lane's reader shows the edition word of a lemma line and the alignment flag of a parsing line only. The claims installed rest on the witness tokens and on those edition words.
why_it_matters: The tense label of 8:29-8:30 and the person of the 9:19 verb stand at INFERRED in the rows for that reason.

what: L1-W5-005 (confidence of W5-003) and L1-W5-010 (unit_type of W5-005) are routed to the end review without a ruling on the merits.
why_it_matters: Neither is a false fact, and each touches fields whose checks this lane cannot run.

what: Six lens findings are miscased sigla with exact replacements (rP, sBLGNT's, At 8:34 rP).
why_it_matters: Routed to the end review as wording under OW-40; they could be applied by exact correction if the orchestrator prefers.

what: The rows' rationales put some grammatical descriptions under (EXTRACTED) beside a quotation (for example 'a first-person judgment joined by gar' in W5-001); only the evidence-ref entries the lens listed are re-tiered.
why_it_matters: No lens gave exact corrections for the prose, and a sweep of it is not an exact correction this lane can write.

what: The rows' MEASURED claims cite writer-private scripts (w5_sweep.py, gen_w5.py) that are not pinned; this lane re-measured only the claims its corrections touch.
why_it_matters: Both lenses note the same limit.

what: Of each lens deliverable the findings, summary, target answers and unresolved uncertainty were read whole (evidence items over 300 characters to that length, the class finding L2-W5-008 whole); rows_checked, tool_runs and lexical_lines_cited were not read. Of each row boundary_rationale was read whole; other fields by keyword scan and by the script's Greek check.
why_it_matters: The brief says READ whole; a defect that lives only in an unread section is not ruled here.


## e19_selfreport
I ran no listing and no glob. Every file was opened by its exact path from the brief or by a path this lane wrote under its own OUT; no tool call named a directory or carried a wildcard.

## limit
one BOSS ruling on one part; candidate-only, non-authorizing research

## From the earlier whole-book ruling, what names a passage of this part
  [1]
    question_id: BQ2
    what: unit_type of W6-007 beside W8-008 and W2-005 (catena inside an argument); of W5-005 and W6-004 beside W5-004 (a question with its answer); the confidence of W5-007 (high) beside W5-008 and W6-011 (medium); the spread of the scale between writers (W9 has no medium_low row; W5 has two of the six high rows).
    why: Labels and calibration are readings; like rows should carry like labels or a stated reason, and no part BOSS could see across parts.
  [2]
    question_id: BQ2
    what: W5-009 names as its C1 closure an addressee change that begins in its own first verse, 9:19, as W6-011 does at 11:25 (already listed from the PBB_B amendment report): whether such a change is the closure of the row before under C1-R2.
    why: Both rows tier it INFERRED and both were accepted, so they are treated alike; the weighing is one question for both.
  [3]
    question_id: BQ5
    what: W5-009.device_notes presupposes scriptural wording behind the potter image, and W6-004.boundary_rationale calls 10:13 an unformulated promise; W1-008 and W7-006 show the form that states the question openly.
    why: Tier and wording: the implied source is shown by no staged file.
