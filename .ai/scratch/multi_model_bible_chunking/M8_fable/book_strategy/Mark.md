# Mark book strategy (Phase 0, lane S, attempt mark_strategy_a1, execution mark_strategy_a1#e1)

Face: WEB. Witnesses (OW-31): RP primary, SBLGNT secondary, WEB the translation. Model claude-opus-5-5; grader_role: architect, grader_fallback (OW-25). OW-13 gives this role to Fable; running it on claude-opus-5-5 is a recorded downgrade, not an equivalence. Track: STANDARD, with the eight prepared scrutiny targets carried as FLAGGED REGIONS (EXTRACTED: mark_start_readiness.v1.json).

Tiers (OW-18): MEASURED names the script in this lane's OUT that produced the value (probe1.py to probe4.py, build.py); EXTRACTED names the pinned file read by script; REPORTED is a source's unchecked claim; INFERRED is this strategy's reasoning; ASSUMED is a working assumption; UNAVAILABLE means the evidence is not staged. The scripts' outputs are not pinned inputs, so another lane reading a MEASURED value here holds it as REPORTED until it re-measures it. Every Greek and English quotation below is sliced by build.py from the pinned witness files and collated against them before the file is written (116 slices checked, 0 failures: REPORTED, the authoring lane's self-count, as build.py is not pinned; blind check C1's own collation of 108 Greek runs found every Greek quotation a byte slice of RP or SBLGNT. a2, C1-D17); none is typed. Opening-words cells, RP seam cells, device lists and every count in double figures are inserted by build.py.

Version a2 (orchestrator reconcile, 2026-12-09; OW-40 fix-up round 1): a1 corrected by the 24 exact corrections of blind checks C1 (13) and C2 (11), applied by make_a2_mark.py from each lane's own JSON and count-asserted (C1-D11 and C2-D07 share one find and are merged), with the orchestrator's working answers on C1-D09, C1-D15, C1-D16, C1-D17 and C2-D06. No parent seam, part or verse count moved. Five for_fable_end_review items added.

## §1 Objective and shape

Objective: a parent spine for Mark that writers can row without straddling a parent seam. Every seam is driven by the text's own signals and argued on both faces. Every witness difference is disclosed and none is decided. Every contested macro seam sits inside one writer part, so that one reviewer holds both sides of it.

Adopted frame (INFERRED from the sweeps named below): seven movements, with parent seams drawn only where a place, time or cast signal stands.
- Prologue 1:1-1:13.
- Galilee and its surroundings 1:14-8:26.
- The way 8:27-10:52.
- Jerusalem before the passion 11:1-13:37.
- The passion 14:1-15:47.
- The tomb 16:1-16:8.
- The longer ending 16:9-16:20, a parent of its own as a working answer; whether 16:9-20 is one parent is the owner's open question (§7).

Shapes tested. Each verse list is a sweep's output; each verdict is INFERRED. The full record is report.json tested_shapes.

1. Geographic shape. ADOPTED as the frame, with its two contested seams argued rather than assumed. Place stems on the RP skeleton (s04, probe4.py): Galilee stems stand in 13 verses (1:9 1:14 1:16 1:28 1:39 3:7 6:21 7:31 9:30 14:28 14:70 15:41 16:7). Jerusalem stems stand in 11 verses (1:5 3:8 3:22 7:1 10:32 10:33 11:1 11:11 11:15 11:27 15:41); the city is first a destination at 10:32-33, is approached at 11:1, and is entered at 11:11, 11:15 and 11:27. Sea stems stand in 15 verses (1:16 2:13 3:7 4:1 4:39 4:41 5:1 5:13 5:21 6:47 6:48 6:49 7:31 9:42 11:23), all but 9:42 and 11:23 before 8:27.
   - Prologue extent: 1:13/1:14 adopted. At 1:14 a time clause (after the Baptist is handed over), the entry into Galilee and a proclamation summary stand together (sweep hits at 1:14: the time preposition and the proclamation stem in s03, the Galilee stem in s04); the RP pilcrow at 1:14 informs. The rival 1:15/1:16 rests on the ευαγγελι- stem at 1:1 1:14 1:15 8:35 10:29 13:10 14:9 16:15 (s04), read as an inclusio of 1:1 with 1:14-15. It is recorded at grade C, and both seams sit inside part W1.
   - Start of the way: 8:26/8:27 adopted; the rival 8:21/8:22 is recorded (shape 3 and §7).
   - Against the frame as a geographic one: by region alone the larger turn is 10:1 (Judea and beyond the Jordan), not 8:27; 9:30 passes through Galilee and 9:33 returns to Capernaum, so the movement named the way opens on the way notice of 8:27, not on a change of region. The movement names are descriptive; only the parent seams of §5 bind rows (INFERRED).
2. Two-halves shape hinged on 8:27-30. Kept as corroboration of the 8:26/8:27 seam, never as a seam source of its own.
   - For: the confession at 8:29 (CONFESSION; EXTRACTED); every passion prediction falls after it (PASSION_PREDICTION 8:31, 9:31, 10:34; EXTRACTED); a teaching onset opens new content at 8:31 (TEACHING_ONSET; EXTRACTED); immediacy thins after it (18 of the 25 IMMEDIACY RP verses fall before 8:27 and 7 after; build.py over IMMEDIACY_PAIRS).
   - Against: halves are a reading of the whole book and give no seam below the parent level, and the hinge's exact verse is the open question of shape 3.
3. Two-halves shape hinged on 8:22-26, and the way framed by two blind men. Tested; NOT adopted as the parent seam.
   - For: the stem τυφλ- stands only at 8:22 8:23 10:46 10:49 10:51 (s04), framing the way; RP pilcrow at 8:22 (informs).
   - Against: the way notice ἐν τῇ ὁδῷ marks the journey first at 8:27 and last at 10:52 (WAY_NOTICE at 8:3 8:27 9:33 9:34 10:32 10:52; EXTRACTED; 8:3 is inside a speech about the crowd fainting on the road). The second blind man therefore stands inside that inclusio and the first outside it. 8:22 also lands at Bethsaida, the destination the boat set out for at 6:45, which ties 8:22-26 back to the sea crossings (INFERRED from reading 6:45 and 8:22).
   - 8:22-26 is one row either way, so the choice moves no row. The rival 8:21/8:22 is recorded at grade C; both seams sit in part W5.
4. Cycle shape (each Galilean section opens with a summary and a call and closes with a rejection or a plot). Measured and partly adopted: its seams coincide with parent seams at 1:14 and 3:7, and its other seams fall inside parents. All hits are s03/s04 sweeps.
   - Openings: a proclamation summary at 1:14, then a call at 1:16-20 (εκαλεσεν at 1:20). A withdrawal summary at 3:7-12 (ανεχωρ- 3:7; πληθοσ 3:7-8; εθεραπευ- 3:10; οσοι 3:10), then the making of the twelve at 3:13-19 (προσκαλ- 3:13; δωδεκα 3:14). A teaching summary at 6:6b (περιηγ- 6:6), then the sending of the twelve at 6:7-13 (προσκαλ- and δωδεκα at 6:7).
   - Closings: a plot at 3:6 (συμβουλιον and απολεσ- at 3:6); unbelief at 6:3-6a (εσκανδαλ- 6:3; απιστι- 6:6); incomprehension at 8:14-21 (συνιε- or συνηκαν at 6:52 7:14 8:17 8:21).
   - Against its use as a seam source: the third opening falls mid-verse in 6:6 (RP mid-verse pilcrow, §4), which a verse-face parent cannot cut. Its third close at 8:21 competes with the way inclusio at 8:27. So the cycle shape gives the rival 8:21/8:22 its weight, and it leaves to the writers of P07 which row takes 6:6 whole (§4).
5. The way keyed to the passion predictions. Kept as a description of parts W5 to W7, not as a seam source. Each prediction (8:31, 9:31, 10:33-34) follows a travel notice one to three verses earlier (8:27, 9:30, 10:32). The travel notice, not the prediction, is the driver named in §5 (device-onset rule, §2).
6. Passion-and-ending shape. ADOPTED for 14:1-16:20: 14:1-15:47, then 16:1-16:8, then 16:9-16:20, each seam on the text's own signals (§5); the single parent 16:9-16:20 is a working answer to the owner's open question on its parent count (§7). Inside the passion the parent seam is 14:25/14:26: the amen saying closes the meal at 14:25 (AMEN_SAYING; EXTRACTED) and the departure to the Mount of Olives opens 14:26 (s04). The rival 14:31/14:32 (arrival at Gethsemane, s04) is recorded at grade B.
7. Added: a Jerusalem-days shape. Its day and hour notices stand at 11:12 (next day), 11:19 (evening), 11:20, 15:1 and 16:2 (morning), 14:1 and 14:12 (Passover), 14:17 and 15:42 (evening) and 16:1 (sabbath past): s03 hits, with the Passover stem from s04 and 15:1 from TIME_NOTICE. Tested; NOT adopted as the seam source: 11:19 and 11:20 fall inside the fig-tree intercalation, and the days give no seam inside 11:27-13:37. Its notices are onset evidence where they stand at a scene head.

Result: 24 parents and 11 parts, each tiling the 678 WEB verses (re-summed by the validator from verse_inventory.json; MEASURED).

## §2 Device matrix

The family rows are EXTRACTED from mark_device_inventory.json: its citation_sweep_constants hold the RP *_PAIRS lists, the SBLGNT-only lists and the family_role labels. Roles are the inventory lane's labels and go to Fable unchanged. The last two rows are this lane's sweeps (s03, probe3.py: verse-initial movement stems, and summary stems), MEASURED as lexical hits; reading a hit as a seam signal is INFERRED.

| family | role (EXTRACTED) | RP verses (EXTRACTED) | SBLGNT-only | use in this strategy (INFERRED) |
|---|---|---|---|---|
| IMMEDIACY | onset_candidate | 1:10 1:12 1:18 1:20 1:21 1:29 1:30 2:2 2:8 4:5 5:29 5:30 5:42 6:27 6:45 6:50 7:35 8:10 9:15 9:24 10:52 11:2 11:3 14:43 15:1 | 1:23 1:42 2:12 14:72 | texture; opens no parent alone (device-onset rule); a row only with an independent signal; 15:1 is a parent onset whose driver is the morning notice |
| SEQUENCE_PALIN | evidence | 4:1 7:31 12:4 12:5 14:39 | 14:40 | evidence; 4:1 is a parent onset driven by the teaching onset beside the sea; 12:4-5 sit inside a parable and 14:39 inside Gethsemane, opening nothing |
| SEQUENCE_EGENETO | evidence | 1:9 2:15 2:23 4:4 4:39 9:7 9:26 | - | texture; row-onset evidence at 1:9, 2:15 and 2:23 beside a time or cast change; inside scenes elsewhere |
| AMEN_SAYING | onset_candidate | 3:28 6:11 8:12 9:1 9:41 10:15 10:29 11:23 12:43 13:30 14:9 14:18 14:25 14:30 | - | close-face evidence where it ends a speech before a narrator onset (9:1, 12:43, 14:25); at most a row onset elsewhere (§2 ruling, for Fable) |
| SON_OF_MAN | evidence | 2:10 2:28 8:31 8:38 9:9 9:12 9:31 10:33 10:45 13:26 14:21 14:41 14:62 | - | texture only |
| PASSION_PREDICTION | onset_candidate | 8:31 9:31 10:34 | - | opens no parent; each follows the travel notice that drives the parent onset (8:27, 9:30, 10:32) |
| SON_OF_MAN_HANDED_OVER | evidence | 9:31 10:33 14:21 14:41 | - | texture; membership question carried to Fable (device item 2) |
| SILENCE_COMMAND | closing_candidate | 1:34 1:44 3:12 5:43 7:36 8:26 8:30 9:9 | - | close-face evidence at 3:12, 5:43 and 8:26 (8:26 an RP-only form); inside a running scene it closes nothing |
| CITATION | onset_candidate | 1:2 2:25 7:6 9:12 9:13 11:17 12:10 12:26 14:21 14:27 14:49 15:28 | - | opens a quotation, never a unit; the quotation's extent binds rows (§10 C4) |
| SON_OF_GOD | evidence | 1:1 3:11 5:7 15:39 | - | texture; the 1:1 hit is RP-only (§3) |
| CONFESSION | evidence | 1:11 3:11 8:29 14:61 | - | texture; 8:29 corroborates the hinge (§1 shape 2) |
| HEAVENLY_VOICE | evidence | 1:11 9:7 | - | texture; 1:11 and 9:7 sit inside their scenes |
| TEACHING_ONSET | onset_candidate | 4:1 4:2 6:2 6:34 8:31 12:38 | - | parent onset only at 4:1, beside a place signal; row-onset evidence at 6:2, 6:34, 8:31 and 12:38 |
| KAI_ELEGEN_AUTOIS | evidence | 2:27 4:2 4:11 4:21 4:24 6:10 7:9 8:21 9:1 9:31 12:38 | 6:4 11:17 | speech continuation; at most a row onset inside a discourse (4:11, 4:21, 4:24); 9:1 opens nothing |
| TIME_NOTICE | onset_candidate | 1:9 1:32 1:35 2:20 4:35 6:47 8:1 11:20 13:17 13:24 13:35 14:17 15:1 15:42 16:2 16:9 | - | parent onset at a scene head (4:35, 15:1, 16:9); row onset at 1:9, 1:32, 1:35, 6:47, 8:1, 11:20, 14:17, 15:42 and 16:2; inside speech (2:20, 13:17, 13:24, 13:35) at most a row |
| WAY_NOTICE | evidence | 8:3 8:27 9:33 9:34 10:32 10:52 | - | 8:27 and 10:52 bound the way (§1 shape 3); 10:32 a parent onset; 8:3 and 9:33-34 inside scenes |
| HEARING_REFRAIN | closing_candidate | 4:9 4:23 7:16 | - | closes parable rows at 4:9 and 4:23; 7:16 is RP-only (§3) |
| PLACE_TIME (s03, this lane) | sweep | 101 verses (REPORTED: the authoring lane's self-count of verse-initial movement and time stems by probe3.py and build.py, which are not pinned; blind check C1 could not re-run it. a2, C1-D16) | - | onset evidence, named per seam in §5 |
| SUMMARY (s03, this lane) | sweep | 1:4 1:7 1:14 1:28 1:34 1:38 1:39 1:45 3:2 3:7 3:8 3:10 3:14 3:15 5:20 6:5 6:6 6:11 6:12 6:13 6:56 7:36 10:1 16:15 | - | summary statements as classified below (INFERRED) |

Device-onset decision (rule 11). This is an INFERRED working rule, it goes to Fable, and it is recorded in the plan's cal_no_onset.
- None of the five rule-11 devices opens a parent by itself: an immediacy marker (καὶ εὐθύς / καὶ εὐθέως), καὶ πάλιν, a summary statement, a passion prediction, or the opening of an intercalation.
- Such a verse may open a row only where the row names an independent text signal in the same verse: a change of place, time or cast, a call or commissioning, a discourse onset or the start of a citation.
- A summary statement has no default side. The writer assigns it to the side its own grammar binds: a summary that continues the preceding scene's subject and setting closes it; a summary that opens with a change of place or a new crowd opens what follows. The writer records the rival.
- Device verses at which no parent opens (WEB face; 45 verses): 1:10 1:12 1:18 1:20 1:21 1:28 1:29 1:30 1:32 1:39 1:45 2:2 2:8 2:13 3:20 4:5 4:33 5:21 5:29 5:30 5:42 6:6 6:7 6:12 6:27 6:45 6:50 6:53 7:31 7:35 8:10 8:31 9:15 9:24 9:31 10:34 10:52 11:2 11:3 11:12 12:4 12:5 14:39 14:43 14:53.
- Device verses that coincide with a parent onset, each with the independent driver named in §5: 1:14 (summary; driver the time clause and the entry into Galilee); 3:7 (summary; driver the withdrawal to the sea); 4:1 (καὶ πάλιν; driver the teaching onset beside the sea); 10:1 (summary; driver the move to Judea); 14:1 (an intercalation's opening; driver the Passover time clause); 15:1 (immediacy; driver the morning notice and the council's consultation). Each device verse is listed once.
- The SBLGNT-only immediacy hits (1:23 1:42 2:12 14:72) are disclosed where a row rests on them and never drive.

Summary statements (s03): the summary stems hit at 1:4 1:7 1:14 1:28 1:34 1:38 1:39 1:45 3:2 3:7 3:8 3:10 3:14 3:15 5:20 6:5 6:6 6:11 6:12 6:13 6:56 7:36 10:1 16:15 (MEASURED). Read in context, the summary statements are 1:14-15, 1:28, 1:32-34, 1:39, 1:45, 2:13, 3:7-12, 4:33-34 (τοιαυταισ at 4:33, s04), 6:6b, 6:12-13, 6:53-56 and 10:1 (INFERRED). The other hits (1:4 1:7 1:38 3:2 3:14 3:15 5:20 6:5 6:11 7:36 16:15) stand inside scenes or speech. The device inventory has no summary-statement family (EXTRACTED: its family_role keys); this is reported upward in report.json phase0_defects.

Rulings on interaction (INFERRED, for Fable):
- A closing_candidate family (SILENCE_COMMAND, HEARING_REFRAIN) is tested as a unit's last verse, never as its first. It corroborates a close only where the next verse carries an onset signal: 3:12, 5:43 and 8:26 for silence, and 4:9 and 4:23 for the refrain. A silence command inside a running scene (1:34, 1:44, 7:36, 8:30, 9:9) closes nothing by itself.
- AMEN_SAYING is an onset_candidate in the inventory. Here it is close-face evidence where it ends a speech before a narrator's place or time onset (9:1, 12:43, 14:25), and elsewhere it opens at most a row.
- TEACHING_ONSET and καὶ ἔλεγεν αὐτοῖς inside a speech open at most a row, never a parent. 9:1 continues the speech of 8:34-38, so the chapter division at 8:38/9:1 is not a seam (E-23).
- A citation formula opens a quotation. Where the quotation ends is a row-internal fact (rule 3, §10 C4); the formula opens no unit.
- Time and way notices open a parent only at a scene head: 4:35, 15:1 and 16:9 among the TIME_NOTICE hits, and 8:27 and 10:32 among the WAY_NOTICE hits. Inside speech (2:20, 13:17, 13:24, 13:35; 8:3) they open no parent.
- A change of audience with the same speaker (4:10, 7:14, 7:17, 8:34, 9:28, 10:10, 10:23, 13:3) counts as a cast signal for a row onset and opens no parent by itself (INFERRED, for Fable).

Texture signals, which never open a parent: SON_OF_MAN, SON_OF_GOD, CONFESSION, HEAVENLY_VOICE, SON_OF_MAN_HANDED_OVER, SEQUENCE_EGENETO.

Disclosure objects: the five verses SBLGNT does not print; 1:1 (its υἱ- θεοῦ words are RP-only, §3); 16:8 with the SBLGNT shorter ending; 16:9-20 with the SBLGNT double brackets.

Device-inventory review items. Each item is copied by script into the plan's device_review_items and dispositioned there and here:

- Mark IMMEDIACY class: whether RP εὐθέως and SBLGNT εὐθύς at the same slot are one device for onset purposes, as IMMEDIACY_PAIRS treats them
  - Disposition: Adopted for onset purposes as one class, as IMMEDIACY_PAIRS treats it: argument runs on RP, and the alternation stands at the same slot. The class opens no parent alone (§2 device-onset rule). The SBLGNT-only hits are disclosed where a row rests on them. Carried to Fable unchanged.
- Mark PASSION_PREDICTION membership: whether the handed-over sayings (SON_OF_MAN_HANDED_OVER) outside the prediction verses belong to the passion-prediction class
  - Disposition: Working answer: the handed-over sayings at 14:21 and 14:41 stand inside the supper and Gethsemane scenes and are not prediction-class members for onset purposes; 9:31 and 10:33 are members either way. No seam rests on membership. Carried to Fable.
- Mark SILENCE_COMMAND membership: whether φιμώθητι belongs to the silence-command class
  - Disposition: Working answer: the rebuke at 1:25 stands inside an exorcism scene and closes nothing; it stays outside the class, as the inventory keeps it. No seam rests on it. Carried to Fable.
- Mark CITATION membership: whether the ἀνέγνωτε questions and the fulfilment notices belong to the citation-formula class
  - Disposition: Working answer: the reading questions (2:25, 12:10, 12:26) and the fulfilment notices (14:49; 15:28, RP-only) introduce quotations inside speech or scene and open no unit. They count with the citation class only for the quotation-extent duty (§10 C4). 15:28 is an absent_in_sbl verse (§3). Carried to Fable.

## §3 Numbering, witness and language discipline

Numbering (EXTRACTED from web_greek_offset_map.json; MEASURED by probe1.py and probe4.py):
- identity_throughout is false and ref_offset_zero_throughout is true.
- WEB and RP print 678 verses each; SBLGNT prints 673.
- In every chapter the WEB and RP verse numbers run without a gap from 1 to the chapter's count (MEASURED, probe4.py). That confirms the inventory lane's REPORTED claim.
- SBLGNT's per-chapter count differs from the WEB's only where it omits a verse (EXTRACTED: web_greek_verse_check.json): chapter 7 prints 36 of 37, chapter 9 48 of 50, chapter 11 32 of 33 and chapter 15 46 of 47. A span's WEB verse count is not its SBLGNT count: ask mark_lib.sbl_prints, and never count the SBLGNT face by range.
- No dual is written, no MT-face token exists, and there is no WEB empty marker.
- There is one original language, Greek. The Aramaic words the Greek transliterates are Greek text. There are no language zones.

What each staged witness does at the sites rule 4 names (MEASURED: probe3.py sites; slices by build.py):
- 1:1. RP: Ἀρχὴ τοῦ εὐαγγελίου Ἰησοῦ χριστοῦ, υἱοῦ τοῦ θεοῦ. | SBLGNT: Ἀρχὴ τοῦ εὐαγγελίου Ἰησοῦ ⸀χριστοῦ. | WEB: The beginning of the Good News of Jesus Christ, the Son of God. RP prints the words for Son of God. SBLGNT does not print them and carries a variant sign at the word before. The WEB prints them with no footnote at 1:1 (EXTRACTED: pmarks_Mark.json web_footnote_verses). The SON_OF_GOD hit at 1:1 is RP-only (EXTRACTED: reading_candidates), so no argument, an inclusio with 15:39 included, may rest on it without the disclosure.
- 1:2. RP: Ὡς γέγραπται ἐν τοῖς προφήταις, | SBLGNT: ⸀Καθὼς γέγραπται ἐν ⸂τῷ Ἠσαΐᾳ τῷ προφήτῃ⸃· | WEB: As it is written in the prophets, (opening words). RP names the prophets; SBLGNT names Isaiah inside its sign pair. The WEB carries a footnote at 1:2 (EXTRACTED).
- 7:16, 9:44, 9:46, 11:26, 15:28. RP prints each, for example 7:16 Εἴ τις ἔχει ὦτα ἀκούειν ἀκουέτω. and 15:28 Καὶ ἐπληρώθη ἡ γραφὴ ἡ λέγουσα, Καὶ μετὰ ἀνόμων ἐλογίσθη. SBLGNT prints none of them. The WEB prints each with a footnote at each (EXTRACTED). 7:16 is a HEARING_REFRAIN hit and 15:28 a fulfilment notice (CITATION); both are RP-only (EXTRACTED: gaps G5).
- 16:8. RP ends: καὶ οὐδενὶ οὐδὲν εἶπον, ἐφοβοῦντο γάρ. SBLGNT ends its verse text with καὶ οὐδενὶ οὐδὲν εἶπαν, ἐφοβοῦντο ⸁γάρ. and then prints a double-bracketed passage of 34 words. The passage runs from code point 118 to code point 328 of a 329-code-point verse; the characters there are the opening and closing double brackets (EXTRACTED: pmarks_Mark.json; MEASURED: probe3.py). It begins ⟦Πάντα δὲ τὰ παρηγγελμένα τοῖς περὶ τὸν Πέτρον συντόμως and ends κήρυγμα τῆς αἰωνίου σωτηρίας. ἀμήν.⟧ RP prints no such passage. The WEB 16:8 ends They said nothing to anyone; for they were afraid. and carries two footnotes at 16:8 (EXTRACTED). The footnote text is not staged in pmarks, which records a count per verse; what those footnotes say is UNAVAILABLE here.
- 16:9. RP: Ἀναστὰς δὲ πρωῒ πρώτῃ σαββάτου ἐφάνη πρῶτον Μαρίᾳ τῇ Μαγδαληνῇ, | SBLGNT opens a double bracket at the head of the verse: ⟦Ἀναστὰς δὲ πρωῒ | WEB: Now when he had risen early on the first day of the (opening words). The WEB 16:9 begins with a footnote marker (MEASURED: probe4.py).
- 16:20. RP ends ἐπακολουθούντων σημείων. Ἀμήν. with an amen that SBLGNT lacks. SBLGNT ends ἐπακολουθούντων ⸀σημείων.⟧ and closes its bracket at code point 124 (EXTRACTED). The WEB has no footnote at 16:20 (EXTRACTED).
- All three witnesses print 16:9-20 under the same numbers. The ending is a witness matter, not a numbering one. The codices the hardness file names as ending at 16:8, and every Freer Logion witness, are not staged (UNAVAILABLE).

Disclosure rules, binding on rows (rule 5):
- (a) A row holding 7:16, 9:44, 9:46, 11:26 or 15:28 quotes RP and discloses that SBLGNT prints no such verse.
- (b) A row holding 16:8 discloses SBLGNT's bracketed shorter ending, which has no ref and is never a span.
- (c) A row holding any of 16:9-20 discloses SBLGNT's double brackets.
- (d) A row holding 1:1 or 1:2 discloses SBLGNT's reading there.
- (e) A sign site is not a difference. Before calling a verse a difference, compare both witnesses' words (pmarks rp_sbl_differences lists 501 verses; sign sites stand at 508 verses).

Witness-pair duties (method record §7, rule 3), to be installed as checks before the writers run (§10 C7):
- (a) Every SBLGNT sign verse inside a row's span is listed in the row as a bare location.
- (b) A quotation of RP in a warrant field, at a difference verse, carries the SBLGNT reading when its words fall on or across a sign or are not contiguous in SBLGNT. A difference verse that no quotation touches owes nothing under (b). A hit cleared by hand records its reason: orthography, or a quotation that carries no seam or rival argument.
- The checks read every prose field of a row: warrant, rival, uncertainty, disclosure, gloss and tag. No field is left out, so no quotation can stand outside the check.
- Argument runs on RP. A rival is never rejected on a word SBLGNT lacks.

Difference sites the hardness file names (REPORTED there; MEASURED here by probe3.py and probe4.py; slices by build.py). Each is disclosed where a row rests on it, and none is decided:
- 1:41: RP σπλαγχνισθείς, against SBLGNT ⸀ὀργισθεὶς
- 6:20: RP ἐποίει, against SBLGNT ⸀ἠπόρει,
- 9:29: RP νηστείᾳ. present; SBLGNT has no such word.
- 9:49: RP θυσία ἁλὶ ἁλισθήσεται. present; SBLGNT has no such clause.
- 10:24: RP πεποιθότας ἐπὶ χρήμασιν εἰς present; SBLGNT has no such clause.
- 7:19: RP καθαρίζον πάντα τὰ βρώματα. against SBLGNT ⸀καθαρίζων πάντα τὰ βρώματα.
- 8:26: RP μηδὲ εἴπῃς τινὶ ἐν τῇ κώμῃ. against SBLGNT Μηδὲ εἰς τὴν κώμην ⸀εἰσέλθῃς. RP's second prohibition is the SILENCE_COMMAND hit at 8:26 (present_rp_only; EXTRACTED). A close argued from it at the 8:26/8:27 seam discloses that SBLGNT keeps only the first prohibition.
- 15:39: RP Ἀληθῶς ὁ ἄνθρωπος οὗτος υἱὸς ἦν against SBLGNT Ἀληθῶς ⸂οὗτος ὁ ἄνθρωπος⸃ υἱὸς ⸂θεοῦ

Language discipline (MEASURED: probe3.py lex, in both witnesses):
- Transliterated Aramaic words stand at 3:17, 5:41, 7:11, 7:34, 10:46, 10:51, 11:9-10, 14:36, 15:22 and 15:34. The hardness file's six (3:17, 5:41, 7:11, 7:34, 14:36, 15:34) are all present in both witnesses.
- The gloss formula ο εστιν stands at 3:17 5:41 7:11 7:34 12:42 15:16 15:22 15:34 15:42 in both witnesses; at 12:42, 15:16 and 15:42 it glosses a Latin or Greek term, not an Aramaic one. Example, 7:34 RP: Ἐφφαθά, ὅ ἐστιν, Διανοίχθητι.
- The gloss formula ο εστιν stands in the same verse as the Aramaic word at 3:17, 5:41, 7:11, 7:34, 15:22 and 15:34; it stands at none of 10:46, 10:51, 11:9-10 and 14:36, in either witness (MEASURED: re-measured by check lane C1, s10_verify.py). A quotation of a word at a verse with a gloss carries its gloss (§10 C5).
- Latin loanwords. The hardness file names three (12:42, 15:16, 15:39; REPORTED there). The loanword stems of probe3.py, swept again by build.py on both skeletons (MEASURED), hit as follows; a verse where only RP hits is a spelling difference or a longer RP text, and a row resting on it says so:
    - quadrans (κοδραντ-): RP 12:42; SBLGNT 12:42
    - centurio (κεντυρι-): RP 15:39 15:44 15:45; SBLGNT 15:39 15:44 15:45
    - praetorium (πραιτωρ-): RP 15:16; SBLGNT 15:16
    - legio (λεγεων-): RP 5:9 5:15; SBLGNT none on this stem, but it prints the word spelled λεγιων- at 5:9 5:15: a spelling difference, not an absence (MEASURED: re-measured by check lane C1, s10_verify.py)
    - denarius (δηναρι-): RP 6:37 12:15 14:5; SBLGNT 6:37 12:15 14:5
    - sextarius (ξεστ-): RP 7:4 7:8; SBLGNT 7:4; RP only at 7:8
    - speculator (σπεκουλατ-): RP 6:27; SBLGNT 6:27
    - flagellum (φραγελλ-): RP 15:15; SBLGNT 15:15
    - census (κηνσ-): RP 12:14; SBLGNT 12:14
- The obscure clauses the hardness file names stand in both witnesses: πυγμῇ at 7:3, Ἀπέχει· at 14:41 and ἐπιβαλὼν at 14:72.

Attribution lines, copied verbatim into every writer brief (EXTRACTED: mark_device_inventory.json attribution):
- Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation
- World English Bible (WEB); its attribution terms travel with any quotation

## §4 Marker policy and cross-tradition scope

Three mark types, never conflated:
- (1) An RP pilcrow is one edition's paragraphing. It informs and never decides.
- (2) WEB paragraph markers, footnotes, line breaks and quotation marks are translation formatting. They never drive and never corroborate (E-23).
- (3) An SBLGNT sign, double brackets included, marks a variant site only.

Direction (EXTRACTED from the pmarks notes):
- rp_paragraph_starts records a pilcrow at the verse that begins an RP paragraph, and web_paragraph_starts records the first verse of a WEB paragraph. In both layers a mark at verse N divides N-1 from N.
- In a row's disclosure set (method record §6) the front-seam mark is the mark on the row's first verse, every mark on a later verse of the span is interior, and the end-seam mark is the mark on the verse after the row's last.

Tallies (EXTRACTED from the pmarks tally):
- 84 RP pilcrows at a verse start, plus 2 mid-verse.
- 255 WEB paragraph starts, plus 25 mid-verse entries over 24 verses.
- SBLGNT sign sites at 508 verses, and double brackets at 3 verses.
- 501 RP/SBLGNT difference verses and 38 WEB footnote verses.
- RP and WEB share 71 start verses (recomputed by build.py as the intersection of the two lists; equal to the tally).

Chapter heads:
- None of the 84 RP pilcrows stands at a chapter's first verse, while WEB starts stand at verse 1 of all 16 chapters (MEASURED: probe3.py).
- Whether the RP edition paragraphs at a chapter head is not recorded in pmarks (UNAVAILABLE). An absent RP pilcrow at a chapter's first verse is therefore no evidence of continuity. A row discloses it as "no RP pilcrow recorded; the layer records none at chapter heads". This is reported upward (phase0_defects).

Mid-verse pilcrows:
- RP pilcrows stand inside 3:19 at code point 47 and inside 6:6 at code point 38 (EXTRACTED). The inventory's gap G6 measures these offsets as code points that land at a word start; the slices below agree.
- 3:19 καὶ Ἰούδαν Ἰσκαριώτην, ὃς καὶ παρέδωκεν αὐτόν. / Καὶ ἔρχονται εἰς οἶκον·
- 6:6 Καὶ ἐθαύμαζεν διὰ τὴν ἀπιστίαν αὐτῶν. / Καὶ περιῆγεν τὰς κώμας κύκλῳ διδάσκων.
- A parent cannot cut a verse, and rows are whole verses. So a verse holding a mid-verse pilcrow goes whole to one row, and that row discloses the pilcrow and names the clause on the far side (§10 C10).
- The WEB's mid-verse entries include 3:19 and 6:6. They never drive.

Independence check (method record §4). Translation breaks and parent seams were listed and compared by build.py: there are 23 parent seams. 10 fall at a chapter's first verse (2:1, 4:1, 6:1, 7:1, 10:1, 11:1, 13:1, 14:1, 15:1, 16:1), where the RP layer records no pilcrow and the WEB layer always marks a start. Of the other 13, 11 carry an RP pilcrow at the onset verse (1:14, 4:35, 7:24, 8:27, 9:2, 9:30, 10:32, 11:27, 12:13, 14:26, 16:9) and 10 a WEB start (1:14, 3:7, 4:35, 7:24, 8:27, 9:2, 9:30, 10:32, 11:27, 16:9); 1 carry neither (6:31) (MEASURED: build.py). Coincidence is not evidence: every parent seam in §5 names its own text signal, and a seam where a mark coincides would stand without it.

Cross-tradition scope. The following is METADATA, in prose only, and never a refs entry, boundary evidence or counterevidence:
- readings in witnesses that are not staged: the codices that end at 16:8, the Shorter Ending as other witnesses place it, the Freer Logion, and the five verses as other witnesses print or omit them;
- the SBLGNT apparatus, which is not staged (OW-35), and other critical editions;
- the ancient versions;
- synoptic theories, Markan priority among them, and source and composition theories;
- patristic and later reception.

A disputed passage is a disclosure object. Its textual status is never by itself a reason for a seam or against one. What decides the rows that hold it is the text's own signals, as for any other row: §5 for 16:8/16:9, and §7 for the five verses.

Reception neutrality (rule 7). The hardness file REPORTS these readings as divided between traditions:
- 16:9-20 and its standing in different traditions, with 16:16 and 16:18;
- 10:2-12, 7:19, 13:32, 6:3, 3:28-30, 10:45, 14:22-24 and 2:26.
The strategy reports each one neutrally and attributes it to its tradition. It adjudicates none, and none moves a seam. Two cruxes the hardness file names stand in both witnesses: Ἀβιάθαρ ἀρχιερέως, καὶ at 2:26, and ὥρα τρίτη, at 15:25 (MEASURED: re-measured by check lane C1, s10_verify.py).

## §5 Parent architecture, byte-anchored

build.py slices the WEB opening words and the RP words on both sides of each seam; [fn] markers are removed from the WEB cells. The seam evidence names the text signals on BOTH faces, the close of the parent before and the onset of this one. The sweep tags name the s03/s04 stems that hit. An RP pilcrow note informs only.

Grades (INFERRED; Mark's definitions, not carried from another book):
- A: an onset signal hit by an inventory family or a named sweep, and a closing signal on the near side (a closing family, a summary, a departure, a plot, or a pronouncement that ends a scene).
- B: a strong signal on one face, and content only on the other.
- C: a rival seam of similar strength is recorded; the parent seam is a working choice.

| id | span | verses | WEB opening words | RP before the seam | RP after the seam | seam evidence | grade |
|---|---|---|---|---|---|---|---|
| P01 | 1:1-1:13 | 13 | The beginning of the Good News of Jesus Christ, | - | Ἀρχὴ τοῦ εὐαγγελίου Ἰησοῦ χριστοῦ, υἱοῦ | book start, no front seam. 1:1 has no finite verb (INFERRED from its slice); the RP pilcrow at 1:2 informs. The wilderness scene closes P01 at 1:13 (s04 ερημ at 1:12-13). | - |
| P02 | 1:14-1:45 | 32 | Now after John was taken into custody, Jesus came | καὶ οἱ ἄγγελοι διηκόνουν αὐτῷ. | Μετὰ δὲ τὸ παραδοθῆναι τὸν Ἰωάννην, | close 1:13: the wilderness scene ends, content only (INFERRED). onset 1:14: a time clause after the Baptist is handed over, the entry into Galilee and a proclamation summary (s03 μετα and κηρυσσ; s04 γαλιλαι at 1:14). Rival 1:15/1:16 (s04 ευαγγελ at 1:1, 1:14, 1:15). RP pilcrow at the onset verse: yes. | B; rival C |
| P03 | 2:1-3:6 | 34 | When he entered again into Capernaum after some days, | καὶ ἤρχοντο πρὸς αὐτὸν πανταχόθεν. | Καὶ εἰσῆλθεν πάλιν εἰς Καπερναοὺμ δι’ | close 1:45: a spread-and-withdrawal summary (s03 κηρυσσ, ωστε, εξελθ at 1:45). onset 2:1: into Capernaum again after days (s03 εισηλθ and παλιν at 2:1). RP pilcrow at the onset verse: none recorded (a chapter head, §4). | A |
| P04 | 3:7-3:35 | 29 | Jesus withdrew to the sea with his disciples; and | κατ’ αὐτοῦ, ὅπως αὐτὸν ἀπολέσωσιν. | Καὶ ὁ Ἰησοῦς ἀνεχώρησεν μετὰ τῶν | close 3:6: the Pharisees go out and take counsel to destroy him (s03 εξελθ; s04 συμβουλιον and απολεσ at 3:6). onset 3:7: withdrawal to the sea opening a summary (s03 ανεχωρ 3:7, πληθοσ 3:7-8, εθεραπευ and οσοι 3:10), which the silence command closes at 3:12 (SILENCE_COMMAND). RP pilcrow at the onset verse: no. | A |
| P05 | 4:1-4:34 | 34 | Again he began to teach by the seaside. A | ἀδελφή μου καὶ μήτηρ ἐστίν. | Καὶ πάλιν ἤρξατο διδάσκειν παρὰ τὴν | close 3:35: the pronouncement on brother, sister and mother ends the house scene (s03 μητηρ and αδελφ at 3:31-35). onset 4:1: SEQUENCE_PALIN with TEACHING_ONSET beside the sea (s04 θαλασσ and πλοι at 4:1). RP pilcrow at the onset verse: none recorded (a chapter head, §4). | A |
| P06 | 4:35-5:43 | 50 | On that day, when evening had come, he said | τοῖς μαθηταῖς αὐτοῦ ἐπέλυεν πάντα. | Καὶ λέγει αὐτοῖς ἐν ἐκείνῃ τῇ | close 4:33-34: the summary of parable speaking (s04 τοιαυταισ 4:33, κατ ιδιαν 4:34). onset 4:35: an evening notice (TIME_NOTICE 4:35) with the order to cross. Against: 4:35 is the same day, and 4:36 takes him in the boat as he was (s04 πλοι at 4:1 and 4:36): disclosed, and no seam moves. RP pilcrow at the onset verse: yes. | A |
| P07 | 6:1-6:30 | 30 | He went out from there. He came into his | καὶ εἶπεν δοθῆναι αὐτῇ φαγεῖν. | Καὶ ἐξῆλθεν ἐκεῖθεν, καὶ ἦλθεν εἰς | close 5:43: a silence command and the order to feed the girl (SILENCE_COMMAND 5:43). onset 6:1: departure and arrival in his home town (s03 εξηλθ and εκειθεν at 6:1). RP pilcrow at the onset verse: none recorded (a chapter head, §4). | A |
| P08 | 6:31-6:56 | 26 | He said to them, “Come away into a deserted | ὅσα ἐποίησαν καὶ ὅσα ἐδίδαξαν. | Καὶ εἶπεν αὐτοῖς, Δεῦτε ὑμεῖς αὐτοὶ | close 6:30: the apostles gather and report (s04 αποστολ, its only RP verse; s03 αποστελλ at 6:7). onset 6:31: the call to a deserted place apart (s04 ερημ and κατ ιδιαν at 6:31-32; s03 απηλθ and s04 πλοι at 6:32). Against: the RP pilcrow at 6:30; and 6:31 answers 6:30's report. RP pilcrow at the onset verse: no. | C; rival 6:29/6:30 |
| P09 | 7:1-7:23 | 23 | Then the Pharisees and some of the scribes gathered | ὅσοι ἂν ἥπτοντο αὐτοῦ ἐσῴζοντο. | Καὶ συνάγονται πρὸς αὐτὸν οἱ Φαρισαῖοι, | close 6:53-56: a healing summary at Gennesaret (s03 διαπερ 6:53, οσοι 6:56). onset 7:1: Pharisees and scribes come from Jerusalem, a new cast (s04 ιεροσολυμ 7:1). RP pilcrow at the onset verse: none recorded (a chapter head, §4). | A |
| P10 | 7:24-8:26 | 40 | From there he arose and went away into the | ἐκπορεύεται, καὶ κοινοῖ τὸν ἄνθρωπον. | Καὶ ἐκεῖθεν ἀναστὰς ἀπῆλθεν εἰς τὰ | close 7:23: the pronouncement ending the private explanation begun in the house at 7:17 (s03 εισηλθ, s04 οικ at 7:17). onset 7:24: rising from there he goes away to the region of Tyre (s03 εκειθεν, αναστα, απηλθ at 7:24). RP pilcrow at the onset verse: yes. | A |
| P11 | 8:27-9:1 | 13 | Jesus went out, with his disciples, into the villages | εἴπῃς τινὶ ἐν τῇ κώμῃ. | Καὶ ἐξῆλθεν ὁ Ἰησοῦς καὶ οἱ | close 8:26: sent home with a prohibition (SILENCE_COMMAND 8:26, an RP-only form, §3; s04 οικ 8:26). onset 8:27: out to the villages of Caesarea Philippi, on the way (s03 εξηλθ; WAY_NOTICE 8:27). Rival 8:21/8:22 (s04 συνιε 8:21; s03 ερχ and s04 τυφλ at 8:22; RP pilcrow at 8:22). RP pilcrow at the onset verse: yes. | B; rival C |
| P12 | 9:2-9:29 | 28 | After six days Jesus took with him Peter, James, | τοῦ θεοῦ ἐληλυθυῖαν ἐν δυνάμει. | Καὶ μεθ’ ἡμέρας ἓξ παραλαμβάνει ὁ | close 9:1: an amen saying (AMEN_SAYING) after a speech continuation (KAI_ELEGEN_AUTOIS 9:1) ends 8:34-38; the chapter division at 8:38/9:1 is not evidence. onset 9:2: after six days, up a high mountain apart (s03 μεθ; s04 κατ ιδιαν at 9:2). RP pilcrow at the onset verse: yes. | A |
| P13 | 9:30-9:50 | 21 | They went out from there and passed through Galilee. | μὴ ἐν προσευχῇ καὶ νηστείᾳ. | Καὶ ἐκεῖθεν ἐξελθόντες παρεπορεύοντο διὰ τῆς | close 9:28-29: the private question in the house and its answer (s03 εισελθ; s04 κατ ιδιαν and οικ at 9:28). onset 9:30: out from there through Galilee (s03 εκειθεν, εξελθ, παρεπορ; s04 γαλιλαι at 9:30), then the prediction at 9:31. RP pilcrow at the onset verse: yes. | A |
| P14 | 10:1-10:31 | 31 | He arose from there and came into the borders | ἅλας, καὶ εἰρηνεύετε ἐν ἀλλήλοις. | Κἀκεῖθεν ἀναστὰς ἔρχεται εἰς τὰ ὅρια | close 9:50: the salt sayings end the house discourse, content only (INFERRED). onset 10:1: rising from there he comes to Judea and beyond the Jordan (s03 κακειθεν, αναστα, ερχ; s04 ιουδαι at 10:1), with a teaching summary (s03 ειωθει). RP pilcrow at the onset verse: none recorded (a chapter head, §4). | B |
| P15 | 10:32-10:52 | 21 | They were on the way, going up to Jerusalem; | πρῶτοι ἔσχατοι, καὶ ἔσχατοι πρῶτοι. | Ἦσαν δὲ ἐν τῇ ὁδῷ ἀναβαίνοντες | close 10:31: the aphorism of first and last ends the reward teaching, content only (INFERRED). onset 10:32: on the way going up to Jerusalem (WAY_NOTICE 10:32; s04 ιεροσολυμ and δωδεκα at 10:32), then the prediction at 10:33-34. RP pilcrow at the onset verse: yes. | B |
| P16 | 11:1-11:26 | 26 | When they came near to Jerusalem, to Bethsphage and | τῷ Ἰησοῦ ἐν τῇ ὁδῷ. | Καὶ ὅτε ἐγγίζουσιν εἰς Ἱερουσαλήμ, εἰς | close 10:52: Bartimaeus follows on the way (WAY_NOTICE 10:52, the family's last hit; IMMEDIACY 10:52). onset 11:1: drawing near to Jerusalem (s03 εγγιζ; s04 ιερουσαλημ at 11:1). RP pilcrow at the onset verse: none recorded (a chapter head, §4). | A |
| P17 | 11:27-12:12 | 19 | They came again to Jerusalem, and as he was | οὐρανοῖς ἀφήσει τὰ παραπτώματα ὑμῶν. | Καὶ ἔρχονται πάλιν εἰς Ἱεροσόλυμα· καὶ | close 11:25-26: forgiveness sayings close the fig-tree teaching (11:26 is RP-only; 11:25 is SBLGNT's last verse here). onset 11:27: they come again to Jerusalem, in the temple, with a new cast (s03 ερχ and παλιν; s04 ιεροσολυμ at 11:27). RP pilcrow at the onset verse: yes. | A |
| P18 | 12:13-12:44 | 32 | They sent some of the Pharisees and the Herodians | εἶπεν· καὶ ἀφέντες αὐτὸν ἀπῆλθον. | Καὶ ἀποστέλλουσιν πρὸς αὐτόν τινας τῶν | close 12:12: the hearers seek to seize him, fear the crowd, leave him and go away, a departure and a plot (INFERRED; no sweep hit). onset 12:13: they send Pharisees and Herodians to him, a new cast (INFERRED). RP pilcrow at the onset verse: yes. | A |
| P19 | 13:1-13:37 | 37 | As he went out of the temple, one of | ἔβαλεν, ὅλον τὸν βίον αὐτῆς. | Καὶ ἐκπορευομένου αὐτοῦ ἐκ τοῦ ἱεροῦ, | close 12:43-44: an amen saying on the widow ends the temple scenes (AMEN_SAYING 12:43). onset 13:1: as he goes out of the temple (s03 εκπορευ 13:1). Rival 13:2/13:3 (s04 κατ ιδιαν 13:3; RP pilcrow at 13:3). RP pilcrow at the onset verse: none recorded (a chapter head, §4). | B; rival C |
| P20 | 14:1-14:25 | 25 | It was now two days before the Passover and | ὑμῖν λέγω πᾶσιν λέγω, Γρηγορεῖτε. | Ἦν δὲ τὸ Πάσχα καὶ τὰ | close 13:37: the closing imperative to all ends the discourse, content only (INFERRED). onset 14:1: the Passover and Unleavened Bread after two days, with the chief priests and scribes seeking (s04 πασχα; s03 αρχιερε at 14:1). RP pilcrow at the onset verse: none recorded (a chapter head, §4). | A |
| P21 | 14:26-14:72 | 47 | When they had sung a hymn, they went out | ἐν τῇ βασιλείᾳ τοῦ θεοῦ. | Καὶ ὑμνήσαντες ἐξῆλθον εἰς τὸ ὄρος | close 14:25: an amen saying closes the meal (AMEN_SAYING 14:25). onset 14:26: having sung, they go out to the Mount of Olives (s03 εξηλθ 14:26); RP pilcrows at 14:26 and 14:27. Rival 14:31/14:32 (s03 ερχ 14:32; RP pilcrow at 14:32), grade B. RP pilcrow at the onset verse: yes. | A; rival B |
| P22 | 15:1-15:47 | 47 | Immediately in the morning the chief priests, with the | με τρίς. Καὶ ἐπιβαλὼν ἔκλαιεν. | Καὶ εὐθέως ἐπὶ τὸ πρωῒ συμβούλιον | close 14:72: Peter remembers the word and weeps (s03 επιβαλων 14:72), closing the denial strand. onset 15:1: in the morning, the council's consultation and the handing over to Pilate (TIME_NOTICE and IMMEDIACY 15:1; s04 συμβουλιον 15:1); the immediacy adverb is not the driver (§2). RP pilcrow at the onset verse: none recorded (a chapter head, §4). | A |
| P23 | 16:1-16:8 | 8 | When the Sabbath was past, Mary Magdalene, and Mary | Μαρία Ἰωσῆ ἐθεώρουν ποῦ τίθεται. | Καὶ διαγενομένου τοῦ σαββάτου, Μαρία ἡ | close 15:47: the women see where he is laid, closing the burial that the evening notice at 15:42 opened (TIME_NOTICE 15:42). onset 16:1: when the sabbath was past, the women named again (s03 σαββατ 16:1), then the morning at 16:2. RP pilcrow at the onset verse: none recorded (a chapter head, §4). | A |
| P24 | 16:9-16:20 | 12 | Now when he had risen early on the first | οὐδενὶ οὐδὲν εἶπον, ἐφοβοῦντο γάρ. | Ἀναστὰς δὲ πρωῒ πρώτῃ σαββάτου ἐφάνη | close 16:8: the women go out, flee and say nothing to anyone, for they were afraid (s03 εξελθ 16:8). onset 16:9: risen early on the first day of the week (TIME_NOTICE 16:9; s03 αναστα), restating in other words the time given at 16:2, with Mary Magdalene re-introduced by a relative clause though named at 15:40, 15:47 and 16:1 (INFERRED). SBLGNT's double bracket opening at 16:9 is disclosure only, never a driver. RP pilcrow at the onset verse: yes. | A |

Titles (descriptive only; part of no ruling): P01 Title; the Baptist; baptism; testing; P02 Proclamation, call, a day at Capernaum, the leper; P03 The controversy cycle; P04 Withdrawal summary, the twelve, the house intercalation; P05 The parable discourse with its frame; P06 The crossing, the storm, Gerasa, Jairus and the woman; P07 Nazareth, the sending of the twelve, the Baptist's death, the return; P08 A deserted place, the five thousand, the sea walk, Gennesaret; P09 The tradition of the elders; P10 Tyre, the Decapolis, the four thousand, the sign, the leaven, Bethsaida; P11 Caesarea Philippi: the confession, the first prediction, the cost of following; P12 The transfiguration, Elijah, the boy; P13 Through Galilee: the second prediction and the teaching in the house; P14 Judea: divorce, the children, the rich man, the reward; P15 Going up: the third prediction, the request, Bartimaeus; P16 The approach and entry; the fig tree and the temple; P17 In the temple: the authority question and the tenants; P18 In the temple: tribute, resurrection, the first commandment, David's son, the scribes, the widow; P19 The discourse on the Mount of Olives; P20 The plot, the anointing, the betrayal, the Passover meal; P21 The Mount of Olives, Gethsemane, the arrest, the hearing and Peter; P22 Pilate, the mocking, the crucifixion, the death, the burial; P23 The empty tomb; P24 The longer ending: appearances, the commission, the ascension.

## §6 unit_type vocabulary and granularity

unit_type values. The labels describe form; none takes a position on a passage's textual status or reception.
- title: 1:1 only, if rowed alone.
- citation_frame: a scripture quotation with the narrative it introduces, as at 1:2-3.
- narrative_scene: an episode that no narrower type fits.
- miracle_healing, miracle_exorcism, miracle_nature.
- call_or_commissioning.
- controversy_dialogue.
- parable_with_frame: a parable with its narrator setting or private explanation.
- discourse_section.
- teaching_dialogue: private instruction after a public scene.
- summary_statement.
- passion_prediction_with_sequel.
- intercalation_half: an outer half. The inner story takes its content type and names its frame.
- passion_scene.
- empty_tomb_narrative.
- appearance_narrative: an appearance scene, as several 16:9-20 rows may be; a row there takes the type its own content fits (call_or_commissioning at a commission, for example), and every 16:9-20 row carries the bracket disclosure.

Granularity (INFERRED):
- A row is the smallest unit with a text-signalled onset and, on its far side, a closing or a change of place, time or cast.
- Target size: 3 to 9 WEB verses.
- A one-verse row is allowed only for 1:1 (title), for a bridge verse whose two faces both carry signals (the 6:30 candidate), and for a mid-verse-pilcrow verse where the writer shows it necessary (3:19, 6:6).
- A row longer than 9 verses names why no internal seam is supported on the text's signals. Long candidates: 5:1-20, 6:14-29, 13:5-23, 14:12-25, 15:1-15 and 15:21-41.

Over-split risk: Mark's parataxis.
- 388 of the 678 RP verses open with και (MEASURED: build.py). A verse-initial και is no onset signal.
- The IMMEDIACY class stands in 25 RP verses (EXTRACTED). If each opened a row, the book would split into fragments of single actions. The device-onset rule (§2) prevents that: the row onset is the place, time or cast signal, never the adverb.

Row confidence and seam grades (method record §13, question 12; INFERRED working rule, for Fable):
- A row's confidence is no higher than the lower grade of its two seams: A permits high, B permits at most medium, and C permits at most medium_low.
- A row whose decisive argument rests on RP-only wording (a difference verse, or one of the five verses) drops one further step, unless the same argument holds on the SBLGNT words.
- Rows report the count of confidences this rule moved, so the rule can be weighed at the close.

## §7 Expected low-confidence regions

Every prepared scrutiny target is a FLAGGED REGION: it gets final-checker attention, and the no-sampling-shortcut arm applies to it on this STANDARD track (EXTRACTED: the readiness record's flagged_regions_rule). Each target is copied by script, verbatim.

**FLAGGED REGION:** 1:1-15 prologue (1:1, 1:2 variants; extent 1:13 or 1:15)
- Parents P01 1:1-1:13 and P02 from 1:14. The seam 1:13/1:14 is B; the rival 1:15/1:16 is C; both sit in W1.
- 1:1: the υἱ- θεοῦ words are RP-only (§3, disclosed). That 1:1 has no finite verb is INFERRED from its slice (no morphology layer is staged). Whether 1:1 stands as a one-verse title row or heads one row with 1:2-3 is for the writers to weigh; the RP pilcrow at 1:2 informs (single witness).
- 1:2-3: the citation formula (CITATION 1:2) opens a composite quotation that ends with 1:3, ποιεῖτε τὰς τρίβους αὐτοῦ. The next verse opens Ἐγένετο Ἰωάννης βαπτίζων ἐν, with a new subject (INFERRED). No row boundary may fall at 1:2/1:3. The 1:2 difference is disclosed in the row.
- The final checker reads both 1:1 and 1:2 disclosures, the citation's extent, and the 1:13/1:14 seam argued from both faces with its rival named.
- Expected: medium_low for whichever rows hold 1:1 and 1:14-15.

**FLAGGED REGION:** 2:1-3:6 controversy cycle
- One parent, P03; both its seams (1:45/2:1 and 3:6/3:7) are A.
- The five controversies are row candidates on place and cast changes: 2:1-12 (entry into Capernaum, s03 at 2:1); 2:13-17 (out again beside the sea, s03 and s04 at 2:13; καὶ ἐγένετο at 2:15, SEQUENCE_EGENETO); 2:18-22 (a change of cast, INFERRED: no sweep hit at 2:18); 2:23-28 (καὶ ἐγένετο at 2:23); 3:1-6 (into the synagogue again, s03 at 3:1).
- 2:13 is a summary followed by a call, and its side is argued under §2's rule. καὶ ἔλεγεν αὐτοῖς at 2:27 continues a speech and opens no row by itself.
- 2:26 is a reception item (§4), reported neutrally, and it moves no seam.
- The final checker reads every row seam in 2:1-3:6 from both faces, and the 3:6 plot as P03's close.

**FLAGGED REGION:** 3:20-35; 5:21-43; 6:7-30; 11:12-25; 14:1-11; 14:53-72 intercalations
Measured recurrences between the halves (s03, probe3.py intercal):
- 3:20-35. οι παρ αυτου at 3:21, and μητηρ and αδελφ- within 3:31-35; inside, γραμματ- and βεελζεβουλ at 3:22. The onset is mid-verse in 3:19 (RP pilcrow, §4). That 3:21's party is 3:31's family is INFERRED.
- 5:21-43. αρχισυναγωγ- at 5:22, 5:35, 5:36 and 5:38; θυγατ- at 5:23, 5:34 and 5:35; δωδεκα at 5:25 and 5:42. γυνη stands inside, at 5:25 and 5:33.
- 6:7-30. αποστελλ- at 6:7 and αποστολ- at 6:30, its only RP verse (s04). Inside: ιωανν- within 6:14-25 and ηρωδ- within 6:14-22.
- 11:12-25. συκ- at 11:13, 11:20 and 11:21; inside, ιερ- at 11:15 and 11:16.
- 14:1-11. αρχιερε- at 14:1 and 14:10; inside, μυρ- within 14:3-8 and βηθαν- at 14:3.
- 14:53-72. πετρ- at 14:54, 14:66, 14:67, 14:70 and 14:72; αυλη and θερμαιν- at 14:54 with 14:66-67. Inside: συνεδρ- and μαρτυρ- within 14:55-63.
- Each intercalation lies inside one parent (P04, P06, P07, P16, P20, P21), so no pairing crosses a parent seam.

Rowing rule (rule 3; INFERRED, for Fable). A row is one contiguous span, so the outer story's two halves cannot share a row without the inner story.
- A writer rows an intercalation as at least three rows: outer half A, the inner story, outer half B. A half may hold more than one row where its own signals warrant.
- Each half row discloses the pairing: its partner's span and at least one measured recurrence binding the two. The inner story's row names the frame it sits in.
- Mis-paired halves are caught by §10 C6. The two halves must be rows of one parent, separated exactly by the inner rows, and they must share a recurrence present in both.
- The one-row alternative (the whole sandwich as one row) is recorded as a rival. It is refused where the halves carry their own onset signals, which they do in all six (INFERRED).
- The final checker reads every pairing disclosure against the recurrences above.
- Expected: medium_low for the 3:19-21 half and for the 6:14-16 bridge.

**FLAGGED REGION:** 4:1-34 (4:10-12; 4:21-25; 4:33-34)
- P05 is the discourse with its frame.
- Signals: a teaching onset at 4:1-2 (TEACHING_ONSET); the hearing refrain at 4:9 and 4:23 (HEARING_REFRAIN, closing); καὶ ἔλεγεν αὐτοῖς at 4:11, 4:21 and 4:24; the twelve at 4:10 (δωδεκα, s04); the closing summary at 4:33-34 (τοιαυταισ at 4:33; κατ ιδιαν at 4:34; s04).
- 4:10-12: a private setting inside the discourse. The Isaiah wording at 4:12 has no citation formula: CITATION_PAIRS lists no 4:12 (EXTRACTED), and the hardness file's Isaiah identification is REPORTED. Its extent is a row question.
- 4:21-25: sayings opened by καὶ ἔλεγεν αὐτοῖς at 4:21 and 4:24, with the refrain at 4:23. One row or two is for the writers to weigh, with the rival recorded.
- 4:33-34 closes P05: as a frame row of its own, or as the close of the last parable row.
- The boat links 4:1 to 4:36 (s04): disclosed at P06's front seam (§5), and moving no seam.
- The final checker reads every frame verse's assignment, and checks that no row's end is argued from a WEB quotation mark (C3).
- Expected: medium_low for the 4:10-12, 4:21-25 and 4:33-34 rows.

**FLAGGED REGION:** 6:30-8:26 (two feedings; 7:16 verse; 7:19 participle; 8:22-26 hinge)
- Parents P07 (to 6:30), P08 6:31-6:56, P09 7:1-7:23 and P10 7:24-8:26. Seams: 6:30/6:31 C (rival 6:29/6:30); 6:56/7:1 A; 7:23/7:24 A; 8:26/8:27 B (rival 8:21/8:22, C).
- The two feedings are rowed inside their parents. Their doublet relation is a cross-reference and never a seam reason.
- 7:16 is RP-only (§3) and is the refrain closing the public saying of 7:14-16. A close argued from it rests on RP-only text and says so; the onset face is the move into the house at 7:17 (s03 and s04).
- 7:19: the participle differs between the witnesses (§3). How it is construed is a reception item: the writer reports both witnesses' forms and the construals neutrally, attributed to their traditions, adopts none, and lets none move a seam; the participle also bears on where the speech ends inside 7:19, which is disclosed, not settled.
- 7:3-4, the narrator's parenthesis on washing customs, stays in the row that holds 7:2 and 7:5, between which it stands (INFERRED: a parenthesis is not a unit); where that row ends (7:5, 7:8 or 7:13) is for the writers to weigh, with the rival recorded.
- The final checker reads both feedings' row seams, the 7:16 and 7:19 disclosures, and the hinge seams from both faces.
- Expected: low or medium_low at 6:30; medium_low at 8:22-26.

**FLAGGED REGION:** 13:1-37 (13:14; 13:30-32)
- P19 13:1-13:37; front seam 12:44/13:1 B, with the rival 13:2/13:3 recorded. The setting runs 13:1-4: the exit at 13:1 (s03), and the seat on the Mount of Olives at 13:3 (κατ ιδιαν, s04; RP pilcrow).
- Rows inside the discourse: the hardness file's breaks 13:5-23 / 13:24-27 / 13:28-37 are REPORTED. They rest on time notices inside speech (13:17 and 13:24, TIME_NOTICE) and on RP pilcrows at 13:9, 13:14, 13:24 and 13:28, which inform. A speech-internal notice may open a row, never a parent.
- 13:14: ἀναγινώσκων νοείτω- is an aside whose voice can be read two ways, which the row discloses without choosing; it opens no row by itself.
- 13:30-32: the amen saying at 13:30 and περι δε at 13:32 (EXTRACTED: the inventory's rom_peri_de control hit) are row-onset candidates. 13:32 is a reception item.
- The final checker reads the setting rows, each speech-internal row onset, and the 13:14 disclosure.
- Expected: medium_low for 13:1-4 and the 13:24-27 seams.

**FLAGGED REGION:** 14-15 passion (14:51-52; 15:25; 15:28 verse)
- Parents P20 14:1-14:25, P21 14:26-14:72 and P22 15:1-15:47. Seams: 14:25/14:26 A (rival 14:31/14:32, B); 14:72/15:1 A.
- 14:26-31 (Peter's denial foretold) sits in P21 with its fulfilment at 14:66-72.
- 14:51-52 (RP pilcrow at 14:51): a row of its own, or the close of the arrest row, is for the writers to weigh.
- 15:25: a time notice inside the crucifixion. Its relation to other gospels' hours is reception metadata.
- 15:28 is RP-only (§3): quote RP and disclose. 14:22-24 is a reception item.
- The final checker reads the 14:26-31 assignment, the 14:51-52 row, the 15:28 disclosure, and the 14:53-72 pairing.
- Expected: medium_low for 14:51-52 and for the row holding 14:26.

**FLAGGED REGION:** 16:1-8 / 16:9-20 / Shorter Ending / Freer Logion
- P23 16:1-16:8 and P24 16:9-16:20, with the seam 16:8/16:9 (A on the text's own signals, §5). No row joins 16:8 and 16:9.
- The row holding 16:8 discloses the SBLGNT bracketed shorter ending (§3). Every row holding any of 16:9-20 discloses the brackets.
- Row onsets inside P24 on the text's signals: 16:12 (Μετὰ δὲ ταῦτα s03), and the appearances at 16:14 and 16:19 (INFERRED). RP pilcrows at 16:12, 16:14 and 16:19 inform.
- The Freer Logion is in no staged witness (UNAVAILABLE): metadata only.
- Open owner questions, Lowell's to decide (report.json owner_questions). Q1, how rows holding 16:9-20 are graded: working answer, on boundary evidence like any row, with the bracket disclosure. Q2, whether 16:9-20 is one parent: working answer, one parent (P24) with internal row onsets at 16:12, 16:14 and 16:19.
- The final checker reads both disclosures, the 16:8/16:9 seam on both faces, and checks that no textual-status claim serves as a seam reason.

Hardness boundary risks (EXTRACTED from the hardness entry's boundary_risk), and how each is handled:
- The 16:8/16:9 seam is drawn as a parent seam on the text's signals (§5). That is stronger than the scorer's "own disclosed row" (REPORTED), and it is never fused with 16:1-8.
- Intercalations: the rowing rule above and §10 C6.
- The five verses: §3 rules (a) and §10 C8.
- Seams inherited by Matthew and Luke: the synoptic list below.

Found by this lane (INFERRED):
- 6:30 is Janus. It closes the sending, but the reply at 6:31 answers its report.
- 9:1 belongs with 8:34-38 against the chapter division.
- 13:1-2 is the discourse's setting, with the rival that it closes the temple scenes.
- 11:11 (RP pilcrow) closes the entry or stands as a bridge row.
- 6:14-16 is a bridge into the inner story of 6:17-29.
- 12:35-37 and 12:38-40 may each be short rows.
- 15:42-47 (TIME_NOTICE at 15:42) closes P22 and prepares 16:1 (15:47 with 16:1).

Where a synoptic parallel makes a seam consequential (metadata only; never a seam reason). The parallels are ASSUMED from the conventional synopsis order: Matthew and Luke are not staged for this lane, and the orchestrator coordinates with their sessions.
- 1:13/1:14: Matt 4:12 and Luke 4:14 also mark the Galilean start.
- 3:6/3:7: Matt 12:14-15 and Luke 6:11-12.
- 6:30/6:31: Luke 9:10 joins the apostles' return to the feeding; Matthew has no return (Matt 14:12-13).
- 8:21/8:22 and 8:26/8:27: 8:22-26 has no parallel in either (ASSUMED), so on the Markan-priority view the hardness file REPORTS, the Markan seam would bear on where Matt 16:13 and Luke 9:18 are aligned; that view is disclosed, not adopted, and gives no Mark seam a reason.
- 9:1/9:2: Matt 16:28-17:1 and Luke 9:27-28.
- 11:12-25: Matt 21:12-22 tells the fig tree as one block after the temple act.
- 14:25/14:26: Matt 26:29-30.
- 16:8/16:9: Matt 28:8 and Luke 24:9 continue past the women's departure.

## §8 Register and hygiene

Copy verbatim into every writer brief:

1. Rows never straddle a parent seam; a parent seam is a hard row boundary. Rows are whole verses on the WEB face.
2. Spans are C:V-C:V on the WEB face, with an ASCII hyphen. Write no dual and no MT-face token; Mark has no WEB empty marker. A web: or rp: token may name any WEB verse. An sbl: token never names 7:16, 9:44, 9:46, 11:26 or 15:28.
3. The text's own signals drive a boundary: a change of place, time or cast; a call or commissioning; a discourse's onset and close; a controversy's frame; a passion prediction with its sequel; a citation's extent; the halves of an intercalation; inclusio. An RP pilcrow informs and never decides. WEB paragraphing, chapter and verse divisions, line breaks, footnote sites, capitalisation and punctuation (quotation marks included) never drive or corroborate. An SBLGNT sign, the double brackets included, marks a variant site only. Never conflate the three mark types. In both start layers a mark at verse N divides N-1 from N.
4. Device onsets: an immediacy marker (καὶ εὐθύς / καὶ εὐθέως), καὶ πάλιν, a summary statement, a passion prediction or an intercalation's opening opens a row only where the row names an independent signal in the same verse (a change of place, time or cast, a call or commissioning, a discourse onset or a citation's start), and never opens a parent alone. A summary statement has no default side: assign it to the side its own grammar binds and record the rival.
5. Speech and quotation extent are decided without WEB quotation marks: by speaker, addressee, person, narrator clauses and a citation's own words. An Aramaic word is quoted with its Greek gloss.
6. Intercalations: each half row names its partner's span and a measured recurrence that binds them, and the inner row names its frame.
7. Quote Greek from RP, sliced by script. Disclose SBLGNT: (a) list every SBLGNT sign verse inside the row's span as a bare location; (b) where a quotation of RP at a difference verse has words that fall on or across a sign, or are not contiguous in SBLGNT, give the SBLGNT reading beside it. These duties read every prose field of the row. For the five verses, quote RP and disclose SBLGNT's absence. The 16:8 row discloses the bracketed shorter ending, and every row in 16:9-20 discloses the brackets. Give the attribution lines.
8. Textual status is never by itself a reason for a seam or against one. Unstaged witnesses, the SBLGNT apparatus, the versions, synoptic and source theories, and reception are metadata in prose only. A synoptic parallel is never a seam reason.
9. Reception neutrality: report the contested readings (16:9-20 with 16:16 and 16:18; 10:2-12; 7:19; 13:32; 6:3; 3:28-30; 10:45; 14:22-24; 2:26) neutrally, attributed to their traditions. Adjudicate none, and let none move a seam.
10. Tag every claim with its tier (OW-18) in one form: the tier word in capitals in parentheses right after the claim, optionally followed by its source after a colon, for example (EXTRACTED: pmarks_Mark.json). A file name may stand only inside that annotation. A tier word is required in every sentence of a warrant, rival or uncertainty field that states a count, a presence or absence, a mark, a device hit, a witness reading or a seam reason.
    - A negative claim is MEASURED only when a named sweep over pinned bytes produced the zero; otherwise it is INFERRED.
    - A mark's presence or absence is EXTRACTED; what the mark supports is INFERRED.
    - A grammatical label is INFERRED, since no morphology layer is staged.
    - A missing tier word in a required sentence is a defect, not a note. A form check proves that the word stands there, not that it is true.
11. Write no placeholder strings: "TBD", "TODO", "XXX", "???" or "[fn]".
12. No run of 4 or more consecutive Greek words (compared on the mark_lib skeleton) or 5 or more consecutive English words, from the row's span or from any verse a field cites, stands unquoted in any field, tags and glosses included.
13. A figure measured on another book is never presented as Mark's, and no Matthew or Luke ruling is Mark's.
14. Report defects upward; never patch around a pinned input.

## §9 Writer part plan

| id | span | verses | parents | internal parent seams |
|---|---|---|---|---|
| W1 | 1:1-1:45 | 45 | P01, P02 | 1:13/1:14 |
| W2 | 2:1-3:35 | 63 | P03, P04 | 3:6/3:7 |
| W3 | 4:1-5:43 | 84 | P05, P06 | 4:34/4:35 |
| W4 | 6:1-7:23 | 79 | P07, P08, P09 | 6:30/6:31, 6:56/7:1 |
| W5 | 7:24-9:1 | 53 | P10, P11 | 8:26/8:27 |
| W6 | 9:2-9:50 | 49 | P12, P13 | 9:29/9:30 |
| W7 | 10:1-10:52 | 52 | P14, P15 | 10:31/10:32 |
| W8 | 11:1-12:12 | 45 | P16, P17 | 11:26/11:27 |
| W9 | 12:13-13:37 | 69 | P18, P19 | 12:44/13:1 |
| W10 | 14:1-14:72 | 72 | P20, P21 | 14:25/14:26 |
| W11 | 15:1-16:20 | 67 | P22, P23, P24 | 15:47/16:1, 16:8/16:9 |

Disclosures (each part contains the parent seams below; rows never straddle them):

- W1: internal parent seam 1:13/1:14
- W2: internal parent seam 3:6/3:7
- W3: internal parent seam 4:34/4:35
- W4: internal parent seam 6:30/6:31; internal parent seam 6:56/7:1
- W5: internal parent seam 8:26/8:27
- W6: internal parent seam 9:29/9:30
- W7: internal parent seam 10:31/10:32
- W8: internal parent seam 11:26/11:27
- W9: internal parent seam 12:44/13:1
- W10: internal parent seam 14:25/14:26
- W11: internal parent seam 15:47/16:1; internal parent seam 16:8/16:9

Part count (11; INFERRED):
- Parts follow the movements of §1. No part crosses 10:52/11:1 or 13:37/14:1.
- Every contested parent seam is internal to one part, so that one reviewer holds both sides: 1:13/1:14 in W1; 3:6/3:7 in W2; 4:34/4:35 in W3; 6:30/6:31 in W4; 8:26/8:27 in W5, which holds 7:24-9:1 so that the rival 8:21/8:22 lies inside it too; 14:25/14:26 in W10; 16:8/16:9 in W11.
- Review depth was balanced by FLAGGED REGION load, not by verse count. W3 and W4 are the largest parts in verses; W3 holds two flagged regions (the parable discourse and one intercalation) and W4 three (an intercalation, the 6:30 seam, and the start of 6:30-8:26 with 7:16 and 7:19). Splitting either would put a part seam on 4:34/4:35 (the boat links 4:1 and 4:36) or on 6:30/6:31 (grade C).
- Rival plans recorded, not adopted: twelve parts with W3 split at 4:34/4:35; ten parts with W6 and W7 merged.

## §10 Self-checks and conventions

Self-checks run before return:
- the validator: face, offset zero, tiling, re-summing, straddle declaration and disclosure, span presence, token reality, sections, lens, and exact-once coverage;
- every quotation and seam cell regenerated by build.py from the pinned witnesses, and collated before writing (116 checked; REPORTED, the authoring lane's self-count. a2, C1-D17);
- every number in double figures classed in report.json numbers_audit, by script.

A reviewer tests this record against the bytes:
- re-run probe3.py and probe4.py for every sweep list;
- read the *_PAIRS lists from the device inventory;
- re-slice each table cell from the witness files;
- check each seam's two faces against the verses themselves.

Conventions as testable patterns (rule 12; method record §5). Each needs a check that fails on a breach, shown to fail before the writers run. Whether the checks exist is not this lane's to settle; each line says what the check must test.
- C1 device onset. A row whose first verse is in cal_no_onset.verses_web names, in its warrant, an independent signal in that verse (place, time, cast, call, discourse onset, citation start). Must fail: a row opening at 5:29 whose warrant names only the immediacy adverb.
- C2 summary binding. A row holding a §2 summary statement records which side the summary binds and the rival side. Must fail: a row holding 3:7-12 with no binding statement.
- C3 speech and frame. No warrant cites a WEB quotation mark, and a frame verse (4:1-2, 4:10, 4:33-34, 13:1-4) is assigned with a stated reason. Must fail: a warrant citing the WEB's closing quotation mark at 4:9.
- C4 quotation extent. No row boundary falls inside a quotation's extent: 1:2/1:3, 7:6/7:7, 12:10/12:11 and the composite at 12:29-31 (extents INFERRED from CITATION_PAIRS and the hardness list). Must fail: a row ending at 1:2.
- C5 Aramaic with gloss. A quotation of a measured Aramaic word, at a verse with a gloss, includes the gloss. Must fail: the 7:34 word quoted without its gloss.
- C6 intercalation pairing. Every half row names a partner span in the same parent, separated from it exactly by the inner rows, and a recurrence present in both. Must fail: the outer half 5:21-24 naming 5:25-34 as its partner.
- C7 witness-pair duties (a) and (b) of §3. Must fail: a row quoting RP 1:2 with no SBLGNT disclosure.
- C8 the five verses. A row holding one discloses SBLGNT's absence, and no sbl: token names one. Must fail: an sbl: token naming 9:44 (the validator already refuses it in the strategy).
- C9 the ending. The 16:8 row carries the shorter-ending disclosure, every 16:9-20 row carries the bracket disclosure, and no row spans 16:8/16:9. Must fail: a 16:8 row without the disclosure.
- C10 mid-verse pilcrows. The row holding 3:19 or 6:6 discloses the pilcrow and names the clause on the far side. Must fail: a row starting at 3:20 that does not mention 3:19b.
- C11 mark disclosure set and direction. Each row states the mark on its first verse, every interior mark, and the mark on the verse after its last, for both start layers, and never claims a mark on its own first verse as interior. Must fail: a row 6:30-6:44 calling the 6:30 pilcrow interior.
- C12 tier words, per §8 item 10. Must fail: a warrant sentence naming an RP pilcrow with no tier word.
- C13 placeholder strings, per §8 item 11. Must fail: a row containing "TBD".
- C14 unquoted runs (method record §7). The predicate, ASSUMED until the tool's constants replace it:
    - Greek: a run of 4 or more consecutive words, compared on mark_lib.skeleton;
    - English: 5 or more words, lower-cased, with punctuation other than apostrophes and inner hyphens stripped;
    - every prose field of a row is scanned, tags and glosses included, against the row's own span plus every verse the field cites;
    - the run of 5 is lineage from the method record's §7 (a peer reader's find in another book), not a Mark measurement.
  Must fail: a warrant carrying 5 unquoted consecutive RP words of its span.
- C15 confidence and seam grades. A row's confidence is at most the §6 ceiling for its lower seam grade. Must fail: a row with a C seam at high confidence.
- C16 synoptic and textual-status reasons. No warrant gives a Matthew or Luke parallel, a synoptic theory or a passage's textual status as a seam reason. Must fail: a warrant at 16:8 citing the codices that end there.

Cross-check of the conventions against each other (method record §5, item 4):
- C12's annotation form allows a file name inside the parentheses, so it does not collide with a ban on file names in prose.
- C5 lengthens a quotation and C14 counts unquoted words only, so they do not collide.
- C1 and C2 both read the §2 lists, which are one list in the plan (cal_no_onset).
- No other pair was found to collide (INFERRED).

A convention changed by ruling after the writers have run is applied to every row in one sweep, or the close record lists by row id every row left in the earlier form (method record §5, item 5).

Pre-writer obligations of the method record (read only in this lane's permitted ranges; each slot names where this strategy meets it). The sentences carrying the [pre-writer] marker are listed by build.py:

| method record section | obligation (opening words, sliced) | where this strategy meets it |
|---|---|---|
| §5 | Before the writer brief is built, the strategy gives the ... | §10 C1 to C16 state each convention as a pattern with a must-fail case. Installing each member and showing it fail belongs to the tool lane; no such tool is pinned here, so this slot stays OPEN until the members are installed. |
| §5 | For the tier layer (section 18) the strategy fixes, before ... | §8 item 10 fixes the fields, the one annotation form, the tier of a negative claim and of a mark-layer claim, and that a missing tier word is a defect. Mark has no language zone, so no language-zone tier applies. Check C12. |
| §5 | The same holds for placeholder strings, and for reference notation ... | §8 items 2 and 11, with checks C8 and C13. Mark's only zone kind is absent_in_sbl (§3). |
| §5 | Check the conventions against each other before the writers run. ... | §10, the cross-check paragraph. |
| §5 | A convention introduced or changed by ruling after the writers ... | §10, the paragraph after the cross-check. |
| §7 | There are two duties and two checks. (a) Every sign ... | §3, witness-pair duties (a) and (b) and the fields they read; check C7. |

## §11 Lens record

Lens count: 3 (OW-19). The floor is two blind lanes for the spine and the rows: a literary-form lane and an original-language lane, which differ in lens and reading order (rung 1 of the method record's §19). The third is a CROSS_BOOK lane, one of the readiness record's decorrelating kinds, mapped to the severe connections axis (that mapping is INFERRED in the readiness record).

Reason: the hardness file reports that a wrong Markan seam is inherited by Matthew and Luke. §7 names the seams where a synoptic parallel makes the choice consequential, and only a lane reading the parallels as metadata can test whether a Mark row has quietly matched another gospel.

Conditions:
- The CROSS_BOOK lane reaches rung 2 (a different evidence base) only if its brief pins the Matthew and Luke witness texts. If they are not pinned, it is rung 1 and must be recorded as rung 1.
- If the orchestrator cannot staff it decorrelated, the count falls to the floor of two, and that is recorded with its reason.
- Every lane runs on claude-opus-5-5 (OW-25), so model-family decorrelation (rung 3) is unavailable. A 2-1 split among these lanes is not a majority verdict.
- A retrofit that reads shipped rows is an audit, not a lane.

## Provenance and limits

Inputs: all 18 pinned files were verified by sha256 before any read (REPORTED: report.json inputs_verified, 18 entries besides the brief, each matches_pinned true; the verifying script is not named. a2, C1-D15; orchestrator working answer, claude-opus-5-5, grader_fallback (OW-25); no Fable call).

Measurements: probe1.py (structure and counts), probe2.py (device families, pairs, overlay, rules, gaps), probe3.py (s03: summary, place and time sweeps, intercalation recurrences, lexical items, witness sites), probe4.py (s04: shape sweeps, mark notes, numbering check) and build.py (tables, lists, the device-onset list, the independence check and the quotation collation). All are in OUT and re-runnable; their outputs are not pinned, so a later lane holds them as REPORTED until it re-runs them.

Not staged, so not used: the SBLGNT apparatus (OW-35); every codex, version and patristic source; the Matthew and Luke files; the WEB footnote text.

INFERRED: the shape verdicts, the grades, the device-onset rule, the summary classification, the intercalation rowing rule and the confidence rule. ASSUMED: the synoptic references in §7, and the C14 thresholds.

This lane did not read the method record outside its permitted ranges, so the obligation table may be incomplete.

Report sources: tested_shapes, phase0_defects, owner_questions, for_fable_end_review and the numbers audit are in report.json.
