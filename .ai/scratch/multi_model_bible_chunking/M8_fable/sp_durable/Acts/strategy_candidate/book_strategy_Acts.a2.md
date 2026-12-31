# Acts book strategy (Phase 0, lane S, attempt acts_strategy_a1, execution acts_strategy_a1#e1)

Face: WEB. Witnesses (OW-31): RP (Robinson-Pierpont Byzantine Textform) is primary, SBLGNT secondary, and the WEB is the English face. Model: claude-opus-5-5. grader_role: controlling agent, grader_fallback (OW-25), a recorded downgrade from the Fable role, not an equivalence. Authority: OW-48.

Version a2 (lane A2, attempt acts_strategy_a2_a1, execution #e2, 2026-12-09; fix-up round 1 under OW-40): a1 corrected by the 18 exact corrections of blind checks C1 (8) and C2 (10), each applied by make_a2_acts.py from the check's own JSON and count-asserted; by working answers on C1 D01, D08 and D11 and C2 A, B, E and H; and by C2's rivals, frame changes inside parents and omitted regions. Working answers are claude-opus-5-5 as a recorded grader_fallback (OW-25), not Fable's ruling. No parent seam and no part boundary moved.

Evidence tiers (OW-18):
- MEASURED: computed here by a named lane-S script from the pinned files (s03_measure.py, s04_more.py, s05_shifts.py, gen_strategy.py). In a2, a claim marked "MEASURED by measure_a2_acts.py" was re-made by lane A2's own script from the pinned witness files, pmarks_Acts.json and the plan (C1 D08); a claim naming a lane-S script keeps that name, and lane S's scripts are not pinned to lane A2.
- EXTRACTED: read from a staged inventory.
- REPORTED: stated by a carrier that did not measure it.
- INFERRED: my reasoning on the above.
- ASSUMED and UNAVAILABLE: as the method record defines them.

Every Greek or English quotation below is sliced by gen_strategy.py from the pinned witness files and re-checked against them before the file was written: 140 slices were checked, and none is typed.

Predecessor books appear only as lineage. John's strategy is the model of form, and Romans is the lineage of the ported tools. No figure of theirs is an Acts fact (E-65).

## §1 Objective and shape

Objective: a parent spine for Acts that writers can row without straddling a parent seam. Every parent seam is driven by the narrator's own frame changes, every witness difference is disclosed and never decided, and every contested closure is left inside a parent so that the rows argue it from both sides.

**Adopted: the notice-panel frame over an episode spine.** The book is read as six panels: I 1:1-6:7 (185 verses); II 6:8-9:31 (138 verses); III 9:32-12:24 (114 verses); IV 12:25-16:5 (126 verses); V 16:6-19:20 (117 verses); VI 19:21-28:31 (324 verses). Each interior panel ends on a notice of one of two fixed forms, found in both staged witnesses (MEASURED, s03):
- the word grows: λόγος with ηὔξανεν in one verse, at 6:7, 12:24 and 19:20;
- the churches: a μὲν οὖν notice with the churches as subject, at 9:31 and 16:5. RP reads the plural at both; SBLGNT reads the singular at 9:31.

The verse after each of the five carries an independent onset, and an RP pilcrow stands on each of those verses (EXTRACTED): 6:8 (a new subject), 9:32 (Ἐγένετο δέ with Peter's travel), 12:25 (a travel notice), 16:6 (a travel notice) and 19:21 (Paul's resolve).

The frame is a seam source only at these five closures. Inside a panel, parents are cut where the narrator changes time, place, cast or audience (§5).

Weaknesses of the adopted frame, recorded:
- **The selection is mine.** It takes five of eleven growth or number notice verses. The eleven are 2:41, 2:47, 4:4, 5:14, 6:7, 9:31, 11:21, 11:24, 12:24, 16:5 and 19:20 (MEASURED by measure_a2_acts.py: the union of the growth-formula and churches sweeps with the stem sweeps προσετ-, ἐπληθυν- and ἀριθμ- over RP gives these eleven and four more; that 5:36, 7:17, 10:48 and 13:36 are false hits is INFERRED). My criterion is that the word or the churches stand as subject, not a local count of converts. That criterion is INFERRED; the text does not announce it.
- **The sixth is not a notice.** The hardness entry's sixth notice, 28:31, carries no growth formula: it ends on ἀκωλύτως (MEASURED by measure_a2_acts.py: the last skeleton word of RP 28:31). It closes by position as the book's last verse, so "six growth notices" (REPORTED) is five formula notices plus the ending.
- **The panels are unequal.** Panel VI is far longer than the rest (MEASURED, s03).
- **12:25 is contested.** The rival puts it at the end of panel III (12:25/13:1): the stem διακονι- at 11:29 and 12:25 (MEASURED by measure_a2_acts.py; it also stands at 1:17, 1:25, 6:1, 6:4, 20:24 and 21:19) is read as an inclusio with the famine mission (INFERRED), and 13:1 opens a new place and cast list, RP 13:1 «Ἦσαν δέ τινες ἐν Ἀντιοχείᾳ». Both staged witnesses read εἰς Ἱερουσαλήμ, punctuated differently: RP 12:25 «Βαρνάβας δὲ καὶ Σαῦλος ὑπέστρεψαν εἰς» against SBLGNT 12:25 «Βαρναβᾶς δὲ καὶ Σαῦλος ὑπέστρεψαν, ⸀εἰς Ἰερουσαλὴμ». Punctuation is the edition's and decides nothing. The working answer keeps 12:24/12:25, and the question goes to Fable.

**Rivals tested** (detail and verdicts in report.json tested_shapes):
- **Geographic (1:8).** "Judea and Samaria" stands as a phrase only at 1:8 and 8:1 (9:31, a panel notice, also names both, with Galilee between), and ἐσχάτου τῆς γῆς (WEB "uttermost parts of the earth") occurs only at 1:8 and 13:47 (MEASURED by measure_a2_acts.py, as are the WEB phrase and the three RP verses naming both regions). As a seam source it fixes only the 8:1-4 region, and the adopted 8:3/8:4 seam agrees with it. 13:47 lies inside a speech, and Jerusalem stays a scene after chapter 8. Verdict: RECORDED as a programme; it adds no seam.
- **Two protagonists (Peter 1-12, Paul 13-28).** Peter's name tokens fall in chapters 1-5, 8-12 and once in 15; Saul's or Paul's from chapter 7 on; "Paul" appears first in chapter 13 (MEASURED, s03). Chapters 8-12 overlap, and the hinge is the region 12:24-13:4, which holds the adopted seam. Verdict: RECORDED as a grouping.
- **Journeys.** 14:28/15:1, 15:35/15:36 and 21:16/21:17 carry their own onsets and are parent seams here. 18:22/18:23 falls inside one itinerary (18:18-23), whose next strong onset is 18:24 (a new character and place), so it stays inside P26 for the rows. 13:3/13:4 resumes the sending: RP 13:4 «Οὗτοι μὲν οὖν,». It stays inside P17. The text numbers no journeys. Verdict: PARTLY ADOPTED.
- **Speech-keyed.** 23 verses carry a fixed vocative address (EXTRACTED), and only one stands at a parent start, 28:17 (MEASURED by measure_a2_acts.py against the plan's parent starts). Keying parents to speeches would cut speeches from their frames. Verdict: REJECTED for parents; used for rows (C3).
- **First-person plural (a text feature, not a shape).** Narrator first-person plural runs at 16:10-17, 20:5-15, 21:1-18 and 27:1-28:16 (REPORTED: lane S's s03 hits, a script not pinned to lane A2; check C1's we_overlay reports the same four runs; narrator use INFERRED). At 20:7 RP reads "the disciples" where SBLGNT reads the pronoun (MEASURED by measure_a2_acts.py). The onsets coincide with parent starts only at 21:1 and 27:1, and the ends with a parent end only at 28:16. Each of those seams rests on its own onset signal (§5). The other edges (16:10, 16:17, 20:5, 20:15, 21:18) fall inside parents. Source theories about these sections are metadata (§4).

Result: 41 parents and 12 parts, tiling 1004 WEB verses (MEASURED by gen_strategy.py from acts_lib.WEB_VERSES and re-summed by the validator). No parent crosses a panel closure.

## §2 Device matrix

All counts are EXTRACTED from acts_device_inventory.json (the citation_sweep_constants pair lists, RP face). The inventory holds 85 formulae, of which the *_control and romans_control sets bound the devices from outside and are never constants.

| family | RP verses | count | use in this strategy |
|---|---|---|---|
| SPEECH_ADDRESS | 1:11 1:16 2:14 2:22 2:29 2:37 3:12 5:35 7:2 7:26 13:15 13:16 13:26 13:38 15:7 15:13 17:22 19:35 21:28 22:1 23:1 23:6 28:17 | 23 | row-onset hypothesis for a speech, taken with its narrative introduction; opens no parent alone |
| GROWTH_NOTICE | 6:7 12:24 19:20 | 3 | closing hypothesis; under the working rule it closes the parent it ends (all three do) |
| SUMMARY_NOTICE | 2:41 5:14 6:7 9:31 11:24 12:24 13:36 16:5 | 8 | closing hypothesis; membership defect reported (13:36 in, 2:47 out; see phase0_defects) |
| NARRATIVE_TRANSITION | 1:6 1:9 1:18 2:41 2:43 4:5 5:7 5:41 6:1 7:26 8:1 8:4 8:25 9:19 9:31 9:32 9:37 9:43 10:9 10:10 10:23 10:24 11:19 11:26 12:5 13:4 14:1 14:3 14:20 15:3 15:30 16:5 16:11 16:16 17:12 17:17 17:30 19:1 19:23 19:32 19:38 19:41 20:7 20:15 20:36 21:8 21:18 22:6 22:17 22:30 23:9 23:11 23:18 23:22 23:31 23:32 25:4 25:6 26:4 26:9 28:5 28:8 28:17 | 63 | onset hypothesis; corroborates a frame change, never proves one; ταῦτα εἰπών can close |
| CITATION | 1:20 2:16 2:25 2:34 7:42 7:48 13:35 15:15 23:5 28:25 | 10 | sub-unit evidence inside a speech; never an opening alone |
| SPIRIT_FILLING | 2:4 4:8 4:31 13:9 | 4 | texture only |
| WITNESS | 1:8 2:32 3:15 5:32 7:58 10:39 13:31 | 7 | texture only |
| RESURRECTION_KERYGMA | 2:24 2:32 3:15 4:10 10:40 13:30 13:37 | 7 | texture only |
| VISION | 9:10 9:12 10:3 | 3 | texture only |
| ANGEL | 7:30 12:7 12:23 27:23 | 4 | texture only |

Lane S sweeps (MEASURED by s03_measure.py; skeleton match over RP and SBLGNT):

- growth formula (λόγος with ηὔξανεν in one verse): RP 6:7 12:24 19:20; SBLGNT 6:7 12:24 19:20.
- churches notice (μὲν οὖν with the churches as subject): RP 9:31 16:5; SBLGNT 9:31 16:5.
- stem προσετ- (added): RP 2:41 2:47 5:14 10:48 11:24 13:36. Of these, 10:48 is a verb of commanding and 13:36 is David's burial (INFERRED from the sliced verses).
- stem ἐπληθυν- (multiplied): RP 6:7 7:17 9:31 12:24 (7:17 is inside Stephen's speech).
- ἀριθμός (number), nominative form: RP 4:4 5:36 6:7 11:21 (5:36 is inside Gamaliel's speech); the stem also stands at 16:5 (τῷ ἀριθμῷ), already a churches notice. 28:31 ends with ἀκωλύτως and carries no growth formula.
- reaction openers ἀκούσαντες δέ: RP 2:37 5:21 8:14 11:18 14:14 17:32 18:26 19:5 19:28 22:2.
- interruptions: λαλούντων δέ 4:1; ἔτι λαλοῦντος 10:44; ἤκουον δὲ αὐτοῦ 22:22; ἀπολογουμένου 25:8 26:24.
- ταῦτα εἰπών: RP 1:9 19:41 20:36; SBLGNT 1:9 19:40 20:36. τοῦτο εἰπών: 7:60.
- letter formulae: χαίρειν RP 15:23 23:26; farewell RP 15:29 23:30, SBLGNT 15:29.

**Tier-1 seam skeleton.**
- Onset side: a narrator's frame change at a verse head, meaning a time notice, a travel or place notice, or a change of cast or audience. NARRATIVE_TRANSITION verses corroborate it.
- Close side: the five panel notices, the stay and return notices, the dismissal after ταῦτα εἰπών (19:41), and a scene's stated outcome.

**Interaction rulings.**
- An RP pilcrow is one edition's paragraphing: it informs and never decides.
- The RP pilcrow layer carries no mark at any chapter's first verse: 0 of 28 (MEASURED, s04). Its silence at a chapter's first verse is therefore no evidence (C14).
- WEB paragraphing, footnote sites, capitals, punctuation and quotation marks never drive or corroborate a boundary.
- An SBLGNT critical sign marks a variant site and nothing else.

**Texture signals** (they never open a parent): SPIRIT_FILLING, WITNESS, RESURRECTION_KERYGMA, VISION, ANGEL and CITATION.

**Disclosure objects:**
- the zone verses (§3);
- the seven verse-division shifts and the 25:7/25:8 boundary-adjacent variant (§3);
- 12:25's punctuation;
- the end of the 15:16-18 quotation;
- the farewell at 23:30, which RP prints and SBLGNT does not;
- 9:31's grammatical number;
- the participle against the finite verb at 16:6.

**Device-onset decision** (recorded in the plan's cal_no_onset; for Fable). No Acts ruling exists, and none is carried from another book (John's calendar rule is John's). This strategy states a working rule, INFERRED:
1. No device opens a parent or a row by itself. A parent onset needs a frame change at a verse head, and the device corroborates it.
2. The five panel notices (6:7, 9:31, 12:24, 16:5, 19:20) close the parent they end, because the next verse carries an independent onset.
3. The other summary and number notices (2:41, 2:47, 4:4, 5:14, 11:21, 11:24) are row-level closures whose scope the rows argue from both sides.
4. A speech address opens a speech row only with its introduction, and a mid-verse address never splits a verse. Where the introduction, or the question a speech answers, stands in the verse before the address (7:1/7:2, 13:15/13:16, 21:40/22:1, 26:1/26:2), the row argues its first verse from both sides; the default is the verse holding the frame verb that introduces the speech (7:2, 13:16, 21:40, 26:1), which a writer may depart from with stated evidence (a2, C2 B; working answer, claude-opus-5-5, grader_fallback (OW-25); not Fable's ruling).
5. First-person plural onsets and ends open or close nothing.
6. A citation formula opens no row.

Device verses at parent edges (MEASURED by gen_strategy.py against §5): SPEECH_ADDRESS: at a parent start 28:17; at a parent end none; GROWTH_NOTICE: at a parent start none; at a parent end 6:7 12:24 19:20; SUMMARY_NOTICE: at a parent start none; at a parent end 6:7 9:31 12:24 16:5; NARRATIVE_TRANSITION: at a parent start 6:1 8:4 9:32 11:19 14:1 16:16 22:30 28:17; at a parent end 8:25 9:31 9:43 16:5 19:41 23:11.

Device-inventory review items (copied by script; each is carried to Fable unchanged):

- GROWTH_NOTICE role: the brief lists the growth notice among the onset-candidate families and the campaign rule says a refrain closes a unit; which is its class in Acts?: Working answer: closing class. 6:7, 12:24 and 19:20 each end a parent in §5, and each next verse (6:8, 12:25, 19:21) carries an independent onset and an RP pilcrow (EXTRACTED). Never an opening. Carried to Fable unchanged.
- GROWTH_NOTICE witness split: at a growth-notice verse SBLGNT's word order falls outside the fixed formula; is the gapped control (λόγος … ηὔξανεν) the device?: Working answer: the device is the co-occurrence of λόγος and ηὔξανεν within one verse, which both witnesses carry at all three verses (MEASURED, s03, gapped pattern); the fixed order is a sub-form. Rows quote RP and disclose SBLGNT's order at 19:20.
- SUMMARY_NOTICE number: RP αἱ μὲν οὖν ἐκκλησίαι and SBLGNT ἡ μὲν οὖν ἐκκλησία stand at the same verse; one device or two?: Working answer: one device, whose grammatical number the witnesses read differently at 9:31 (RP plural, SBLGNT singular; EXTRACTED). The closing role is the same; a row holding 9:31 quotes RP and discloses SBLGNT.
- SPEECH_ADDRESS mid-verse: a speech address stands after an RP mid-verse pilcrow; may a unit open inside a verse?: Working answer: no unit opens inside a verse. By default the speech row opens at the verse that holds the narrative introduction and the address (7:2, 13:16, 15:7, 15:13); where a question or frame stands in the verse before (7:1/7:2, 13:15/13:16), the row argues its first verse from both sides (a2, C2 B); the mid-verse pilcrow is disclosed as RP's paragraphing.
- 19:41 attribution: an SBLGNT hit in the words SBLGNT prints at the end of its 19:40 is attributed to WEB 19:41 and counted once, under sbl:Acts.19.40; is that the right class?: Working answer: yes. The words exist in both witnesses and only the verse number differs; 19:41 closes P29 on both faces, and a row holding 19:40-41 discloses where SBLGNT prints them.

## §3 Numbering, witness and language discipline

**Numbering** is offset zero but not identity (EXTRACTED from web_greek_offset_map.json; counts MEASURED by s03):
- WEB and RP print 1004 verses in common in 28 chapters.
- RP prints 1005, adding 24:7 from its separate file ACT24.csv.
- SBLGNT prints 1002. It has no 19:41, 24:7 or 28:29, and no witness prints 8:37 or 15:34.
- A WEB ref is the RP ref, and it is the SBLGNT ref wherever SBLGNT prints that verse number.
- No dual is written anywhere, and every span is `C:V-C:V` on the WEB face with an ASCII hyphen.
- Iterate acts_lib.WEB_VERSES, never range(1, count + 1). In chapters 8, 15 and 24 a chapter's count is one less than its last verse number.
- There is one original language, Greek, and there are no language zones.

**Token rules** (the validator enforces them):
- a web: token never names 8:37, 15:34 or 24:7;
- an rp: token never names 8:37 or 15:34;
- an sbl: token never names 8:37, 15:34, 19:41, 24:7 or 28:29;
- a span may run across an empty marker but never starts or ends on one.

**The zones, each dispositioned once:**

- Acts.8.37 (web_empty_marker): Printed by no staged witness (RP, SBLGNT and the WEB text all lack it; WEB keeps a marker line carrying only a footnote). No row cites it; P10 and W04 run across the marker, and their verse counts exclude it. The verse as other witnesses print it is cross-tradition metadata (§4).
- Acts.15.34 (web_empty_marker): Printed by no staged witness (WEB keeps a marker line only). No row cites it; P20 and W07 run across it. Other witnesses' text is metadata (§4).
- Acts.19.41 (sbl_renumbered): RP and WEB print it as a verse; SBLGNT prints the same words at the end of its 19:40 (MEASURED by measure_a2_acts.py). It closes P29 on every face. A row holding it quotes RP and discloses SBLGNT's numbering; no sbl: token names it.
- Acts.24.6 (rp_alternate_file_differs): RP's main file is quoted; RP's separate file ACT24.csv prints its own 24:6, not staged for reading here (UNAVAILABLE). A row holding 24:6 discloses that. The seam decisions near it rest on the speech frame of 24:2-8 and the assent of 24:9, which hold in every witness.
- Acts.24.7 (absent_in_sbl, rp_separate_file_only, web_empty_marker): RP prints it only in its separate file (merged by greek_lib); SBLGNT prints no such verse; WEB keeps a marker line only. A row holding 24:6-8 quotes RP 24:7 to disclose it, never as ground for a seam or a rival, and says that the merged sequence joins two RP files. No web: or sbl: token names it; P37's count excludes it.
- Acts.24.8 (rp_alternate_file_differs): As 24:6: the main file is quoted and the separate file's differing text is disclosed as UNAVAILABLE here.
- Acts.28.29 (absent_in_sbl): RP and WEB print it; SBLGNT does not (MEASURED by measure_a2_acts.py). A row holding it quotes RP and discloses SBLGNT's absence; no sbl: token names it. It falls inside P41 and decides no seam.

**What each staged witness does at the zone verses** (MEASURED by slicing; zone presence re-measured by measure_a2_acts.py and every slice re-checked by check_a2_acts.py):
- 8:36-38: the RP verse before ends RP 8:36 «τί κωλύει με βαπτισθῆναι;», and the verse after opens RP 8:38 «Καὶ ἐκέλευσεν στῆναι τὸ». No staged witness prints 8:37: the WEB file keeps the line `[v] 37 [fn]`.
- 15:33-35: the same: the RP verse before ends RP 15:33 «ἀδελφῶν πρὸς τοὺς ἀποστόλους.», and the verse after opens RP 15:35 «Παῦλος δὲ καὶ Βαρνάβας».
- 19:40-41: RP 19:41 «Καὶ ταῦτα εἰπών, ἀπέλυσεν τὴν ἐκκλησίαν.», against SBLGNT 19:40 «ταύτης. καὶ ταῦτα εἰπὼν ἀπέλυσεν τὴν ἐκκλησίαν.». WEB 19:41 «When he had thus spoken, he dismissed the assembly.»
- 24:6-8: RP 24:6 «ὃς καὶ τὸ ἱερὸν ἐπείρασεν βεβηλῶσαι· ὃν καὶ ἐκρατήσαμεν·», then RP 24:7 «Παρελθὼν δὲ Λυσίας ὁ χιλίαρχος μετὰ πολλῆς βίας ἐκ τῶν χειρῶν ἡμῶν ἀπήγαγεν,» (merged from ACT24.csv), then RP 24:8 «παρ’ οὗ δυνήσῃ, αὐτὸς ἀνακρίνας,». SBLGNT has SBLGNT 24:6 «ὃς καὶ τὸ ἱερὸν ἐπείρασεν βεβηλῶσαι, ὃν καὶ ⸀ἐκρατήσαμεν,», then SBLGNT 24:8 «παρʼ οὗ δυνήσῃ αὐτὸς ἀνακρίνας», and no 24:7. The WEB prints WEB 24:6 «He even tried to profane the temple, and we arrested him.[fn]», and keeps the line `[v] 7 [fn]`.
- 28:29: RP 28:29 «Καὶ ταῦτα αὐτοῦ εἰπόντος, ἀπῆλθον οἱ Ἰουδαῖοι, πολλὴν ἔχοντες ἐν ἑαυτοῖς συζήτησιν.» WEB 28:29 «When he had said these words, the Jews departed, having a great dispute among themselves.[fn]» SBLGNT runs from SBLGNT 28:28 «αὐτοὶ καὶ ⸀ἀκούσονται.» to SBLGNT 28:30 «⸀Ἐνέμεινεν ⸀δὲ διετίαν».

A disputed passage is a disclosure object. Its textual status is never by itself a reason for a seam or against one. What decides the rows that hold these verses:
- the Ethiopian's question and the halt (8:36, 8:38);
- the stay notices of 15:33 and 15:35;
- the dismissal of 19:41;
- Tertullus's speech frame (24:2-8) and the assent of 24:9;
- the departure that 28:29 narrates in RP and WEB. In SBLGNT the speech of 28:25-28 runs straight into 28:30.

**Verse-division shifts.** Definition (a2, C1 D01; working answer, claude-opus-5-5, grader_fallback (OW-25); not Fable's ruling): an adjacent pair is two verses consecutive in RP's verse order that RP and SBLGNT both print, and it is a verse-division shift when, after the skeleton words of the pair are aligned between the two witnesses, at least two aligned identical words stand on opposite sides of the verse boundary. Under that definition the two Greek witnesses divide seven adjacent pairs differently (MEASURED by measure_a2_acts.py, lane A2): four exactly, the moved words being the whole tail of one witness's verse and the whole head of the other's next verse (2:10/2:11, 2:47/3:1, 3:19/3:20 and 5:39/5:40), and three after alignment, with a variant inside the moved run (13:32/13:33, 13:38/13:39 and 24:18/24:19). 25:7/25:8 does not meet the definition, because no aligned word crosses its boundary: it is a boundary-adjacent word-order variant, kept in the table and labelled outside the count. Pairs with one crossing word (17:32/17:33 and 27:41/27:42) fall below the definition. Lane S's count of eight (s05_shifts.py) included 25:7/25:8. The offset map records none of these (phase0_defects):

| pair | RP end / next head | SBLGNT end / next head | WEB divides as (INFERRED) |
|---|---|---|---|
| 2:10/2:11 | «Ἰουδαῖοί τε καὶ προσήλυτοι,» / «Κρῆτες καὶ Ἄραβες,» | «καὶ οἱ ἐπιδημοῦντες Ῥωμαῖοι,» / «Ἰουδαῖοί τε καὶ» | RP |
| 2:47/3:1 | «καθ’ ἡμέραν τῇ ἐκκλησίᾳ.» / «Ἐπὶ τὸ αὐτὸ» | «ἡμέραν ⸂ἐπὶ τὸ αὐτό⸃.» / «⸂Πέτρος δὲ⸃ καὶ» | neither visibly (WEB renders no word at 3:1's head for the phrase) |
| 3:19/3:20 | «ἀπὸ προσώπου τοῦ κυρίου,» / «καὶ ἀποστείλῃ τὸν» | «ἐξαλειφθῆναι ὑμῶν τὰς ἁμαρτίας,» / «ὅπως ἂν ἔλθωσιν» | RP |
| 5:39/5:40 | «μήποτε καὶ θεομάχοι εὑρεθῆτε.» / «Ἐπείσθησαν δὲ αὐτῷ·» | «εὑρεθῆτε. ἐπείσθησαν δὲ αὐτῷ,» / «καὶ προσκαλεσάμενοι τοὺς» | RP |
| 13:32/13:33 | «αὐτῶν ἡμῖν, ἀναστήσας Ἰησοῦν·» / «ὡς καὶ ἐν» | «τοὺς πατέρας ἐπαγγελίαν γενομένην» / «ὅτι ταύτην ὁ» | SBLGNT |
| 13:38/13:39 | «ὑμῖν ἄφεσις ἁμαρτιῶν καταγγέλλεται·» / «καὶ ἀπὸ πάντων» | «⸀ἐν νόμῳ Μωϋσέως δικαιωθῆναι» / «ἐν τούτῳ πᾶς» | RP |
| 24:18/24:19 | «ἀπὸ τῆς Ἀσίας Ἰουδαῖοι·» / «οὓς δεῖ ἐπὶ» | «ὄχλου οὐδὲ μετὰ θορύβου,» / «τινὲς δὲ ἀπὸ» | not determinable from the slices |
| 25:7/25:8 | «ἃ οὐκ ἴσχυον ἀποδεῖξαι,» / «ἀπολογουμένου αὐτοῦ ὅτι» | «ἃ οὐκ ἴσχυον ἀποδεῖξαι,» / «⸂τοῦ Παύλου ἀπολογουμένου⸃» | a two-word word-order variant, not a shift: outside the count (a2, C1 D01) |

Two of the pairs bear on a seam:
- 2:47/3:1 is a parent seam. The seam holds in both witnesses (a new time, place and cast), and the phrase is disclosed.
- 5:39/5:40 sits where Gamaliel's speech ends and the council assents: RP has RP 5:40 «Ἐπείσθησαν δὲ αὐτῷ·», and SBLGNT closes its 5:39 with the same clause.

**Witness and quotation discipline** (the 1 Corinthians witness-pair rules, carried as lineage and applied here because Acts again has two editions of one language):
1. Argument runs on RP. A quotation is sliced from RP, and SBLGNT is quoted to disclose and for nothing else. No rival is rejected on a word SBLGNT lacks.
2. An SBLGNT sign marks a variant site only. With no apparatus staged (OW-35), the content of the variant is UNAVAILABLE.
3. (a) Every sign verse inside a row's span is listed as a bare location. (b) An RP quotation in a warrant field, at one of the 689 difference verses, carries the SBLGNT reading whenever its words fall on or across a sign or are not contiguous in SBLGNT. A sign site is not a difference: 42 sign verses show no skeleton difference, and 54 difference verses carry no sign (MEASURED by measure_a2_acts.py, by set arithmetic on pmarks_Acts.json's sign-site and difference lists). Measure both witnesses' words before calling a verse a difference.
4. The fields read are named in C7.

A row holding 24:7 or 28:29 quotes RP and discloses SBLGNT's absence. A row holding 19:40-41 discloses where SBLGNT prints 19:41's words. No row cites 8:37 or 15:34.

**Attribution lines**, copied verbatim into every writer brief:
- Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation
- World English Bible (WEB); its attribution terms travel with any quotation

## §4 Marker policy and cross-tradition scope

**Three mark types, never conflated:**
1. An RP pilcrow is edition paragraphing: it informs and never decides.
2. WEB paragraph markers, footnotes and quotation marks are translation formatting: they never drive and never corroborate.
3. An SBLGNT sign marks a variant site only.

**Direction.** Each layer records a mark at the paragraph's FIRST verse. A row's front seam is therefore the mark on its first verse, and its end seam is the mark on the verse after its last (C13).

**Tallies** (MEASURED by measure_a2_acts.py from pmarks_Acts.json's lists; each verifies the brief):
- RP pilcrows: 100 at a verse start, plus 10 mid-verse, at ["10:23", "10:34", "13:16", "15:13", "15:7", "20:18", "24:10", "24:2", "7:2", "9:19"].
- WEB paragraph starts: 271 in all, of which 270 fall on printed verses (the other sits on the empty marker 8:37), plus 22 mid-verse starts.
- RP and WEB agree on 81 starts; 19 are RP-only and 189 WEB-only (EXTRACTED).
- SBLGNT sign verses: 677. RP/SBLGNT difference verses: 689. WEB footnote verses: 60, three of them the empty markers.

**Independence check** (method record section 4; MEASURED, s03):
- Of the 40 parent onsets after 1:1, 35 coincide with a WEB paragraph start and 5 do not (8:4, 12:25, 18:24, 21:27, 22:30). Each of the 35 rests on its own §5 ground; none cites the WEB layer.
- 24 of the 40 coincide with an RP pilcrow. The other 16 are all chapter-first verses, where the RP layer carries no pilcrow anywhere.
- The remaining RP pilcrows fall inside parents and are the rows' evidence.

**Cross-tradition scope.** The following is METADATA, in prose only, and never a refs entry, boundary evidence or counterevidence:
- readings in witnesses that are not staged, among them:
  - the Western text (Codex Bezae; its length figure is REPORTED by the hardness entry and cannot be measured here);
  - 8:37, 15:34, 24:6b-8a and 28:29 as other witnesses print them;
  - the decree's wording at 15:20, 15:29 and 21:25 in other witnesses;
  - the other directions at 12:25;
- the SBLGNT apparatus and other critical editions;
- the ancient versions;
- source and composition theories, among them an itinerary or a first-person source, and Luke-Acts unity theories;
- patristic and later reception.

**Reception neutrality.** The hardness file's ecclesial_contestedness evidence lists readings on which traditions divide (REPORTED). Each is reported neutrally, and none is adjudicated or allowed to move a seam. A tradition is named only where the hardness entry names one (REPORTED); where no staged or reported source names one, a row says so rather than supplying one (OW-35). The names below are the hardness entry's own (a2, C2 E; working answer, claude-opus-5-5, grader_fallback (OW-25); not Fable's ruling):
- 2:38-39 and the household baptisms (16:15, 16:33): regeneration, the formula and the infant-baptism debate; the hardness entry names Oneness (the formula) and Restorationist readings of 2:38, and names no tradition for regeneration or for the infant-baptism debate;
- 2:1-4, 8:14-17, 10:44-46 and 19:1-7: Pentecostal and cessationist readings of the Spirit (the hardness entry's names), and 8:14-17 as a confirmation locus (no tradition named);
- 1:15-26 and 14:23: succession, and election by show of hands against ordination (no tradition named);
- 6:1-6: the diaconate (no tradition named);
- 15:1-29: the decree; the hardness entry reports its blood prohibition as kept by the Orthodox and others and cited by Jehovah's Witnesses on transfusion, and James's role beside Peter's in primacy debates (no tradition named for those debates);
- 20:7: Sunday (no tradition named);
- 20:17 and 20:28: elders and overseers, and "his own blood"; the hardness entry's phrase is elders equal bishops (no tradition named);
- 13:48: predestination (no tradition named);
- 2:42-47 and 4:32-35: the community of goods (no tradition named);
- 5:1-11: reported by the hardness entry as a passage the Church struggles with morally (no tradition named);
- 3:21: restoration (apokatastasis; no tradition named);
- 17:22-31: natural theology (no tradition named).

## §5 Parent architecture, byte-anchored

How to read the table:
- The WEB opening words and the RP onset words are sliced by gen_strategy.py.
- Device memberships are EXTRACTED; sweeps are MEASURED (s03, s04, s05).
- Descriptions of what a verse narrates are INFERRED. Where they go beyond the words sliced in this lane's digests, they rest on this lane's general reading of the book, and a writer checks them against the witness before relying on them.

A parent seam is placed only where the far side carries an independent frame change. Every contested closure (2:41/2:42, 4:31/4:32, 4:37/5:1, 5:11/5:12, 8:1, 13:3/13:4, 18:22/18:23, 24:27) is left inside a parent for the rows.

| id | span | verses | WEB opening words (sliced) | seam evidence, both sides |
|---|---|---|---|---|
| P01 | 1:1-1:14 | 14 | The first book I wrote, Theophilus, | Close side: Book opening. Onset: RP «Τὸν μὲν πρῶτον λόγον». First-person preface to Theophilus recalling 'the first book' (the Luke-Acts overlap with Luke 24:36-53 is REPORTED by the hardness entry; Luke is not staged). End side: 1:14/1:15 below. Internal rival seams 1:5/1:6 (NARRATIVE_TRANSITION at 1:6, EXTRACTED; RP pilcrow 1:6) and 1:11/1:12 (travel notice; RP pilcrow 1:12) stay inside for the rows. |
| P02 | 1:15-1:26 | 12 | In these days, Peter stood up | Close side (1:14): 1:14 ends the company's list with a persistence summary (INFERRED). Onset: RP «Καὶ ἐν ταῖς ἡμέραις». Time notice and new action (Peter rises among the brothers); SPEECH_ADDRESS at 1:16 (EXTRACTED); RP pilcrow 1:15 (EXTRACTED). |
| P03 | 2:1-2:47 | 47 | Now when the day of Pentecost | Close side (1:26): 1:26 states the outcome of the lot (Matthias counted with the eleven; INFERRED). Onset: RP «Καὶ ἐν τῷ συμπληροῦσθαι». Time notice for the day of Pentecost. Chapter-first verse: the RP layer has no pilcrow at any chapter's first verse (MEASURED, s04), so its silence here is no evidence. |
| P04 | 3:1-4:22 | 48 | Peter and John were going up | Close side (2:47): 2:47 closes the community summary with a growth clause (the stem προσετ- at 2:41, 2:47, 5:14, 10:48, 11:24 and 13:36, MEASURED, s03; 10:48 and 13:36 are other senses, INFERRED). Onset: RP «Ἐπὶ τὸ αὐτὸ δὲ». New time, place and cast (Peter and John going up to the temple). The witnesses put ἐπὶ τὸ αὐτό on opposite sides of this seam (RP at the head of 3:1, SBLGNT at the end of 2:47; MEASURED, s05): disclosed, never a ground. |
| P05 | 4:23-5:16 | 31 | Being let go, they came to | Close side (4:22): 4:22 closes the hearing with an explanatory age notice (INFERRED). Onset: RP «Ἀπολυθέντες δὲ ἦλθον πρὸς». Release and change of place and audience ('to their own'); RP pilcrow 4:23. |
| P06 | 5:17-5:42 | 26 | But the high priest rose up, | Close side (5:16): 5:16 ends the signs summary 5:12-16 (INFERRED). Onset: RP «Ἀναστὰς δὲ ὁ ἀρχιερεὺς». New actors (the high priest and the Sadducees) rise against the apostles; RP pilcrow 5:17. |
| P07 | 6:1-6:7 | 7 | Now in those days, when the | Close side (5:42): 5:42 is a daily-teaching summary (INFERRED). Onset: RP «Ἐν δὲ ταῖς ἡμέραις». Time notice (NARRATIVE_TRANSITION at 6:1, EXTRACTED) with a new problem in the community. |
| P08 | 6:8-8:3 | 71 | Stephen, full of faith and power, | Close side (6:7): 6:7 growth notice with λόγος and ηὔξανεν (MEASURED by measure_a2_acts.py in both witnesses). Onset: RP «Στέφανος δὲ πλήρης πίστεως». New subject (Stephen) and an RP pilcrow at 6:8. Rival recorded: 6:1-7 as the opening of the Stephen cycle (Stephen is named in 6:5). |
| P09 | 8:4-8:25 | 22 | Therefore those who were scattered abroad | Close side (8:3): 8:3 ends the persecution notice of 8:1-3 (Saul ravaging the church; INFERRED). Onset: RP «Οἱ μὲν οὖν διασπαρέντες». Resumptive transition (NARRATIVE_TRANSITION, EXTRACTED); the same three-word phrase reopens at 11:19 (MEASURED, s03); RP pilcrow 8:4. No WEB paragraph starts here (EXTRACTED): the seam stands on the Greek alone. |
| P10 | 8:26-8:40 | 14 | Then an angel of the Lord | Close side (8:25): 8:25 return notice with μὲν οὖν (NARRATIVE_TRANSITION, EXTRACTED). Onset: RP «Ἄγγελος δὲ κυρίου ἐλάλησεν». An angel of the Lord speaks to Philip (ANGEL control set, EXTRACTED) and the place changes to the desert road; RP pilcrow 8:26. |
| P11 | 9:1-9:31 | 31 | But Saul, still breathing threats and | Close side (8:40): 8:40 itinerary close (Philip reaches Caesarea; INFERRED). Onset: RP «Ὁ δὲ Σαῦλος ἔτι». Cast change resuming Saul from 8:3. Chapter-first verse (no RP pilcrow can stand here; see P03). |
| P12 | 9:32-9:43 | 12 | As Peter went throughout all those | Close side (9:31): 9:31 churches notice (MEASURED by measure_a2_acts.py). Onset: RP «Ἐγένετο δὲ Πέτρον διερχόμενον». Ἐγένετο δέ with Peter's travel (NARRATIVE_TRANSITION, EXTRACTED); RP pilcrow 9:32. |
| P13 | 10:1-10:48 | 48 | Now there was a certain man | Close side (9:43): 9:43 is a stay notice opened by Ἐγένετο δέ (a transition device used at a close; EXTRACTED membership, INFERRED role). Onset: RP «Ἀνὴρ δέ τις ἦν». New character and place (a man in Caesarea). Chapter-first verse. |
| P14 | 11:1-11:18 | 18 | Now the apostles and the brothers[fn] | Close side (10:48): 10:48 closes with the request that Peter stay some days (INFERRED). Onset: RP «Ἤκουσαν δὲ οἱ ἀπόστολοι». Change of place (Judea) and audience (the apostles and the brothers hear). Chapter-first verse. |
| P15 | 11:19-11:30 | 12 | They therefore who were scattered abroad | Close side (11:18): 11:18 is the audience's reaction closing Peter's account (ἀκούσαντες δέ, MEASURED, s03). Onset: RP «Οἱ μὲν οὖν διασπαρέντες». The resumptive phrase of 8:4 (MEASURED by measure_a2_acts.py: at 8:4 and 11:19 only); RP pilcrow 11:19. |
| P16 | 12:1-12:24 | 24 | Now about that time, King Herod | Close side (11:30): 11:30 mission notice (the relief sent by Barnabas and Saul; INFERRED). Onset: RP «Κατ’ ἐκεῖνον δὲ τὸν». Time notice (MEASURED, s03) and a new actor, Herod. Chapter-first verse. |
| P17 | 12:25-13:12 | 13 | Barnabas and Saul returned to[fn] Jerusalem | Close side (12:24): 12:24 growth notice with λόγος and ηὔξανεν (MEASURED by measure_a2_acts.py). Onset: RP «Βαρνάβας δὲ καὶ Σαῦλος». Travel notice of Barnabas and Saul; RP pilcrow 12:25; no WEB paragraph start (EXTRACTED). Rival recorded: 12:25/13:1, with 12:25 closing the mission of 11:29-30 (the stem διακονι- at 11:29 and 12:25, MEASURED by measure_a2_acts.py, which finds it in eight verses in all; the closing reading is INFERRED) and 13:1 opening a new place and cast list. Fable item. |
| P18 | 13:13-13:52 | 40 | Now Paul and his company set | Close side (13:12): 13:12 the proconsul's belief closes the Cyprus episode (INFERRED). Onset: RP «Ἀναχθέντες δὲ ἀπὸ τῆς». Travel notice by sea from Paphos; RP pilcrow 13:13. |
| P19 | 14:1-14:28 | 28 | In Iconium, they entered together into | Close side (13:52): 13:52 closing state of the disciples (joy and the Holy Spirit; INFERRED). Onset: RP «Ἐγένετο δὲ ἐν Ἰκονίῳ,». Ἐγένετο δέ with a new place, Iconium (NARRATIVE_TRANSITION, EXTRACTED). Chapter-first verse. |
| P20 | 15:1-15:35 | 34 | Some men came down from Judea | Close side (14:28): 14:28 stay notice closing the return to Antioch (INFERRED). Onset: RP «Καί τινες κατελθόντες ἀπὸ». New cast (men down from Judea) and a new dispute. Chapter-first verse. |
| P21 | 15:36-16:5 | 11 | After some days Paul said to | Close side (15:35): 15:35 stay notice: Paul and Barnabas remain in Antioch (INFERRED). Onset: RP «Μετὰ δέ τινας ἡμέρας». Time notice and Paul's proposal; RP pilcrow 15:36. |
| P22 | 16:6-16:15 | 10 | When they had gone through the | Close side (16:5): 16:5 churches notice (MEASURED by measure_a2_acts.py). Onset: RP «Διελθόντες δὲ τὴν Φρυγίαν». Travel notice; RP reads a participle where SBLGNT reads a finite verb (MEASURED, s03): either is a travel notice. RP pilcrow 16:6. Rival recorded (a2, C2): the notice falls inside one running journey (16:1-10), and the stronger onsets are the vision and the sailing, RP 16:9 «Καὶ ὅραμα διὰ τῆς» and RP 16:11 «Ἀναχθέντες οὖν ἀπὸ τῆς». The rows weigh it; the parent seam stands. |
| P23 | 16:16-16:40 | 25 | As we were going to prayer, | Close side (16:15): 16:15 Lydia's household baptized and the hospitality close (INFERRED). Onset: RP «Ἐγένετο δὲ πορευομένων ἡμῶν». Ἐγένετο δέ (NARRATIVE_TRANSITION, EXTRACTED) on the way to the place of prayer; RP pilcrow 16:16. First-person plural runs across this seam (MEASURED, s03): no ground either way. |
| P24 | 17:1-17:15 | 15 | Now when they had passed through | Close side (16:40): 16:40 departure close (INFERRED). Onset: RP «Διοδεύσαντες δὲ τὴν Ἀμφίπολιν». Travel notice through Amphipolis and Apollonia. Chapter-first verse. |
| P25 | 17:16-17:34 | 19 | Now while Paul waited for them | Close side (17:15): 17:15 escort to Athens and departure (INFERRED). Onset: RP «Ἐν δὲ ταῖς Ἀθήναις». Place notice (Athens) with Paul waiting; RP pilcrow 17:16. |
| P26 | 18:1-18:23 | 23 | After these things Paul departed from | Close side (17:34): 17:34 names the converts: the response close of the Athens scene (INFERRED). Onset: RP «Μετὰ δὲ ταῦτα χωρισθεὶς». Time and departure from Athens. Chapter-first verse. |
| P27 | 18:24-19:7 | 12 | Now a certain Jew named Apollos, | Close side (18:23): 18:23 ends the itinerary 18:18-23 (INFERRED). Onset: RP «Ἰουδαῖος δέ τις Ἀπολλὼς». New character (Apollos) and place (Ephesus); RP pilcrow 18:24; no WEB paragraph start (EXTRACTED). The journey shape's 18:22/18:23 seam stays inside P26 for the rows. Rival recorded (a2, C2): 18:28/19:1, where 19:1 returns to Paul with a time link to Apollos, RP 19:1 «Ἐγένετο δέ, ἐν τῷ τὸν». The text links 18:24-28 with 19:1-7 through John's baptism (18:25, 19:3; C2's reading, INFERRED), which supports this parent. |
| P28 | 19:8-19:20 | 13 | He entered into the synagogue and | Close side (19:7): 19:7 number notice (about twelve men; INFERRED close). Onset: RP «Εἰσελθὼν δὲ εἰς τὴν». New phase: Paul enters the synagogue; RP pilcrow 19:8. Rival recorded (a2, C2): the seam at 18:28/19:1 instead, since 19:7 is a head-count close and 19:8 keeps place and protagonist. The parent seam stands; the rows weigh it. |
| P29 | 19:21-19:41 | 21 | Now after these things had ended, | Close side (19:20): 19:20 growth notice with λόγος and ηὔξανεν (MEASURED by measure_a2_acts.py). Onset: RP «Ὡς δὲ ἐπληρώθη ταῦτα,». Ὡς δέ with Paul's resolve for Jerusalem and Rome; RP pilcrow 19:21. Rival recorded (a2, C2): 19:22/19:23, since the resolve looks back ('after these things had ended') and 19:23 returns to Ephesus, RP 19:23 «Ἐγένετο δὲ κατὰ τὸν καιρὸν ἐκεῖνον». |
| P30 | 20:1-20:16 | 16 | After the uproar had ceased, Paul | Close side (19:41): 19:41 dismissal after ταῦτα εἰπών (EXTRACTED; SBLGNT prints these words at the end of its 19:40). Onset: RP «Μετὰ δὲ τὸ παύσασθαι». Time after the uproar and Paul's departure. Chapter-first verse. |
| P31 | 20:17-20:38 | 22 | From Miletus he sent to Ephesus | Close side (20:16): 20:16 purpose notice closing the coasting voyage (INFERRED). Onset: RP «Ἀπὸ δὲ τῆς Μιλήτου». Summons from Miletus: a new audience, the Ephesian elders; RP pilcrow 20:17. |
| P32 | 21:1-21:16 | 16 | When we had departed from them | Close side (20:38): 20:38 the parting escort to the ship (INFERRED). Onset: RP «Ὡς δὲ ἐγένετο ἀναχθῆναι». Departure by sea; first-person plural narration resumes here; from 20:16 to 20:38 RP's only first-person plural form is ἡμῶν at 20:21, inside Paul's speech (MEASURED, s03; narrator use INFERRED). Chapter-first verse. |
| P33 | 21:17-21:26 | 10 | When we had come to Jerusalem, | Close side (21:16): 21:16 the lodging stage with Mnason (INFERRED). Onset: RP «Γενομένων δὲ ἡμῶν εἰς». Arrival at Jerusalem; RP pilcrow 21:17. Rival recorded (a2, C2): 21:14/21:15, where RP 21:15 «Μετὰ δὲ τὰς ἡμέρας ταύτας» tells the going-up before the arrival. The rows weigh it. |
| P34 | 21:27-22:29 | 43 | When the seven days were almost | Close side (21:26): 21:26 completes the plan of 21:23-24 (INFERRED). Onset: RP «Ὡς δὲ ἔμελλον αἱ». Time notice with new actors (Jews from Asia); RP pilcrow 21:27; no WEB paragraph start (EXTRACTED). |
| P35 | 22:30-23:11 | 12 | But on the next day, desiring | Close side (22:29): 22:29 the tribune's fear on learning Paul is a Roman (INFERRED). Onset: RP «Τῇ δὲ ἐπαύριον βουλόμενος». Time notice (NARRATIVE_TRANSITION, EXTRACTED) and the council summoned; RP pilcrow 22:30; no WEB paragraph start (EXTRACTED). |
| P36 | 23:12-23:35 | 24 | When it was day, some of | Close side (23:11): 23:11 the night word to Paul (NARRATIVE_TRANSITION at 23:11, EXTRACTED). Onset: RP «Γενομένης δὲ ἡμέρας, ποιήσαντές». Time notice with new actors (the plotters); RP pilcrow 23:12. Rival recorded (a2, C2): 23:10/23:11, the Lord's night appearance read as a hinge or as the opener of what follows, against this record's reading of 23:11 as a close; no rule here says whether an appearance may close a unit (for_fable_end_review). |
| P37 | 24:1-25:12 | 38 | After five days, the high priest, | Close side (23:35): 23:35 custody order in Herod's praetorium (INFERRED). Onset: RP «Μετὰ δὲ πέντε ἡμέρας». Time notice and the accusers' arrival. Chapter-first verse. |
| P38 | 25:13-26:32 | 47 | Now when some days had passed, | Close side (25:12): 25:12 Festus's ruling on the appeal (INFERRED). Onset: RP «Ἡμερῶν δὲ διαγενομένων τινῶν,». Time notice with new actors (Agrippa and Bernice); RP pilcrow 25:13. |
| P39 | 27:1-27:44 | 44 | When it was determined that we | Close side (26:32): 26:32 Agrippa's closing verdict (INFERRED). Onset: RP «Ὡς δὲ ἐκρίθη τοῦ». Decision to sail; RP 27:1 holds the first-person plural «ἡμᾶς» (MEASURED by measure_a2_acts.py); that the narrator's first person resumes here is INFERRED. Chapter-first verse. |
| P40 | 28:1-28:16 | 16 | When we had escaped, then they[fn] | Close side (27:44): 27:44 all brought safe to land (INFERRED). Onset: RP «Καὶ διασωθέντες, τότε ἐπέγνωσαν». Recognition of the island. Counterevidence: the stem διασωθ- chains across the seam (27:44, 28:1, 28:4; MEASURED, s03). Rival recorded: 27:1-28:16 as one voyage parent. Chapter-first verse. |
| P41 | 28:17-28:31 | 15 | After three days Paul called together | Close side (28:16): 28:16 arrival in Rome; the narrator's last first-person plural verb (MEASURED, s03; later first-person plural forms stand only in speech: ἐδεξάμεθα at 28:21, Ἀξιοῦμεν at 28:22, ἡμῶν at 28:25). Onset: RP «Ἐγένετο δὲ μετὰ ἡμέρας». Ἐγένετο δέ with a time notice (NARRATIVE_TRANSITION, EXTRACTED) and a SPEECH_ADDRESS in the same verse (EXTRACTED); RP pilcrow 28:17. |

Same-parent check (MEASURED by gen_strategy.py): 12 of 12 speech-end and reaction or interruption pairs lie in one parent (2:36/2:37, 3:26/4:1, 5:39/5:40, 7:53/7:54, 10:43/10:44, 13:41/13:42, 17:31/17:32, 19:40/19:41, 20:35/20:36, 22:21/22:22, 26:23/26:24, 28:28/28:29); 8 of 8 quotation and letter spans lie in one parent (2:16-2:21, 2:25-2:28, 8:32-8:33, 13:33-13:35, 15:15-15:18, 28:25-28:27, 15:23-15:29, 23:26-23:30). The speech-end verses are INFERRED; the reaction and interruption verses are MEASURED (s03) or sliced (s05).

**Frame changes inside parents** (a2, from check C2's own reading; working answer, claude-opus-5-5, grader_fallback (OW-25); not Fable's ruling). The parent criterion (a change of time, place, cast or audience) is also met at five verses that open no parent. A parent may hold several scenes. Each of these stays inside its parent for the reason given (INFERRED), and each is a rival row seam the writers weigh from both sides:
- 15:30 (P20): RP 15:30 «Οἱ μὲν οὖν ἀπολυθέντες ἦλθον»: the envoys' arrival completes the commission of 15:22-29: the letter is delivered and read at Antioch as the council's outcome.
- 17:10 (P24): RP 17:10 «Οἱ δὲ ἀδελφοὶ εὐθέως διὰ»: the night departure to Beroea; Thessalonica and Beroea are joined by the pursuit from Thessalonica (17:13).
- 19:1 (P27): RP 19:1 «Ἐγένετο δέ, ἐν τῷ τὸν»: the return to Paul at Ephesus, tied by time to Apollos; John's baptism (18:25, 19:3) joins 18:24-28 to 19:1-7.
- 19:23 (P29): RP 19:23 «Ἐγένετο δὲ κατὰ τὸν καιρὸν ἐκεῖνον»: 'about that time' ties the riot to the stay in Asia of 19:22, inside the frame of the resolve.
- 28:11 (P40): RP 28:11 «Μετὰ δὲ τρεῖς μῆνας ἤχθημεν»: the last leg, after three months, carries the Malta stay on to the arrival in Rome (28:16).

19:8, by contrast, is a parent seam where place and protagonist stay; it rests on the number notice and the synagogue onset (P28), and its rival 18:28/19:1 is named in P27 and P28.

## §6 unit_type vocabulary and granularity

**Vocabulary:**
- **For rows:** prologue; narrative_episode; speech_with_frame; retold_account (a speech row that retells an event told elsewhere in the book); community_summary; growth_notice; travel_notice; miracle_account; vision_account; hearing_scene; prayer; letter; catalogue (the lists at 1:13, 2:9-11 and 20:4); voyage_narrative.
- **Combined types:** a row takes one type, and a secondary type only where both run the whole row (for example hearing_scene with speech_with_frame at 24:1-21).

**Granularity:**
- **Target size:** a row is a scene or a speech section of about 4 to 9 verses.
- **Speeches:**
  - A speech shorter than about 9 verses, together with its introduction, is one row.
  - Longer speeches (2:14-36, 3:12-26, 7:2-53, 13:16-41, 20:18-35, 22:1-21, 26:2-23) are cut only at their own internal signals: a renewed address, a citation formula and the speaker's resumption, a shift from narration to direct indictment (for example 7:51: RP 7:51 «Σκληροτράχηλοι καὶ ἀπερίτμητοι τῇ»), or a time marker inside a narrated history.
  - Working default (a2, C2 A; working answer, claude-opus-5-5, grader_fallback (OW-25); not Fable's ruling): the reaction or interruption opens the next row in the same parent. Rival, weighed by the row from both sides: the reaction or interruption verse closes the speech row, as the audience-reaction close the hardness entry names (2:37-41, 7:54-60, 13:42-52, 17:32-34; REPORTED). A writer may depart from the default with stated evidence, and no row seam falls inside a verse. Exception: 19:40 and 19:41 always share one row, because SBLGNT prints 19:41's words at the end of its own 19:40, so a row seam between them would fall inside an SBLGNT verse.
- **Retold accounts:** a retelling is cut like any speech and never shares a row with the account it retells.
- **Voyages:** the voyage narrative (27:1-28:16) is cut at its stage and time notices.
- **Single-verse rows:** none is expected. A notice stands as a row only where both of its sides argue for that.

**Over-split risk.** Acts is long narrative with frequent small transitions: 63 NARRATIVE_TRANSITION verses (EXTRACTED) and 270 WEB paragraph starts. A writer who cuts at every transition, or at every WEB paragraph, produces fragments that separate actions from their outcomes. The test: a row seam needs a frame change argued from both sides, exactly as a parent seam does. A transition device inside a running scene (for example the time notices inside 27:1-44) is texture unless the scene's cast, place or action changes there.

**Under-split risk.** The long parents are P03, P04, P08, P13, P34, P37, P38 and P39. Each of them is a set of rows, never one row.

## §7 Expected low-confidence regions

**Prepared scrutiny targets** (copied verbatim from the readiness record), each with its disposition:

- **1:1-14 (Luke 24 overlap; forty days)**: P01 is 1:1-1:14. The Luke 24:36-53 overlap is CROSS_BOOK metadata and the third lens's ground; Luke is not staged. The forty days (1:3) is content, not a seam ground. Rows decide 1:5/1:6 and 1:11/1:12. Expected medium_low on the opening row's extent.
- **2:1-47 (2:17-21; 2:38-41; 2:42-47 scope)**: P03 holds all of chapter 2. The quotation 2:17-21 stays in one row with its formula verse 2:16 (convention C4). The 2:38-41 readings are reported neutrally (§4). Rows decide 2:41/2:42 from both sides; the 2:47/3:1 word shift is disclosed. Expected medium_low at 2:41-42.
- **4:23-5:16 (4:25; 4:32-35; 5:1-11)**: P05 is 4:23-5:16. At 4:25 SBLGNT reads a longer opening (MEASURED by measure_a2_acts.py: SBLGNT's skeleton is the longer): disclosed. The phrase 'at the apostles' feet' at 4:35, 4:37 and 5:2 (MEASURED by measure_a2_acts.py) is evidence for one sequence from 4:32 to 5:11. The summary scopes 4:32-35 and 5:12-16 are for the rows. Expected low or medium_low there.
- **6:1-8:3 (7:2-53 with 7:14, 7:16, 7:43)**: P07 and P08 sit in W03, with internal parent seam 6:7/6:8. The 7:2 address is mid-verse. The speech row opens at 7:1 (the high priest's question that the speech answers) or at 7:2 (the frame verb and the address); the default is 7:2, which a writer may depart from with stated evidence, arguing from both sides (a2, C2 B). The witness differences at 7:14 (word order), 7:16 and 7:43 (names; each difference MEASURED by measure_a2_acts.py, its kind INFERRED) are disclosed. The speech's internal cuts are for the rows. Expected medium_low at 8:1-3.
- **8:26-40 (8:32-33; 8:37)**: P10 is 8:26-8:40. The quotation 8:32-33 stays in one row with its introduction at 8:32. 8:37 is printed by no staged witness: no row cites it, and the span runs across the marker.
- **9:1-31 / 22:3-21 / 26:9-23 (triple account; 9:7 against 22:9)**: P11, P34 and P38 hold the three tellings; convention C5 governs retold accounts. 9:7 shows no RP/SBLGNT difference; at 22:9 RP adds a clause (MEASURED by measure_a2_acts.py). The hearing difference between the tellings is a content parallel, disclosed, never a seam ground.
- **10:1-11:18 (double telling)**: P13 and P14 sit in one part (W05, internal parent seam 10:48/11:1), so one reviewer holds both tellings. Convention C5 applies.
- **12:25; 13:13-52 (13:33; 13:48)**: 12:25's place goes to Fable (working answer: it opens P17). P18 is 13:13-13:52. The 13:32/13:33 verse-division shift (MEASURED by measure_a2_acts.py) moves the quotation's front edge between witnesses. At 13:48 the witnesses differ in a verb (MEASURED by measure_a2_acts.py; that the difference is the verb's number is INFERRED), and the verse's reception is reported neutrally.
- **15:1-35 (15:16-18; 15:20, 29; 15:34)**: P20 is 15:1-15:35. The end of the 15:16-18 quotation depends on the witness: RP closes a sentence at 15:17 and reads 15:18 as a full clause, where SBLGNT runs 15:17 into a short 15:18 (MEASURED by measure_a2_acts.py). The decree differences at 15:20 and 15:29 are disclosed; other witnesses' decree wording is metadata. No row cites 15:34.
- **16:6-17 (we-onset; 16:6-7)**: P22 and P23. The we-onset at 16:10 falls inside P22 and decides nothing. The 16:6-7 differences (RP participle against SBLGNT finite verb; 'of Jesus' in SBLGNT only; MEASURED by measure_a2_acts.py) are disclosed. The 16:15/16:16 seam rests on Ἐγένετο δέ.
- **17:16-34 (17:26)**: P25 is 17:16-17:34, with the reaction close 17:32-34 in the same parent (MEASURED by measure_a2_acts.py over the plan's parents). At 17:26 RP's 'blood' is absent from SBLGNT (MEASURED by measure_a2_acts.py): disclosed. The natural-theology reception is reported neutrally.
- **19:1-7; 20:17-38 (20:28)**: 19:1-7 lies in P27 with Apollos (18:24-28), and the 19:7/19:8 parent seam rests on the number notice and the synagogue onset. 20:17-38 is P31. At 20:28 RP reads 'of the Lord and God' where SBLGNT reads 'of God' (MEASURED by measure_a2_acts.py): disclosed. The Spirit-reception and polity readings are reported neutrally.
- **24:1-27 (24:6b-8a); 26:1-32 (26:28)**: 24:1-27 lies inside P37 (24:1-25:12). The 24:6-8 zone convention is in §3. 26:1-32 lies inside P38, where the defence is broken off at 26:24 (convention C3). At 26:28 the witnesses differ in the infinitive (MEASURED by measure_a2_acts.py): disclosed. Expected medium_low at 24:27/25:1.
- **27:1-28:16 (nautical terms; 27:14; 28:16)**: P39 and P40 sit in W12, with internal parent seam 27:44/28:1. At 27:14 the witnesses differ in the wind's name and at 28:16 RP reads more (MEASURED by measure_a2_acts.py): disclosed. The nautical vocabulary is texture for the ORIGINAL_LANGUAGE reviewer note. The διασωθ- chain across 27:44/28:1 is counterevidence, recorded.
- **28:17-31 (28:25-28; 28:29; open ending)**: P41 is 28:17-28:31. The quotation 28:26-27 stays in one row with its formula at 28:25; the speaker resumes at 28:28. 28:29 is printed by RP and WEB, not by SBLGNT. The open ending (28:30-31) closes by position: 28:31 carries no growth formula (MEASURED by measure_a2_acts.py). Expected medium_low on the last row's scope.

**Boundary risks named by the hardness entry:**
- **Verse-presence differences** (8:37, 15:34, 24:6b-8a, 28:29) and the decree's wording (15:20, 15:29, 21:25): §3 dispositions. No seam rests on them.
- **Summary and growth notice scope:**
  - The five panel notices close parents (working rule, Fable).
  - At 2:41, 2:47, 4:4, 5:14, 11:21 and 11:24 the rows decide, and medium_low is expected at 2:41-42, 4:32-35 and 5:12-16.
- **Speeches with frame and audience-reaction close** (2:37-41, 7:54-60, 13:42-52, 17:32-34): each lies in the parent of its speech (§5 check). Convention C3 applies.
- **The 'we' onsets** (16:10, 20:5, 21:1, 27:1): none is a seam ground by itself (§1).
- **The opening drawn with Luke 24 in view:** P01 and the CROSS_BOOK lens.

**Regions found by this lane:**
- **The verse-division shifts** (§3), above all 5:39/5:40, where the speech ends and the council's reaction begins, and 13:32/13:33, the quotation's front edge. Expected medium_low where a row seam falls at either.
- **8:1-3**, the hinge from Stephen to the persecution. 8:1 holds the end of one scene and the opening of the next: RP 8:1 «Σαῦλος δὲ ἦν συνευδοκῶν τῇ ἀναιρέσει αὐτοῦ.», then Ἐγένετο δέ in mid-verse. Rows cannot cut a verse. Expected medium_low.
- **4:31/4:32 and 5:11/5:12** (summary scope). Expected low or medium_low.
- **18:18-23**, the itinerary, where the journey shape claims 18:22/18:23. Expected medium_low.
- **24:27/25:1**: RP 24:27 «Διετίας δὲ πληρωθείσης, ἔλαβεν» against RP 25:1 «Φῆστος οὖν ἐπιβὰς». Expected medium_low.
- **27:44/28:1**, the διασωθ- chain across a parent seam. Expected medium_low for the first row of P40.
- **23:26-30**: the letter's close is witness-dependent (the farewell in RP only, MEASURED by measure_a2_acts.py). The extent holds in both witnesses, because the narrative resumes at 23:31.
- **The 1:1-14 opening and the 28:30-31 ending.** Both are positional edges with no formula on one side. Expected medium_low.

**Regions added in a2 from check C2** (each with C2's reason, REPORTED; working answer, claude-opus-5-5, grader_fallback (OW-25); not Fable's ruling):
- **1:15-26**: the Judas passage (1:18-19) inside Peter's speech and the double Psalm citation (1:20): speech extent. Expected medium_low.
- **2:36-41**: speech end at 2:36 against the dialogue 2:38-40 and the summary 'many other words'. Expected medium_low.
- **3:26-4:4**: the temple speech ends by interruption (4:1) and runs straight into the arrest. Expected medium_low.
- **7:1-2**: the question that the speech answers (7:1) against the frame verb and address (7:2). Expected medium_low.
- **9:19-20**: the healing closes and the Damascus stay opens inside 9:19 (RP mid-verse pilcrow). The RP mid-verse pilcrow at 9:19 is EXTRACTED from pmarks_Acts.json (measure_a2_acts.py). Expected medium_low.
- **9:31**: the notice closes 9:1-30 or the whole of 8:4-9:31. Expected medium_low.
- **10:23-24**: the lodging closes and the departure opens inside 10:23 (RP mid-verse pilcrow). The RP mid-verse pilcrow at 10:23 is EXTRACTED from pmarks_Acts.json (measure_a2_acts.py). Expected medium_low.
- **16:5-16:11**: a panel notice inside one running journey; vision and we-onset follow. The parent seam 16:5/16:6 stands; the region is the rows' and the rival is named in P22. Expected medium_low.
- **18:24-19:8**: 19:1's return to Paul against the 19:7/19:8 parent seam. The rival 18:28/19:1 is named in P27 and P28. Expected medium_low.
- **19:21-19:23**: the resolve looks back and forward; 19:23 returns to Ephesus. Expected medium_low.
- **19:35-19:41**: the clerk's speech end and the dismissal lie inside one SBLGNT verse. SBLGNT's placement is MEASURED by measure_a2_acts.py; §6 already bars a row seam there. Expected medium_low.
- **21:15-21:17**: the going-up and the arrival are told twice. The rival 21:14/21:15 is named in P33. Expected medium_low.
- **21:37-22:2**: frame and address across a chapter division; the narrator's aside at 22:2. Expected medium_low.
- **23:10-23:12**: the Lord's night appearance as close, hinge or opener. The rival 23:10/23:11 is named in P36. Expected medium_low.
- **25:23-26:2**: Festus's presentation, the permission and the gesture before the defence. Expected medium_low.

## §8 Register and hygiene

This section is copied verbatim into every writer brief.

1. **Register.** Write as a planning record for scholars and future agents: plain, exact and attributed. State what the text does, not what it means for a tradition.
2. **Quotations.** Quote Greek from RP, sliced by script from Acts_rp.txt; never type, re-accent or re-punctuate Greek. Quote SBLGNT only to disclose a difference, and quote WEB only from Acts_web_clean.txt. Every quotation carries its witness name, and each brief carries these attribution lines: Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation. World English Bible (WEB); its attribution terms travel with any quotation.
3. **Tiers.** Every claim carries its tier in the one allowed form: the tier word in capitals, in square brackets, directly after the claim. For example: an RP pilcrow stands at 6:8 [EXTRACTED]. A required field with a factual sentence and no tier word is a defect, not a note. A negative claim ("no mark here") is MEASURED only when a named sweep checked the span, and INFERRED otherwise. The presence of a mark is EXTRACTED; what the mark shows is INFERRED. Acts has no language zone, so a language-zone claim is a defect.
4. **Spans.** Spans are `C:V-C:V` on the WEB face, with an ASCII hyphen. Refs are offset zero, with no dual. A span never starts or ends on 8:37, 15:34 or 24:7. A web: token never names 8:37, 15:34 or 24:7; an rp: token never names 8:37 or 15:34; an sbl: token never names 8:37, 15:34, 19:41, 24:7 or 28:29. No row seam falls between 19:40 and 19:41, because SBLGNT prints 19:41's words at the end of its own 19:40.
5. **Evidence that never counts.** WEB paragraphs, WEB quotation marks, WEB footnote sites, capitals, punctuation, chapter and verse numbers, and length or balance never drive or corroborate a seam. An RP pilcrow informs and never decides. An SBLGNT sign marks a variant site only.
6. **Reception.** A contested reading is reported neutrally and attributed to a tradition only where the hardness entry names one (REPORTED), and is otherwise marked as unattributed; a row never adjudicates one, and none moves a seam. The contested readings are those at 2:38-39 and the household baptisms (16:15, 16:33); 2:1-4, 8:14-17, 10:44-46 and 19:1-7; 1:15-26 and 14:23; 6:1-6; 15:1-29; 20:7; 20:17 and 20:28; 13:48; 2:42-47 and 4:32-35; 5:1-11; 3:21; and 17:22-31. Source, composition and authorship theories, including any inference from the first person plural, are metadata in prose only.
7. **Disclosure.** Each row states:
   - every mark relevant to its span: the mark on its first verse, every interior mark, and the mark on the verse after its last;
   - every SBLGNT sign verse in its span;
   - every zone verse it holds (19:41, 24:6, 24:7, 24:8, 28:29) and every verse-division shift pair it holds (2:10/2:11, 2:47/3:1, 3:19/3:20, 5:39/5:40, 13:32/13:33, 13:38/13:39, 24:18/24:19; and the 25:7/25:8 boundary-adjacent variant), disclosing both witnesses' division by slicing.
8. **No placeholders.** No row field holds a placeholder: TBD, TODO, XXX, ???, an angle-bracket or brace placeholder, or a bare ellipsis standing for omitted evidence.
9. **Unquoted runs.** No run of consecutive witness words stands unquoted: 4 consecutive Greek skeleton words, or 6 consecutive English words (lower-cased, punctuation stripped, a hyphenated word counted as one), compared with the row's own span and every verse the field cites; both lengths are ASSUMED until the tool's must-fail fixtures calibrate them.
10. **Line endings.** Files are UTF-8 with LF line endings only.

## §9 Writer part plan

| id | span | verses | parents | internal parent seams |
|---|---|---|---|---|
| W01 | 1:1-2:47 | 73 | P01, P02, P03 | internal parent seam 1:14/1:15; internal parent seam 1:26/2:1 |
| W02 | 3:1-5:42 | 105 | P04, P05, P06 | internal parent seam 4:22/4:23; internal parent seam 5:16/5:17 |
| W03 | 6:1-8:3 | 78 | P07, P08 | internal parent seam 6:7/6:8 |
| W04 | 8:4-9:43 | 79 | P09, P10, P11, P12 | internal parent seam 8:25/8:26; internal parent seam 8:40/9:1; internal parent seam 9:31/9:32 |
| W05 | 10:1-12:24 | 102 | P13, P14, P15, P16 | internal parent seam 10:48/11:1; internal parent seam 11:18/11:19; internal parent seam 11:30/12:1 |
| W06 | 12:25-14:28 | 81 | P17, P18, P19 | internal parent seam 13:12/13:13; internal parent seam 13:52/14:1 |
| W07 | 15:1-16:40 | 80 | P20, P21, P22, P23 | internal parent seam 15:35/15:36; internal parent seam 16:5/16:6; internal parent seam 16:15/16:16 |
| W08 | 17:1-19:41 | 103 | P24, P25, P26, P27, P28, P29 | internal parent seam 17:15/17:16; internal parent seam 17:34/18:1; internal parent seam 18:23/18:24; internal parent seam 19:7/19:8; internal parent seam 19:20/19:21 |
| W09 | 20:1-21:26 | 64 | P30, P31, P32, P33 | internal parent seam 20:16/20:17; internal parent seam 20:38/21:1; internal parent seam 21:16/21:17 |
| W10 | 21:27-23:35 | 79 | P34, P35, P36 | internal parent seam 22:29/22:30; internal parent seam 23:11/23:12 |
| W11 | 24:1-26:32 | 85 | P37, P38 | internal parent seam 25:12/25:13 |
| W12 | 27:1-28:31 | 75 | P39, P40, P41 | internal parent seam 27:44/28:1; internal parent seam 28:16/28:17 |

**Why twelve parts.** Twelve parts give a mean near 84 verses. No part breaks a parent, and every part boundary is a parent seam. A part may hold several parents, and each internal seam is declared above, so the reviewer of that part holds both sides of it. Review depth is balanced by load rather than by length:
- **Smaller parts for the densest cruxes:**
  - W01 holds the Luke overlap, the first long speech with two quotations, and the first reception cluster.
  - W03 holds Stephen's speech and its witness differences.
  - W06 holds 12:25, the 13:32/13:33 shift and a three-part quotation.
  - W07 holds the decree and the first we-onset.
  - W12 holds the voyage and the open ending.
- **Larger parts for longer runs of narrative:** W02 and W05 carry more verses but fewer cruxes. W08 does not fit that description: by this record's own lists it carries the heaviest or the second heaviest load of any part (a1 lists: W11 10, W08 9; a2 lists: W08 12, W11 11; table below). It stands as one part, because this fix-up round moves no part boundary (a2 brief), because its load is mostly parent seams and row-level regions rather than text-critical cruxes, and because a split would not change the limit of three lanes at a time. Splits at 17:34/18:1 or 18:23/18:24, both parent seams, are recorded for the orchestrator and Fable (a2, C2 H; working answer, claude-opus-5-5, grader_fallback (OW-25); not Fable's ruling).
- **Kept together on purpose:**
  - W05 keeps both tellings of Cornelius's story (internal parent seam 10:48/11:1) in one reviewer's hands.
  - W11 keeps the Felix, Festus and Agrippa hearings together.
- The three tellings of Paul's call fall in W04, W10 and W11 and are joined by convention C5.

At most 3 lanes run at a time (OW-31).

**Part loads** (a2, C2 H; MEASURED by measure_a2_acts.py, part_load, over this record's own lists: internal parent seams; prepared-target pieces by first verse; section 7 regions by first verse, the shifts counted as the eight §3 table pairs, and the regions added in a2 from C2 included; distinct zone refs):

| part | verses | internal parent seams | target pieces | §7 regions | zone refs | load (a2) | load (a1 lists) |
|---|---|---|---|---|---|---|---|
| W01 | 73 | 2 | 2 | 5 | 0 | 9 | 7 |
| W02 | 105 | 2 | 1 | 5 | 0 | 8 | 7 |
| W03 | 78 | 1 | 1 | 2 | 0 | 4 | 3 |
| W04 | 79 | 3 | 2 | 2 | 1 | 8 | 6 |
| W05 | 102 | 3 | 1 | 1 | 0 | 5 | 4 |
| W06 | 81 | 2 | 2 | 2 | 0 | 6 | 6 |
| W07 | 80 | 3 | 2 | 1 | 1 | 7 | 6 |
| W08 | 103 | 5 | 2 | 4 | 1 | 12 | 9 |
| W09 | 64 | 3 | 1 | 1 | 0 | 5 | 4 |
| W10 | 79 | 2 | 1 | 3 | 0 | 6 | 4 |
| W11 | 85 | 1 | 3 | 4 | 3 | 11 | 10 |
| W12 | 75 | 2 | 2 | 2 | 1 | 7 | 7 |

## §10 Self-checks

**How a reviewer tests this record against the bytes:**
1. Re-run `_validate_strategy_acts.py` on the two files. It re-sums the parents and parts over acts_lib.WEB_VERSES and checks the tokens, the seam disclosures, the headings, the lens record and the coverage.
2. Re-slice every «quotation» against its named witness. gen_strategy.py refuses to write if any slice fails, and reports its count above.
3. Re-run s03_measure.py, s04_more.py and s05_shifts.py, compare their outputs with the counts cited here, and check the five panel notices and the eight shifts by slicing.
4. For each §5 seam, confirm both stated sides from RP, and confirm that no seam's only ground is a WEB mark or an RP pilcrow.
5. Confirm that the device-inventory items, the scrutiny targets and the zone refs in the plan are verbatim.

**Conventions settled before the writers run** (rule 12, method record section 5). Each is given as a pattern and the check it needs. Whether each check exists yet is not this lane's to settle.

- **C1, device onsets.**
  - Pattern: no row whose only onset ground is a device-family hit. Every row's onset evidence names a frame-change kind from {time, place, cast, audience, travel} and quotes it from RP.
  - Check: a row-form validator member that fails on a row whose onset field lacks a frame-change kind.
- **C2, notice scope.**
  - Pattern: the five panel notices are parent ends. A row holding 2:41, 2:47, 4:4, 5:14, 11:21 or 11:24 states the notice's scope (closes_preceding, opens_following or stands_alone) and argues both sides.
  - Check: a field check keyed to that verse list.
- **C3, a speech and its frame.**
  - Pattern (working default, a2, C2 A and B): at each interruption verse (4:1, 10:44, 22:22, 26:24) and each reaction verse (2:37, 7:54, 13:42, 17:32) the row weighs two rivals from both sides: the verse closes the speech row, or it opens the next row. The default is that it opens the next row; a writer may depart from it with stated evidence, and no row seam falls inside a verse. A speech row's first verse is argued as §2 rule 4 states. Each of the twelve speech-end and reaction pairs of §5 lies in one parent.
  - Check: a row-level arm over those verse lists. The parent arm is MEASURED here.
- **C4, quotation extent.**
  - Pattern: each of 2:16-2:21, 2:25-2:28, 8:32-8:33, 13:33-13:35, 15:15-15:18 and 28:25-28:27 lies inside one row. 15:18 is inside, whatever its status, and 13:32's words are disclosed under the shift.
  - Not exhaustive (a2, C1 D11; working answer, claude-opus-5-5, grader_fallback (OW-25); not Fable's ruling). The inventory's other CITATION formula verses (1:20, 2:34, 7:42, 7:48, 23:5) have no extent fixed here. For each, and for any quotation this list misses, the row argues the extent from the speech's own signals (the formula, the speaker's resumption, a renewed address) and weighs the rival extents from both sides. The preferred default is that a quotation stays in one row with its formula verse; a writer may depart from it with stated evidence. The six spans above are containment defaults of the same kind and fix no row's first or last verse. Each row records the source the text itself names, quoted from RP, never a source the text does not name: RP 2:16 «τοῦ προφήτου Ἰωήλ,»; RP 2:25 «Δαυὶδ γὰρ λέγει»; RP 8:28 «τὸν προφήτην Ἠσαΐαν.»; RP 13:33 «ἐν τῷ ψαλμῷ τῷ δευτέρῳ»; RP 15:15 «οἱ λόγοι τῶν προφητῶν,»; RP 28:25 «διὰ Ἠσαΐου τοῦ προφήτου»; RP 1:20 «ἐν βίβλῳ Ψαλμῶν,»; RP 2:34 «Οὐ γὰρ Δαυὶδ»; RP 7:42 «ἐν βίβλῳ τῶν προφητῶν,»; RP 7:48 «ὁ προφήτης λέγει,»; RP 23:5 «γέγραπται γάρ,». 23:5 names no source.
  - Check: a span-containment arm.
- **C5, retold accounts.**
  - Pattern: the retold portions of 11:4-17, 22:6-16 and 26:12-18 fall in speech rows of their own parents; where each retelling's rows begin and end is argued by the rows from the speech's own signals and is not fixed here. Each such row names the account it retells (9:1-19 or 10:1-48) in a cross-reference field, and differences between the tellings (9:7 against 22:9) are disclosed with both witnesses sliced and never used as seam grounds.
  - Check: a field check for the cross-reference, plus reviewer reading.
- **C6, embedded letters.**
  - Pattern: 15:23-15:29 and 23:26-23:30 each lie inside one row, and the 23:30 farewell's witness split is disclosed.
  - Check: a span-containment arm.
- **C7, witness-difference disclosure.**
  - Pattern: the §3 rules 3(a) and 3(b), reading the warrant, counterevidence and rival fields and every quotation field. A quotation in a field left out supports no seam and no rejection.
  - Check: the sign-listing arm and the difference-disclosure arm, keyed to pmarks_Acts.json.
- **C8, zone references.**
  - Pattern: the §3 token rules, plus the disclosures for 19:40-41, 24:6-8 and 28:29.
  - Check: the validator's token arm, applied to rows.
- **C9, verse-division shifts.**
  - Pattern: a row whose first or last verse belongs to one of the seven shift pairs (or to the 25:7/25:8 boundary-adjacent variant) discloses both witnesses' division by slicing.
  - Check: a row arm keyed to the shift list. That list must first be pinned (phase0_defects); until a Phase 0 file pins it, the measured list is lane A2's a2_measure.json (measure_a2_acts.py).
- **C10, tier form.**
  - Pattern: the bracketed capital tier word after the claim, required in the evidence, counterevidence, rival and disclosure fields.
  - A negative claim ("no mark here") is MEASURED only when a named sweep checked the span, and INFERRED otherwise.
  - The presence of a mark is EXTRACTED; what the mark shows is INFERRED.
  - Acts has no language zone, so a language-zone claim is a defect.
  - The provenance file name goes in the row's provenance field, never in its prose.
  - Check: a regex arm that fails on a required field with no tier word.
- **C11, placeholders.**
  - Pattern: no field contains TBD, TODO, XXX, ???, an angle-bracket or brace placeholder, or a bare ellipsis standing for omitted evidence.
  - Check: a regex arm.
- **C12, unquoted runs.**
  - Pattern, for Greek: 4 consecutive greek_lib.skeleton words.
  - Pattern, for English: 6 consecutive words under acts_lib.norm_english, lower-cased, with punctuation stripped and a hyphenated word counted as one.
  - Both run lengths are ASSUMED until the tool's must-fail fixtures calibrate them.
  - Fields scanned: every prose field, tags and glosses included, except the quotation fields.
  - Compared with: the row's own span plus every verse the field cites.
  - Check: a tool with a must-fail fixture for each clause.
- **C13, mark direction.**
  - Pattern: each layer marks a paragraph's first verse. A claimed front-seam mark must stand on the row's first verse and an end-seam mark on the verse after its last.
  - Check: a disclosure arm with an off-by-one signature and a span-scoped absence arm.
- **C14, the silent pilcrow layer.**
  - Pattern: no row cites the absence of an RP pilcrow at a chapter's first verse as evidence.
  - Check: a regex arm on rows whose span starts at verse 1.
- **C15, reception neutrality.**
  - Pattern: no row field states a contested reading of §4 as the text's meaning without attribution.
  - Check: reviewer reading; it is not a form check.

Cross-check of the conventions against each other:
- C10 puts file names in the provenance field and C12 scans prose fields, so they do not collide.
- C3 and C4 are compatible: quotations sit inside speech rows.
- C9 and C13 both key on a row's edges, and a row may owe both disclosures.

A convention changed by a ruling after the writers have run is applied to every row in one sweep, or the close record lists by row id every row left in the earlier form.

**Pre-writer obligations of the method record** (sliced by gen_strategy.py from the allowed ranges of BIBLE_CHUNKING_METHOD.v9.md):

| method line | obligation (first words, sliced) | where this strategy meets it |
|---|---|---|
| 230 | 1. [pre-writer] Before the writer brief is built, the strategy gives the convent | §10 C1-C15: every convention is given as a pattern and the check it needs; whether each check exists is not this lane's to settle. |
| 231 | 2. [pre-writer] For the tier layer (section 18) the strategy fixes, before any r | §10 C10: the fields, the one annotation form, and the tiers of negative and mark-layer claims (Acts has no language zone). |
| 232 | 3. [pre-writer] The same holds for placeholder strings, and for reference notati | §10 C11 (placeholders) and C8 (zone-verse references). |
| 233 | 4. [pre-writer] Check the conventions against each other before the writers run. | §10 cross-check line: C10 and C12 are stated so that they do not collide (the file name goes in the provenance field, never in row prose). |
| 234 | 5. [pre-writer] A convention introduced or changed by ruling after the writers h | §10 last paragraph: a later ruling is applied in one sweep, or the close record lists the rows left in the earlier form. |
| 316 | 3. [pre-writer] There are two duties and two checks. (a) Every sign verse inside | §3 and §10 C7: duties (a) and (b), restated so as to reach every case the record's text reaches. |

## §11 Lens record (OW-19)

**Count: 3.** Two blind lanes are the floor on every unit group, and the third lane is of kind CROSS_BOOK, on every unit group.

**Why CROSS_BOOK:**
- Acts' connections axis is severe (EXTRACTED).
- Its opening overlaps Luke 24:36-53 (REPORTED).
- It tells Paul's call three times and Cornelius's story twice.
- Its speeches cite scripture at length (the ten CITATION formula verses are EXTRACTED, §2; the length is REPORTED by lane S from its sweeps, which are not pinned to lane A2).

**When the third lane counts.** It counts as decorrelated (rung 2, a different evidence base) only if its brief pins cross-book witness slices that the floor lanes do not read: Luke 24:36-53, Gal 1:15-2:14, Rom 15:25-32 and 1 Cor 16:1-4, in RP, SBLGNT and WEB. Without those pins it reaches rung 1 only. It is then recorded as one correlated voice with the floor lanes, and a 2-1 split is never reported as a majority. With or without those pins, Luke's text and the Pauline letters stay metadata in prose: never boundary evidence or counterevidence for an Acts seam, and the 1:1-14 overlap with Luke is disclosed, never measured.

**Why not the other kinds.** RECEPTION_TRADITION and ORIGINAL_LANGUAGE_OR_VERSIONAL are not chosen, because no reception source, ancient version or Western witness is staged (OW-35). Either lane would rest on no pinned file.

**Model.** Every lane runs on claude-opus-5-5 (OW-25). Model-family decorrelation is unavailable, so the floor is decorrelated by brief, reading order and pinned evidence.

## Provenance and limits

- **Inputs.** All 18 inputs pinned in lane S's brief were verified by sha256 before use (REPORTED by lane S), and lane S wrote only in its OUT directory. Counts cite their script; the scripts and their outputs (s03_out.json, s05_out.json) sit beside this file.
- **What lane S read.** It read the witnesses only through sliced heads, tails and sweeps, never whole. Content descriptions in §5 and §7 beyond those slices are INFERRED from general reading and are for the writers to verify.
- **Not settled here.** No row is pre-decided. The device-onset rule, the panel frame, 12:25, the conventions C3, C4 and C5, the shift handling, the 24:6-8 handling and the family membership all go to Fable at the campaign's end (OW-28).
- **for_fable_end_review, added in a2.** These are working answers on claude-opus-5-5 as a recorded grader_fallback (OW-25), not Fable's ruling; each is also an item of the plan's for_fable_end_review:
  - C1 D01: Verse-division shifts: are seven pairs under the alignment definition, with 25:7/25:8 outside the count as a boundary-adjacent variant, the right list for C9? Working answer: Seven, as §3 now defines and lists them; 25:7/25:8 is disclosed like a shift but not counted.
  - C1 D08: Provenance: 34 MEASURED claims now name lane A2's measure_a2_acts.py and two are lowered to REPORTED; is that adequate backing while lane S's scripts are unpinned? Working answer: Yes as a working answer: each claim was re-made from the pinned files and asserted.
  - C1 D11: Quotation extents beyond C4's six spans (1:20, 2:34, 7:42, 7:48, 23:5): is a default (the quotation stays in one row with its formula verse) enough, or should C4 fix them? Working answer: A default the rows may depart from with evidence; each row records the source the text names, sliced from RP.
  - C2 A: Speech end: does an interruption or reaction verse open the next row (the default) or close the speech row (the rival, the audience-reaction close)? Working answer: Default: it opens the next row; the row argues the rival from both sides.
  - C2 B: Speech start where the introduction or question and the address stand in different verses (7:1/7:2, 13:15/13:16, 21:40/22:1, 26:1/26:2): which verse opens the speech row? Working answer: Default: the verse holding the frame verb (7:2, 13:16, 21:40, 26:1); the row argues the rival.
  - C2 E: Tradition attribution: only the hardness entry's own names are used and most readings stay unattributed; should a reception source be staged? Working answer: Not in this pass (OW-35); rows mark unattributed readings as such.
  - C2 H: Part plan: W08 carries one of the two heaviest loads; should it be split (17:34/18:1 or 18:23/18:24) in a later round? Working answer: It stands in this round, which moves no part boundary; the loads are stated in §9.
  - C2 device_onsets gap: May a vision, an angel's command or the Lord's appearance close or open a unit (23:11 ends P35; 8:26 opens P10)? Working answer: Under §2 rule 1 none does so by itself: 8:26 opens P10 on its place change, and 23:11 as close, hinge or opener is weighed by the rows (the rival is named in P36).
- **Unavailable.** The SBLGNT apparatus, every Western and versional witness, the Septuagint text of the cited scriptures, Luke's text and ACT24.csv's own 24:6 and 24:8 are not staged for reading here. Every claim about them is REPORTED or UNAVAILABLE.
