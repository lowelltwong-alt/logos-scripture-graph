# Luke book strategy (Phase 0, lane S, attempt luke_strategy_a1, execution luke_strategy_a1#e1)

Face: WEB. Witnesses: RP (Robinson-Pierpont, Byzantine) primary, SBLGNT secondary, WEB the English face (OW-31). Model `claude-opus-5-5`; grader_role: architect, grader_fallback (OW-25). Under OW-13 this record is Fable's work; it runs here on the recorded fallback, which is a downgrade and not an equivalence. Authority: OW-48 (the owner's grant for Acts, Mark and Luke).

Tiers (OW-18): MEASURED = computed by a named script of this lane (`s02_facts.py`, `s04_seams.py`, `s05_detail.py`, `s06_more.py`, `s07_check.py`, `gen_strategy.py`) from the pinned bytes; EXTRACTED = read from a pinned Phase 0 record; REPORTED = stated by the hardness scorer or another lane and not re-measured here; INFERRED = this lane's reasoning on those; ASSUMED = a working assumption. Every Greek and English quotation below is sliced from the pinned witness files by `gen_strategy.py`, which refuses to write if a slice fails to collate; 135 slices were collated at build (MEASURED). John's strategy was read as a model of FORM only (E-65); no John count, span, device or ruling is used as a Luke fact. Matthew, Mark and Acts are not staged here; every synoptic or Luke-Acts statement below is metadata.

## §1 Objective and shape

Objective: a parent spine for Luke that writers can row without straddling a parent seam. Every parent seam is argued from both faces, on the text's own signals. Every witness difference is disclosed, and none is decided by this strategy.

**Adopted macro frame (INFERRED from the measured seams in §5): the preface-and-narrative shape, in eight sections, with two changes from the shape as recalled.** Each section is a union of whole parents.

| section | span | parents | what opens it (evidence, tier) |
|---|---|---|---|
| I Preface | 1:1-1:4 | P01 | the book's first verse; a first-person periodic preface addressed to Theophilus (genre change at 1:5; INFERRED) |
| II Infancy | 1:5-2:52 | P02-P07 | Ἐγένετο ἐν ταῖς ἡμέραις Ἡρῴδου (RP): a time setting and new cast after the preface (INFERRED) |
| III Preparation | 3:1-4:13 | P08-P10 | a synchronism (Ἐν ἔτει δὲ πεντεκαιδεκάτῳ, RP) after the third GROWTH_NOTICE at 2:52 (EXTRACTED family) |
| IV Galilee | 4:14-9:50 | P11-P30 | the return to Galilee (Καὶ ὑπέστρεψεν ὁ Ἰησοῦς, RP) after the departure of the devil at 4:13 (INFERRED) |
| V The way | 9:51-19:27 | P31-P51 | NARRATIVE_TRANSITION and JOURNEY at 9:51 (τὸ πρόσωπον αὐτοῦ ἐστήριξεν, RP; EXTRACTED families) |
| VI Jerusalem | 19:28-21:38 | P52-P57 | the last narrated JOURNEY notice, 19:28 (Καὶ εἰπὼν ταῦτα, ἐπορεύετο ἔμπροσθεν,, RP) |
| VII Passion | 22:1-23:49 | P58-P63 | a time setting (Ἤγγιζεν δὲ ἡ ἑορτὴ τῶν ἀζύμων,, RP) after the temple summary 21:37-38 |
| VIII Burial, tomb, appearances, departure | 23:50-24:53 | P64-P67 | a new party (Καὶ ἰδού, ἀνὴρ ὀνόματι Ἰωσήφ,, RP) after the narrated close at 23:49 |

The two changes, both argued in §5 and §7, and both listed for Fable:
- **The passion-resurrection seam is not 23:56/24:1.** A construction spans it. 23:56 ends Καὶ τὸ μὲν σάββατον ἡσύχασαν κατὰ τὴν ἐντολήν. and 24:1 opens Τῇ δὲ μιᾷ τῶν σαββάτων, (RP). The μέν clause is answered by the δέ clause, and 24:1 has no expressed subject: its subject is the women of 23:55-56 (MEASURED words; INFERRED syntax). Method record section 4, item 5, counts a construction spanning a seam as evidence against it, so 23:50-24:12 is one parent (P64), and the macro seam falls at 23:49/23:50.
- **The journey's end is labelled 19:27; the label moves no parent seam unless 19:44 is chosen.** The candidate ends 18:14, 19:27 and 19:48 are all parent seams in §5. The candidate 19:44 is a row seam inside P52 (rule b, §5); choosing it would promote 19:44/19:45 to a parent seam and split P52 (INFERRED). For 19:27: 19:28 is the last narrated journey notice and opens with a backward closure; against: 19:28-44 is narrated as approach, and the goal is reached only at 19:45 (INFERRED). For 19:44: he enters the temple at 19:45, and the teaching summaries 19:47-48 and 21:37-38 frame 19:45-21:38; against: the approach frame 19:29-45 (tie b) (INFERRED). For 19:48: 19:47-48 is a summary and 20:1 opens with a time notice; against: 19:47-48 opens the frame that 21:37-38 closes (INFERRED). For 18:14: no Luke-internal signal marks a section end there, and the journey continues at 18:35, 19:1, 19:11 and 19:28 (INFERRED); the synoptic parallel of the episode that opens at 18:15 (Mark 10:13) is metadata only, ASSUMED, with no source theory stated, and never a reason.

Shapes tested (recorded in `report.json` `tested_shapes`; place-stem counts MEASURED by `s06_more.py` on the RP skeleton):
- *Preface-and-narrative* (preface; infancy from 1:5; preparation from 3:1; Galilee from 4:14; journey from 9:51; Jerusalem; passion; resurrection). ADOPTED with the two changes above. For: each recalled seam except 23:56/24:1 is a parent seam with closure on the near side and an onset on the far side (§5). Against: the 23:56/24:1 construction; the journey's end is not marked by any one device.
- *Infancy diptych* (1:5-2:52). ADOPTED as a description of P02-P06, never as a seam source. For: the paired announcements (P02, P03), the meeting (P04) and the paired births (P05, P06). The GROWTH_NOTICE family closes P05, P06 and P07 at 1:80, 2:40, 2:52 (EXTRACTED). Against: P07 (2:41-52) has no counterpart for John. The canticles fall unevenly: two in the John panel (1:46-55 is Mary's, spoken in it), and two in the Jesus panel (2:14, 2:29-32).
- *Geographic three-part* (Galilee, the way, Jerusalem). Kept as corroboration, never as a seam source. RP verses with a Galilee stem by section (I-VIII): I 0; II 3; III 1; IV 5; V 3; VI 0; VII 4; VIII 2; with a Jerusalem stem: I 0; II 7; III 1; IV 3; V 10; VI 3; VII 2; VIII 6 (MEASURED). Galilee stems mark only 5 of the 275 verses of section IV. Jerusalem stems in section V are mostly the narrator's journey notices (9:51, 9:53, 13:22, 17:11) and 19:11, plus speech (13:33, 13:34, 18:31) and narrative content (10:30, 13:4). The geography is real, but it is too sparse to place a seam.
- *Journey section's end* among 18:14, 19:27, 19:44 and 19:48. Working label 19:27, with the evidence both ways in the second change above and the plan's `for_fable_end_review` F2. Narrated JOURNEY notices (EXTRACTED family; narrator or speech INFERRED from the quoted forms): 2:42, 9:51, 9:53, 13:22, 17:11, 19:28. The 18:31 hit is inside Jesus' speech (ἀναβαίνομεν εἰς Ἱεροσόλυμα,, RP), and 2:42 is the infancy pilgrimage. The hardness entry's list (9:51; 13:22; 17:11; 19:11; 19:28) is REPORTED. In it, 19:11 is a PARABLE_INTRODUCTION hit with a nearness clause, not a JOURNEY hit, and 9:53 is a JOURNEY hit the list lacks (MEASURED against the inventory).
- *Passion-and-resurrection* (22:1-23:56, then 24:1-53). Tested and modified as above: the macro seam is at 23:49/23:50. The rival 24:12/24:13 (the passion, burial and tomb, then the appearances) is recorded in §7.

Result: 67 parents and 11 writer parts, tiling 1150 WEB verses (MEASURED by `gen_strategy.py`; re-summed by the validator).

## §2 Device matrix

Counts and verse lists are EXTRACTED from `luke_device_inventory.json` (`citation_sweep_constants`, RP verse lists). The role labels are the inventory's own, carried to Fable unchanged. The "parent onsets" column is MEASURED by `gen_strategy.py` against §5.

| family | role | RP count | RP verses | parent onsets among them | use |
|---|---|---|---|---|---|
| NARRATIVE_TRANSITION | onset_candidate | 46 | 1:8 1:23 1:41 1:59 1:65 2:1 2:6 2:15 2:46 3:21 4:36 5:1 5:12 5:17 5:27 6:1 6:6 6:12 7:11 8:1 8:22 8:40 9:18 9:28 9:29 9:33 9:37 9:51 9:57 10:1 10:38 11:1 11:27 14:1 16:22 17:11 17:14 18:35 19:15 19:29 20:1 22:24 24:4 24:15 24:30 24:51 | 2:1, 3:21, 5:1, 5:12, 5:17, 5:27, 6:1, 6:12, 7:11, 8:1, 8:22, 8:40, 9:18, 9:28, 9:37, 9:51, 10:1, 10:38, 11:1, 14:1, 17:11, 18:35, 20:1 | tier-1 with S1-S3 at a verse head; alone opens nothing (rule 1) |
| PARABLE_INTRODUCTION | onset_candidate | 11 (+1 SBLGNT-only: 20:19) | 4:23 5:36 6:39 12:16 13:6 14:7 15:3 18:1 19:11 20:9 21:29 | - | row onset at most, never a parent (rule 5) |
| JOURNEY | onset_candidate | 7 | 2:42 9:51 9:53 13:22 17:11 18:31 19:28 | 9:51, 13:22, 17:11, 18:31, 19:28 | with S1 and closure in narration; 18:31 is in speech (rule 3) |
| CITATION | onset_candidate | 9 | 2:23 3:4 4:4 4:8 4:10 7:27 19:46 20:42 24:46 | - | quotation extent (§6); opens nothing |
| KAI_IDOU | device_constant | 27 | 1:20 1:31 1:36 2:9 2:25 5:12 5:18 7:12 7:37 8:41 9:30 9:38 9:39 10:25 11:31 11:32 11:41 13:11 13:30 14:2 19:2 23:14 23:15 23:50 24:4 24:13 24:49 | 5:12, 10:25, 23:50, 24:13 | never alone; coincides with a new party's arrival (rule 2) |
| AMEN_LEGO | device_constant | 6 | 4:24 12:37 18:17 18:29 21:32 23:43 | - | texture; often a closing saying |
| LEGO_DE_HYMIN | device_constant | 5 | 9:27 12:4 12:8 12:27 13:35 | - | texture |
| GROWTH_NOTICE | device_constant | 3 | 1:80 2:40 2:52 | - | closes the unit it ends (rule 4) |
| GLORIFYING_GOD | device_constant | 8 | 2:20 5:25 5:26 7:16 13:13 17:15 18:43 23:47 | - | closure signal (narrated reaction) |
| FEAR_NOT | device_constant | 7 | 1:13 1:30 2:10 5:10 8:50 12:7 12:32 | - | texture (inside announcements and miracles) |
| MAKARIOI | device_constant | 7 | 6:20 6:21 6:22 10:23 11:28 12:37 12:38 | - | texture; 6:20, 6:21 follow mid-verse pilcrows |
| OUAI_HYMIN | device_constant | 7 | 6:24 6:25 11:42 11:43 11:44 11:47 11:52 | - | texture; 6:25 follows a mid-verse pilcrow |

**Tier-1 seam skeleton (INFERRED).** A parent opens only where the narrator, at a verse head, does one of three things:
- **S1:** changes the place or the time;
- **S2:** narrates a new party's arrival or action (approaches, stands up, brings, sends, is seen);
- **S3:** frames an extended discourse with a party's question or remark that the discourse answers (17:20; 21:5).

The near side must also be closed, by one of these:
- a narrated close (a departure, a reaction, the end of an action);
- a summary or GROWTH_NOTICE;
- a closing saying that ends a speech.

A NARRATIVE_TRANSITION or JOURNEY hit strengthens an S1 onset. It never opens a parent alone.

**Device-onset decision (the plan's `cal_no_onset`; a WORKING RULE, INFERRED, for Fable, OW-28).**
1. A NARRATIVE_TRANSITION hit at a verse head opens a parent only together with S1, S2 or S3 at that verse. Elsewhere it opens nothing on its own and may open a row only beside an independent signal. The hits that open no parent are 1:8, 1:23, 1:41, 1:59, 1:65, 2:6, 2:15, 2:46, 4:36, 6:6, 9:29, 9:33, 9:57, 11:27, 16:22, 17:14, 19:15, 19:29, 22:24, 24:4, 24:15, 24:30, 24:51 (MEASURED against §5).
2. καὶ ἰδού never opens a unit on its own. It coincides with a parent onset only where a new party arrives (5:12, 10:25, 23:50, 24:13; MEASURED against §5); the new party decides, not the particle.
3. A JOURNEY notice in narration may open a row, or a parent with S1 and closure. A JOURNEY hit inside speech (18:31) opens nothing.
4. A GROWTH_NOTICE closes the unit it ends (1:80, 2:40, 2:52) and opens nothing.
5. A PARABLE_INTRODUCTION opens at most a row, never a parent (§6).
6. A mid-verse RP pilcrow opens nothing: units are verse-granular (spans are `C:V-C:V`). The verse goes whole to one row, and the pilcrow is disclosed in that row.

The device verses that open no parent under this rule are listed (WEB face) in the plan's `cal_no_onset.verses_web`: 66 verses (MEASURED).

**Witness disagreement at parent onsets (MEASURED, `s05_detail.py`).** At 8:40 and 10:38, RP's transition formula is not in SBLGNT. RP 8:40 opens Ἐγένετο δὲ ἐν τῷ ὑποστρέψαι and SBLGNT ⸂Ἐν δὲ⸃ τῷ ⸀ὑποστρέφειν. RP 10:38 opens Ἐγένετο δὲ ἐν τῷ πορεύεσθαι and SBLGNT ⸂Ἐν δὲ⸃ τῷ πορεύεσθαι. Both seams therefore rest on what both witnesses print: the temporal infinitive clause, the new setting and the closure on the near side. The RP-only ἐγένετο corroborates and is disclosed; it never decides. At 6:1 (a parent onset), RP's δευτεροπρώτῳ is not in SBLGNT (Ἐγένετο δὲ ἐν ⸀σαββάτῳ διαπορεύεσθαι); the seam rests on the shared Ἐγένετο δὲ ἐν σαββάτῳ. 9:57 (SBLGNT ⸀Καὶ πορευομένων) is not a parent onset. 2:42 (JOURNEY) and 20:19 (a PARABLE_INTRODUCTION hit only in SBLGNT, and a retrospective reference in both witnesses) are row-internal.

**Texture signals (never open a parent):** AMEN_LEGO, LEGO_DE_HYMIN, GLORIFYING_GOD (a closure signal at 2:20, 5:25-26, 7:16, 13:13, 17:15, 18:43 and 23:47), FEAR_NOT, MAKARIOI and OUAI_HYMIN. **Disclosure objects:** 23:17; SBLGNT's square brackets at 22:19-20, 24:40 and 24:51-52; the sign pairs that cross verses at 22:19-20 and 22:43-44; the sign pair at 23:34a; the WEB empty marker 17:36; the book end toward Acts 1.

**Device-inventory review items, each disposed here (copied by script from the inventory; dispositions INFERRED, carried to Fable):**

- Luke: do the five mid-verse RP pilcrows (6:20, 6:21, 6:25, 9:43, 19:38) license a unit onset inside a verse?: No. Units are verse-granular (spans C:V-C:V), so a mid-verse pilcrow opens nothing; each of the five verses goes whole to one row and the pilcrow is disclosed there (rule 6). 6:20, 6:21 and 6:25 fall inside P18's sermon; 9:43 inside P30 (a row-level rival, §7); 19:38 inside P52 (the pilcrow stands before the acclamation, after the participle that introduces it). Positions confirmed as pre-removal code-point indices (MEASURED).
- Luke: is καὶ ἰδού a unit-onset device or a scene-internal deictic?: A scene-internal deictic by default; it never opens a unit alone (rule 2). It coincides with a parent onset only where a new party arrives (see rule 2's list), and the new party decides.
- Luke: does a bare γέγραπται outside the closed citation formulae count as a citation formula?: No. 10:26 asks what is written in the law; no quotation follows the word, so it is not a citation formula and fixes no quotation extent (INFERRED from the verse's own question).
- Luke: are the parable introductions outside the six-word window (wide window, or verb after παραβολήν) introductions?: 12:41 and 20:19 are references to a parable already told (a question; a retrospective closure clause), not introductions; 18:9 is an introduction (a narrator's speech-introduction naming its addressees and ending in τὴν παραβολὴν ταύτην) and is a candidate row onset inside P47 (rule 5).
- Luke: which καὶ ἐγένετο / ἐγένετο δέ verses are narrative transitions rather than 'became' or 'there was'?: Those verse-initial forms that set a new time or place for a new scene (the onsets of P06, P09, P13-P15, P17, P18, P20, P23, P25, P26, P28-P31, P34, P35, P43, P46, P50, P53 among them, with P16 and P32 by μετὰ ταῦτα) are transitions; the forms inside running scenes (rule 1's list) are temporal clauses of the scene and open nothing alone. Per-verse confirmation is Fable's.
- Luke: RP/SBLGNT disagreements inside the onset-candidate families: 8:40 and 10:38 are parent onsets whose ἐγένετο is RP-only: the seams rest on the shared temporal infinitive clause, setting and closure (§2). 9:57 (RP-only ἐγένετο) is row-internal. 2:42 (JOURNEY) differs in a participle only and is row-internal. 20:19 is an SBLGNT-only parable reference and is row-internal. No citation disagreement. Each is disclosed in its row.

## §3 Numbering, witness and language discipline

**Numbering (EXTRACTED from `web_greek_offset_map.json` and `luke_start_readiness.v1.json`; MEASURED by `s02_facts.py` through `luke_lib`).** Every ref is offset zero, and the numbering is NOT identity: the map declares `identity_throughout: false`, `ref_offset_zero_throughout: true` and two zones.
- WEB and RP print the same 1150 verses in 24 chapters. SBLGNT prints 1149.
- **17:36** (`web_empty_marker`): WEB keeps a verse marker that carries only a footnote. No staged witness prints a verse there, so 17:36 is not a verse of the book on any face here. It sits inside chapter 17, whose verse count is 36 and whose last verse number is 37. A span such as 17:20-18:14 runs across it; its verse count comes from `luke_lib` (VERSES), never from its numeric extent.
- **23:17** (`absent_in_sbl`): RP and WEB print it; SBLGNT does not. RP: Ἀνάγκην δὲ εἶχεν ἀπολύειν αὐτοῖς κατὰ ἑορτὴν ἕνα. WEB: Now he had to release one prisoner to them at the feast. The row holding 23:17 quotes RP and states that SBLGNT prints no such verse. That is disclosure, not a verse-presence decision.
- No dual and no MT-face token is written anywhere. An `sbl:` token never names 23:17, and no token of any witness names 17:36 (rule 6).

**One language, two editions.** The original language is Greek throughout; there are no language zones. Argument runs on RP. SBLGNT is quoted to disclose and for nothing else, and a rival is never rejected on a word that SBLGNT lacks (method record section 7, rule 1).
- 733 verses differ between RP and SBLGNT after skeletonisation (EXTRACTED, `pmarks_Luke.json`).
- 723 verses carry an SBLGNT critical sign (EXTRACTED; MEASURED equal by `s02_facts.py`). The sign characters are U+2E00 814, U+2E01 7, U+2E02 319, U+2E03 319, U+2E04 2, U+2E05 2.
- A sign marks a variant site and nothing else. With no apparatus staged (OW-35), the content of every variant is UNAVAILABLE.
- A sign site is not a difference: 22:19, 24:51 and 24:52 carry signs and square brackets, and 22:43 carries signs only; none of the four is a difference verse (MEASURED). Measure both witnesses' words before calling a verse a difference.

**SBLGNT's square brackets and cross-verse spans (MEASURED, `s06_more.py`; three cross-verse spans, confirming lane D's REPORTED G5).** Four pairs of square brackets stand in SBLGNT (MEASURED). By SBLGNT's convention, as `luke_start_readiness.v1.json` states it (EXTRACTED), they mark words of doubtful authenticity, not Greek wording. RP prints none.
- 22:19-20: opens in 22:19 at ⸂[τὸ ὑπὲρ ὑμῶν διδόμενον· and closes in 22:20 at ἐκχυννόμενον]⸃.. A ⸂⸃ pair spans the same words across the verse boundary.
- 24:40: the whole verse, ⸂[καὶ τοῦτο εἰπὼν … ]⸃.
- 24:51: ⸂[καὶ ἀνεφέρετο εἰς τὸν οὐρανόν]⸃.
- 24:52: ⸂[προσκυνήσαντες αὐτὸν]⸃.
- 22:43-44: SBLGNT prints both verses, inside a ⸂ … ⸃ pair that opens at ⸂ὤφθη δὲ αὐτῷ ἄγγελος and closes at the end of 22:44 (ἐπὶ τὴν γῆν.⸃).
- 23:34a: SBLGNT prints the words, opening with a ⸂ sign: ⸂ὁ δὲ Ἰησοῦς ἔλεγεν· Πάτερ, ἄφες αὐτοῖς,. RP has Ὁ δὲ Ἰησοῦς ἔλεγεν, Πάτερ, ἄφες αὐτοῖς·.
- SBLGNT also prints three pairs of ASCII parentheses (2:2, 2:36-37 and 7:29-30; MEASURED), which the stage report does not count. They are editorial punctuation and never evidence (phase0_defects D1).
- Double brackets: 0.

**Attribution lines, copied verbatim into every writer brief:**
- Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation
- World English Bible (WEB), public domain; its attribution terms travel with any quotation

## §4 Marker policy and cross-tradition scope

**Three mark types, never conflated (EXTRACTED from `pmarks_Luke.json`; MEASURED equal by `s02_facts.py`):**
1. **RP pilcrows.** 144 at a verse start, plus 5 mid-verse (6:20, 6:21, 6:25, 9:43, 19:38). The mid-verse positions are code-point indices before pilcrow removal (MEASURED; lane D's REPORTED G7 is confirmed). 3 verses carry both, so 149 pilcrows stand in 146 verses. A pilcrow is one edition's paragraphing: single-witness evidence that informs and never decides. **The RP layer records no pilcrow at any chapter's first verse (0 of 24; MEASURED).** A row whose front seam is a chapter opening states "RP layer silent at chapter openings", not "no pilcrow" (phase0_defects D2).
2. **WEB paragraph starts.** 394, plus 34 mid-verse entries. These are translation formatting. They never drive or corroborate a boundary (E-23), and neither do WEB footnotes (46 verses), capitals, quotation marks or the one blank poetry-layout line after 6:23.
3. **SBLGNT sign sites.** 723 verses. Each marks a variant site only.

**Direction.** Both paragraph layers record a mark at the paragraph's FIRST verse (EXTRACTED from the `pmarks_Luke.json` notes). A mark at verse N divides N-1 from N. A row's disclosure set is: the mark on its first verse (its front seam), every mark inside its span, and the mark on the verse after its last verse (its end seam). Disclosure is unconditional (method record section 6).

**Independence check (method record section 4; MEASURED by `gen_strategy.py`).**
- Of the 66 parent onsets after 1:1, 45 fall on an RP pilcrow. Every one of the other 21 is either a chapter's first verse, where the RP layer is silent, or one of the non-chapter-opening onsets 13:22, 20:20.
- 63 parent onsets fall on a WEB paragraph start. That is no evidence: the WEB marks 394 verses, and no seam in §5 cites it.
- RP and WEB agree on 124 paragraph starts.
- 24:1, a parent onset in the recalled shape, is a row matter inside P64 here. The RP layer is silent there, as at every chapter opening.

**What each staged witness does at the disputed passages (MEASURED; `s04_seams.py`, `s06_more.py`):**

| passage | RP | SBLGNT | WEB |
|---|---|---|---|
| 17:36 | no verse | no verse | an empty marker with a footnote; no text |
| 22:19-20 | prints | prints, in square brackets and a ⸂⸃ pair across the verses | prints; no footnote at either verse |
| 22:43-44 | prints | prints, inside a ⸂⸃ pair across the verses | prints; no footnote at either verse |
| 23:17 | prints (8 words) | no verse | prints, with a footnote |
| 23:34 | prints 34a | prints 34a inside a ⸂⸃ pair | prints 34a; no footnote |
| 24:12 | prints (22 words) | prints (21 words, with signs) | prints; no footnote |
| 24:36 | καὶ λέγει αὐτοῖς, Εἰρήνη ὑμῖν. closes the verse | ends at ἐν μέσῳ ⸀αὐτῶν.; it does not print the greeting | prints the greeting; no footnote |
| 24:40 | prints | the whole verse in square brackets | prints; no footnote |
| 24:51-52 | prints | square brackets round ⸂[καὶ ἀνεφέρετο εἰς τὸν οὐρανόν]⸃ (24:51) and round ⸂[προσκυνήσαντες αὐτὸν]⸃ (24:52) | prints; no footnote |

The other places the hardness scorer names (REPORTED) were measured too:
- 24:3: SBLGNT has no τοῦ κυρίου Ἰησοῦ..
- 24:6: both witnesses print the clause; the difference is orthographic (ἀλλ’/ἀλλὰ).
- 2:14: RP εὐδοκία. against SBLGNT ⸀εὐδοκίας.
- 1:46: both print the name: RP Καὶ εἶπεν Μαριάμ, and SBLGNT Καὶ εἶπεν Μαριάμ· (each edition's punctuation; no sign site). The "Elizabeth" reading is in no staged witness; it is a versional reading, REPORTED from memory by the scorer.
- 3:36: RP τοῦ Καϊνάν,, SBLGNT τοῦ Καϊνὰμ. Both print the name.
- 6:1: δευτεροπρώτῳ is in RP only.
- 9:55-56: RP's plus-words (17 RP words against 5 SBLGNT words at 9:56).
- 11:2-4: RP's longer wording (31 against 15 words at 11:2).
- 10:1: RP has 26 words and SBLGNT 28, with three signs (⸀⸀⸁). Which words make the difference, and so the seventy or seventy-two question, is for the row to measure; the scorer's note is REPORTED.
- 23:43: RP Ἀμὴν λέγω σοι, σήμερον against SBLGNT Ἀμήν ⸂σοι λέγω⸃ σήμερον. The punctuation is each edition's own. No row decides it.
- 24:53: RP ends τὸν θεόν. Ἀμήν.; SBLGNT ends τὸν ⸀θεόν..

A disputed passage is a disclosure object. Its textual status is never by itself a reason for a seam or against one. What decides the rows that hold it is the narrative signals at each row's edges, assessed from both faces, as in §5 and §6.

**Cross-tradition scope (METADATA, prose only; never a refs entry, boundary evidence or counterevidence).** It covers:
- readings in unstaged witnesses: 17:36 as other witnesses print it; the Western text's shorter readings in chapters 22 and 24; other witnesses' handling of 22:43-44 and 23:34a;
- the SBLGNT apparatus and other critical editions;
- the ancient versions;
- synoptic theories (Markan priority, a sayings source, Luke's use of Matthew, and the others);
- Luke-Acts unity, source and composition theories;
- patristic and later reception.

**Reception, reported neutrally (REPORTED from the hardness entry's `ecclesial_contestedness`, lines 179-210; never adjudicated here and never moving a seam).** As the entry reports them:
- 1:28: "full of grace" against "favoured one", with the Ave Maria and the Immaculate Conception as its locus;
- 1:48 and 2:7: Marian veneration and "firstborn";
- 2:14: the Gloria's wording, which differs between Byzantine/KJV, Vulgate and modern renderings;
- 22:19-20: "in remembrance", memorial against sacrifice, and the D omission;
- 22:43-44 and 23:34a: canonicity;
- 23:43: "today" in paradise, the intermediate state against a soul-sleep punctuation;
- 16:19-31: Hades and the purgatory debates;
- 16:18: divorce;
- 22:31-32: Peter's role;
- 17:21: "within you" in mystical readings;
- 18:15-17: infant baptism;
- 3:22: D's "today I have begotten you";
- 24:51: the ascension clause.
A row that touches one of these names the reading and the tradition that holds it, and stops there.

## §5 Parent architecture, byte-anchored

**Parent rule (INFERRED; a working rule for Fable).** A parent is one narrative occasion, or the time-marked stages that tie (g) binds into one. A parent seam needs an S1, S2 or S3 onset at a verse head (§2) and closure on the near side. An onset stays inside the running parent, as a row seam, when one of these ties binds it. Each tie binds exactly the onsets listed under it: its wording describes them and is not a test that reaches further (a3, CF-05 to CF-09). Onsets that the wording might seem to cover, such as 21:5, 23:1, 23:26 and 24:13, open parents. Whether a closed definition of the ties exists is F1, for Fable:
- **(a) participant tie.** The onset clause needs a participant named only in the preceding unit. 6:17 Καὶ καταβὰς μετ’ αὐτῶν,: "with them" is the Twelve of 6:13-16. A clause with no expressed subject is not by itself a participant tie: 20:20, 22:54 and 23:26 open parents. 24:1 is not claimed under this tie, because its women are named already at 23:49 (a2, C2-D3). Binds 6:17 only (24:13 opens P65).
- **(b) frame.** The parent opens a frame and closes it: the sending and return at 9:1-10 and 10:1-17; the crossing at 8:22-37; Herod and the return to Pilate at 23:7-11; the approach to Jerusalem at 19:28-45. Binds the onsets inside these frames only.
- **(c) explicit pairing.** 6:6 Ἐγένετο δὲ καὶ ἐν ἑτέρῳ σαββάτῳ: "on another sabbath" pairs with 6:1.
- **(d) a sequel in the same sequence with the same company.** Binds 4:38, 4:40, 4:42, 9:57, 22:14 and 22:66 only (23:1 and 23:26 open parents): 4:38 and 4:40 at Capernaum; 4:42 at daybreak, outside the town, where the Capernaum crowds seek him out and try to keep him from leaving them (the sequence closes at 4:44); 9:57, the same company on the same road after 9:51-56; 22:14, the meal of the day whose preparation 22:7-13 tells; 22:66 at daybreak, in the same custody, as he is led into their council.
- **(e) an opening summary stays with the scene it introduces.** 4:14-15, 8:1-3.
- **(f) simultaneity with the principal already present.** A genitive absolute or ἔτι-clause that holds the speech in progress keeps the onset inside when Jesus is already present in the scene: 19:11 Ἀκουόντων δὲ αὐτῶν ταῦτα, προσθεὶς εἶπεν παραβολήν; 22:47 Ἔτι δὲ αὐτοῦ λαλοῦντος, where the crowd comes to him. It does not bind at 24:36 Ταῦτα δὲ αὐτῶν λαλούντων, whose main clause is his own arrival, αὐτὸς ὁ Ἰησοῦς ἔστη ἐν μέσῳ αὐτῶν: that opens an appearance (P66). Binds 19:11 and 22:47 only (21:5 opens P57).
- **(g) a formula or a demand the text repeats across the stages it links.** Binds 2:21, 2:22 and 11:29 only. Luke's own repeated wording binds the stages it links. The formula ἐπλήσθησαν αἱ ἡμέραι (2:6, 2:22) and ἐπλήσθησαν ἡμέραι (2:21) chains birth, naming and presentation in P06, which the growth summary Τὸ δὲ παιδίον ηὔξανεν closes at 2:40 as it closes John's birth narrative at 1:80. The sign sought at 11:16, σημεῖον παρ’ αὐτοῦ ἐζήτουν, is answered at 11:29, σημεῖον ἐπιζητεῖ, inside P36. Neither is the diptych, which §1 keeps from ever being a seam source.

Speech-introductions never open a parent: εἶπεν or ἔλεγεν with an addressee, including a questioner from the present audience, as at 12:13 and 18:18. Nor do parable introductions, καὶ ἰδού without a new party, or the mid-verse pilcrows.

Columns:
- *opening words*: the first eight words of the parent's first verse, sliced from `Luke_web_clean.txt` by `gen_strategy.py` with the footnote markers removed (WEB);
- *onset side*: the evidence at the parent's first verse;
- *close side*: the evidence at the last verse of the preceding parent.
Device names are EXTRACTED families; "RP¶" means an RP pilcrow at the onset verse (EXTRACTED; single-witness, informs only); classes and closure types are INFERRED.

| id | span | verses | opening words (WEB) | onset side | close side (previous parent's end) | title |
|---|---|---|---|---|---|---|
| P01 | 1:1-1:4 | 4 | Since many have undertaken to set in order | book start; first-person periodic preface to Theophilus; chapter opening: RP layer silent (EXTRACTED) | - | Preface |
| P02 | 1:5-1:25 | 21 | There was in the days of Herod, the | S1 time setting (days of Herod) + new cast; genre change from preface; RP¶ (EXTRACTED) | 1:4 the preface's period ends | Announcement to Zechariah |
| P03 | 1:26-1:38 | 13 | Now in the sixth month, the angel Gabriel | S1 'sixth month' + place (Nazareth) + cast; RP¶ (EXTRACTED) | 1:24-25 Elizabeth's seclusion closes with her words | Announcement to Mary |
| P04 | 1:39-1:56 | 18 | Mary arose in those days and went into | S1 Mary's journey to the hill country; RP¶ (EXTRACTED) | 1:38 the angel departed (narrated departure) | Visitation; Magnificat |
| P05 | 1:57-1:80 | 24 | Now the time that Elizabeth should give birth | S1 time (Elizabeth's time fulfilled); RP¶ (EXTRACTED) | 1:56 Mary returned to her house (narrated return) | Birth and naming of John; Benedictus |
| P06 | 2:1-2:40 | 40 | Now in those days, a decree went out | S1 + NARRATIVE_TRANSITION (the decree); chapter opening: RP layer silent (EXTRACTED); 2:21 and 2:22 stay inside by tie (g) | 1:80 GROWTH_NOTICE; John in the wilderness | Birth of Jesus; shepherds; naming; presentation |
| P07 | 2:41-2:52 | 12 | His parents went every year to Jerusalem at | S1 the annual pilgrimage (habitual imperfect); RP¶ (EXTRACTED) | 2:40 GROWTH_NOTICE | The boy in the temple |
| P08 | 3:1-3:20 | 20 | Now in the fifteenth year of the reign | S1 synchronism; chapter opening: RP layer silent (EXTRACTED) | 2:52 GROWTH_NOTICE (προέκοπτεν) | John's ministry and imprisonment |
| P09 | 3:21-3:38 | 18 | Now when all the people were baptized, Jesus | S1 + NARRATIVE_TRANSITION; RP¶ (EXTRACTED) | 3:20 John shut up in prison (narrated close of his career) | Baptism; genealogy |
| P10 | 4:1-4:13 | 13 | Jesus, full of the Holy Spirit, returned from | S1 return from the Jordan into the wilderness; chapter opening: RP layer silent (EXTRACTED) | 3:38 the genealogy ends (list end) | Testing in the wilderness |
| P11 | 4:14-4:30 | 17 | Jesus returned in the power of the Spirit | S1 return to Galilee; opening summary 4:14-15 stays (tie e); RP¶ (EXTRACTED) | 4:13 the devil departed 'until another time' (WEB) (narrated departure) | Galilee summary; Nazareth |
| P12 | 4:31-4:44 | 14 | He came down to Capernaum, a city of | S1 came down to Capernaum; sequels in the Capernaum sequence 4:38, 4:40, 4:42 (tie d); RP¶ (EXTRACTED) | 4:30 he went his way (departure) | Capernaum |
| P13 | 5:1-5:11 | 11 | Now while the multitude pressed on him and | S1 + NARRATIVE_TRANSITION (lake); chapter opening: RP layer silent (EXTRACTED) | 4:44 summary (preaching in the synagogues) | Call of Simon |
| P14 | 5:12-5:16 | 5 | While he was in one of the cities, | S1 + NARRATIVE_TRANSITION + KAI_IDOU (one of the cities); RP¶ (EXTRACTED) | 5:11 they left everything and followed (narrated close) | Leper; withdrawal |
| P15 | 5:17-5:26 | 10 | On one of those days, he was teaching; | S1 + NARRATIVE_TRANSITION (one of those days) + new party; RP¶ (EXTRACTED) | 5:16 withdrawal to pray (summary) | Paralytic |
| P16 | 5:27-5:39 | 13 | After these things he went out and saw | S1/S2 he went out + new party (Levi); NARRATIVE_TRANSITION (μετὰ ταῦτα); RP¶ (EXTRACTED) | 5:26 amazement; GLORIFYING_GOD 5:25-26 | Levi; fasting question |
| P17 | 6:1-6:11 | 11 | Now on the second Sabbath after the first, | S1 + NARRATIVE_TRANSITION (a sabbath; shared wording only); 6:6 paired (tie c); chapter opening: RP layer silent (EXTRACTED) | 5:39 closing saying | Two sabbath controversies |
| P18 | 6:12-6:49 | 38 | In these days, he went out to the | S1 + NARRATIVE_TRANSITION (mountain, night); 6:17 μετ' αὐτῶν (tie a); RP¶ (EXTRACTED) | 6:11 the opponents' fury (narrated close) | The Twelve; sermon on the plain |
| P19 | 7:1-7:10 | 10 | After he had finished speaking in the hearing | S1 entered Capernaum; hinge verse (F5); chapter opening: RP layer silent (EXTRACTED) | 6:49 the sermon's last parable (closing saying) | Centurion's servant |
| P20 | 7:11-7:17 | 7 | Soon afterwards, he went to a city called | S1 + NARRATIVE_TRANSITION (next day; Nain); RP¶ (EXTRACTED) | 7:10 the servant found well (narrated close) | Widow's son at Nain |
| P21 | 7:18-7:35 | 18 | The disciples of John told him about all | S2 John's disciples report; new party; RP¶ (EXTRACTED) | 7:17 the report went out (summary); GLORIFYING_GOD 7:16 | John's question |
| P22 | 7:36-7:50 | 15 | One of the Pharisees invited him to eat | S2 a Pharisee invites + S1 he enters the house; RP¶ (EXTRACTED) | 7:35 closing saying | The woman forgiven |
| P23 | 8:1-8:18 | 18 | Soon afterwards, he went about through cities and | S1 + NARRATIVE_TRANSITION (cities and villages); opening summary 8:1-3 (tie e); chapter opening: RP layer silent (EXTRACTED) | 7:50 closing saying ('Go in peace' (WEB)) | Tour; sower; lamp |
| P24 | 8:19-8:21 | 3 | His mother and brothers came to him, and | S2 mother and brothers arrive; RP¶ (EXTRACTED) | 8:18 closing saying | True kin |
| P25 | 8:22-8:39 | 18 | Now on one of those days, he entered | S1 + NARRATIVE_TRANSITION (boat); frame 8:26 arrival, 8:37 return (tie b); RP¶ (EXTRACTED) | 8:21 closing saying | Crossing: storm; Gerasene |
| P26 | 8:40-8:56 | 17 | When Jesus returned, the multitude welcomed him, for | S1 + new party; NARRATIVE_TRANSITION RP-only (shared ἐν τῷ + infinitive); RP¶ (EXTRACTED) | 8:39 the man proclaims in the city (narrated close) | Jairus' daughter; the woman |
| P27 | 9:1-9:17 | 17 | He called the twelve together and gave them | S2 calling the Twelve; frame sending 9:1-6 / return 9:10 (tie b); chapter opening: RP layer silent (EXTRACTED) | 8:56 charge to tell no one (narrated close) | Mission; Herod; feeding |
| P28 | 9:18-9:27 | 10 | As he was praying alone, the disciples were | S1 + NARRATIVE_TRANSITION (praying alone); RP¶ (EXTRACTED) | 9:17 the leftovers gathered (narrated close) | Confession; first prediction |
| P29 | 9:28-9:36 | 9 | About eight days after these sayings, he took | S1 + NARRATIVE_TRANSITION (about eight days; the mountain); RP¶ (EXTRACTED) | 9:27 closing saying | Transfiguration |
| P30 | 9:37-9:50 | 14 | On the next day, when they had come | S1 + NARRATIVE_TRANSITION (next day; descent) + new party; RP¶ (EXTRACTED) | 9:36 the three kept silent (narrated close) | Healing; second prediction; greatness |
| P31 | 9:51-9:62 | 12 | It came to pass, when the days were | S1 + NARRATIVE_TRANSITION + JOURNEY (9:51, 9:53); 9:57 same company on the same road (tie d); RP¶ (EXTRACTED) | 9:50 closing saying | Departure for Jerusalem; would-be followers |
| P32 | 10:1-10:24 | 24 | Now after these things, the Lord also appointed | S2 the Lord appointed; NARRATIVE_TRANSITION (μετὰ δὲ ταῦτα); return 10:17 (tie b); chapter opening: RP layer silent (EXTRACTED) | 9:62 closing saying | The seventy sent and returned |
| P33 | 10:25-10:37 | 13 | Behold, a certain lawyer stood up and tested | S2 + KAI_IDOU (a lawyer stood up); RP¶ (EXTRACTED) | 10:24 closing saying | Lawyer; the Samaritan |
| P34 | 10:38-10:42 | 5 | As they went on their way, he entered | S1 + village; NARRATIVE_TRANSITION RP-only (shared ἐν τῷ πορεύεσθαι); RP¶ (EXTRACTED) | 10:37 'Go and do likewise' (WEB) | Martha and Mary |
| P35 | 11:1-11:13 | 13 | When he finished praying in a certain place, | S1 + NARRATIVE_TRANSITION (a certain place); chapter opening: RP layer silent (EXTRACTED) | 10:42 closing saying | Prayer |
| P36 | 11:14-11:36 | 23 | He was casting out a demon, and it | S2 a new event (casting out a demon); RP¶ (EXTRACTED); 11:29 stays inside by tie (g): the sign sought at 11:16 is answered there | 11:13 closing saying | Beelzebul; sign; lamp |
| P37 | 11:37-11:54 | 18 | Now as he spoke, a certain Pharisee asked | S2 a Pharisee asks + S1 he enters; RP¶ (EXTRACTED) | 11:36 closing saying | Meal and woes |
| P38 | 12:1-12:59 | 59 | Meanwhile, when a multitude of many thousands had | S2 myriads gathered; chapter opening: RP layer silent (EXTRACTED) | 11:53-54 departure; opponents lie in wait (narrated close) | Teaching before the myriads |
| P39 | 13:1-13:9 | 9 | Now there were some present at the same | S2 some present report (anchor 'at the same time' (WEB)); chapter opening: RP layer silent (EXTRACTED) | 12:59 closing saying | Galileans; fig tree |
| P40 | 13:10-13:21 | 12 | He was teaching in one of the synagogues | S1 a synagogue on the sabbath; RP¶ (EXTRACTED) | 13:9 the parable ends | Bent woman; mustard; leaven |
| P41 | 13:22-13:30 | 9 | He went on his way through cities and | S1 + JOURNEY (cities and villages toward Jerusalem); no RP¶ (EXTRACTED) | 13:21 the parable ends | Narrow door |
| P42 | 13:31-13:35 | 5 | On that same day, some Pharisees came, saying | S2 Pharisees approached (anchor 'that same day'); RP¶ (EXTRACTED) | 13:30 closing saying (last and first) | Herod; lament over Jerusalem |
| P43 | 14:1-14:24 | 24 | When he went into the house of one | S1 + NARRATIVE_TRANSITION (house, sabbath); one meal (tie d); chapter opening: RP layer silent (EXTRACTED) | 13:35 closing quotation | Sabbath meal at a ruler's house |
| P44 | 14:25-14:35 | 11 | Now great multitudes were going with him. He | S2 great crowds travelling with him; RP¶ (EXTRACTED) | 14:24 the parable ends | Cost of discipleship |
| P45 | 15:1-17:10 | 73 | Now all the tax collectors and sinners were | S2 tax collectors and sinners draw near; chapter opening: RP layer silent (EXTRACTED) | 14:35 closing formula ('who has ears') | Lost sheep, coin, son; steward; rich man and Lazarus; sayings |
| P46 | 17:11-17:19 | 9 | As he was on his way to Jerusalem, | S1 + NARRATIVE_TRANSITION + JOURNEY; RP¶ (EXTRACTED) | 17:10 closing saying | Ten lepers |
| P47 | 17:20-18:14 | 31 | Being asked by the Pharisees when God’s Kingdom | S3 asked by the Pharisees when the kingdom comes; RP¶ (EXTRACTED) | 17:19 closing saying ('Your faith has healed you' (WEB)) | Kingdom; day of the Son of Man; two prayer parables |
| P48 | 18:15-18:30 | 16 | They were also bringing their babies to him, | S2 people bringing infants; RP¶ (EXTRACTED) | 18:14 closing saying | Infants; the ruler |
| P49 | 18:31-18:34 | 4 | He took the twelve aside and said to | S2 taking the Twelve aside (JOURNEY hit is in speech); RP¶ (EXTRACTED) | 18:29-30 closing saying (amen) | Third passion prediction |
| P50 | 18:35-18:43 | 9 | As he came near Jericho, a certain blind | S1 + NARRATIVE_TRANSITION (drawing near Jericho); RP¶ (EXTRACTED) | 18:34 they understood none of this (narrated close) | Blind man near Jericho |
| P51 | 19:1-19:27 | 27 | He entered and was passing through Jericho. | S1 entering Jericho; 19:11 parable intro with simultaneity (tie f; row); chapter opening: RP layer silent (EXTRACTED) | 18:43 GLORIFYING_GOD (narrated close) | Zacchaeus; the pounds |
| P52 | 19:28-19:48 | 21 | Having said these things, he went on ahead, | S1 + JOURNEY (going up); approach frame 19:29, 19:37, 19:41, 19:45 (tie b); RP¶ (EXTRACTED) | 19:27 the parable ends | Approach, entry, temple |
| P53 | 20:1-20:19 | 19 | On one of those days, as he was | S1 + NARRATIVE_TRANSITION (one of the days, in the temple); chapter opening: RP layer silent (EXTRACTED) | 19:47-48 summary (teaching daily) | Authority; tenants |
| P54 | 20:20-20:26 | 7 | They watched him and sent out spies, who | S2 they sent spies; no RP¶ (EXTRACTED) | 20:19 they sought to seize him, feared the people (narrated close) | Tribute |
| P55 | 20:27-20:47 | 21 | Some of the Sadducees came to him, those | S2 Sadducees approached; RP¶ (EXTRACTED) | 20:26 they marvelled and were silent (narrated close) | Resurrection question; David's son; scribes |
| P56 | 21:1-21:4 | 4 | He looked up and saw the rich people | S2 looking up he saw (new figures); chapter opening: RP layer silent (EXTRACTED) | 20:47 closing saying | The widow's offering |
| P57 | 21:5-21:38 | 34 | As some were talking about the temple and | S3 some spoke of the temple; RP¶ (EXTRACTED) | 21:4 closing saying | Discourse in the temple; summary |
| P58 | 22:1-22:6 | 6 | Now the feast of unleavened bread, which is | S1 the feast drew near; chapter opening: RP layer silent (EXTRACTED) | 21:37-38 summary (temple by day, the mount by night) | Plot and Judas |
| P59 | 22:7-22:38 | 32 | The day of unleavened bread came, on which | S1 the day of unleavened bread; 22:14 (tie d); RP¶ (EXTRACTED) | 22:6 Judas sought opportunity (narrated close) | Passover meal and table talk |
| P60 | 22:39-22:53 | 15 | He came out and went, as his custom | S1 went out to the Mount of Olives; 22:47 simultaneity (tie f); RP¶ (EXTRACTED) | 22:38 'That is enough' (WEB) | Mount of Olives; arrest |
| P61 | 22:54-22:71 | 18 | They seized him and led him away, and | S1 seized and led to the high priest's house; 22:66 (tie d); RP¶ (EXTRACTED) | 22:53 closing saying ('your hour') | High priest's house; council |
| P62 | 23:1-23:25 | 25 | The whole company of them rose up and | S1 the company led him to Pilate; Herod frame 23:7-11 (tie b); chapter opening: RP layer silent (EXTRACTED) | 22:71 the council's closing statement | Pilate; Herod; Pilate |
| P63 | 23:26-23:49 | 24 | When they led him away, they grabbed one | S1 as they led him away; RP¶ (EXTRACTED) | 23:25 delivered to their will (narrated close) | Way of the cross; crucifixion; death |
| P64 | 23:50-24:12 | 19 | Behold, there was a man named Joseph, who | S2 + KAI_IDOU (Joseph); 23:56/24:1 μέν/δέ construction; RP¶ (EXTRACTED) | 23:49 they stood at a distance watching (narrated close) | Burial; the women; empty tomb |
| P65 | 24:13-24:35 | 23 | Behold, two of them were going that very | S1 + KAI_IDOU (two going to Emmaus that day); RP¶ (EXTRACTED) | 24:12 Peter departs wondering (narrated close) | Emmaus |
| P66 | 24:36-24:49 | 14 | As they said these things, Jesus himself stood | S2 Jesus stood among them (a simultaneity clause whose main clause is his own arrival: not tie f); RP¶ (EXTRACTED) | 24:35 they recounted (narrated close) | Appearance; commission |
| P67 | 24:50-24:53 | 4 | He led them out as far as Bethany, | S1 led them out to Bethany; RP¶ (EXTRACTED) | 24:49 closing saying ('wait in the city' (WEB)) | Departure |

Seam strength (INFERRED). The weakest parent seams are the S2 onsets after a closing saying with no narrated close: 8:19, 10:25, 13:1, 13:31, 18:15, 21:1. Each has a rival in §7. Seams with evidence against them, where a construction or participant tie spans the verse boundary, were not made parent seams: 6:16/6:17, 9:56/9:57, 19:44/19:45 and 23:56/24:1.

## §6 unit_type vocabulary and granularity

**Vocabulary.** A row carries exactly one `unit_type` from this list. A writer who needs another names it in an uncertainty note; it is never coined in a row.
- `preface`
- `announcement` (an angelic announcement scene)
- `birth_scene` (birth, circumcision and naming)
- `canticle_with_frame`
- `genealogy`
- `miracle_healing`, `miracle_exorcism`, `miracle_nature`, `miracle_raising`
- `call_or_commissioning`
- `controversy_dialogue`
- `parable_with_frame`
- `sayings_cluster`
- `discourse_section`
- `meal_scene`
- `journey_notice`
- `summary_or_growth_notice`
- `passion_prediction_with_sequel`
- `passion_scene`
- `burial_scene`
- `empty_tomb_narrative`
- `appearance_narrative`
- `departure`

**Granularity (INFERRED; no figure here is a predecessor's).**
- Target rows of 4 to 15 verses (an INFERRED design parameter of this strategy: not a Luke measurement, and not taken from John's strategy, whose text has neither figure, REPORTED from the orchestrator's a2 ruling).
- A row of 1 to 3 verses only where both faces carry evidence. Examples: a summary at 4:14-15, inside its parent; the third passion prediction 18:31-34, which is P49 whole.
- A row of more than 20 verses (an INFERRED design parameter, as above) only for an unbroken unit with no internal speech-introduction or setting clause. The candidates are the genealogy 3:23-38 (one row: a single list opened by Καὶ αὐτὸς ἦν ὁ Ἰησοῦς, with no internal formula; never split by name groups) and the parable 15:11-32 (its own speech-introduction Εἶπεν δέ, opens it).

**Voice extent: how a writer decides it.** WEB quotation marks never decide it. Greek prints none.
- **A discourse** begins at the narrator's speech-introduction and ends where the narrator resumes with an action, a reaction, a departure or a new speech-introduction.
  - The sermon begins inside 6:20: its frame Καὶ αὐτὸς ἐπάρας τοὺς ὀφθαλμοὺς αὐτοῦ precedes the mid-verse pilcrow, and the verse goes whole to the first beatitude row. It ends at 6:49. 7:1's Ἐπεὶ δὲ ἐπλήρωσεν πάντα τὰ ῥήματα αὐτοῦ is retrospective closure inside the verse that opens P19 (§7 F5).
  - The discourse of 21:5-36 is framed by 21:5-7, the remark and the question, and closed by the summary 21:37-38: Ἦν δὲ τὰς ἡμέρας ἐν τῷ ἱερῷ.
  - The table talk of 22:14-38 runs from the setting at 22:14 to 22:38, and narration resumes at 22:39.
  - Two extents are contested, and are disclosed, not settled. At 7:29-30 the narrator reports the response of the people and of the Pharisees inside the discourse on John, and 7:31 continues the speech with an inferential particle and no new speech-introduction in RP. So 'the discourse ends at 7:28' and 'the speech runs through 7:35 around a narrator's aside' are rivals; SBLGNT's parentheses there are editorial punctuation and never evidence. At 16:8 the commending 'lord' (WEB) may be the master in the story or the narrator's Lord, so the parable may end at 16:7 or inside 16:8; 16:9 opens with the speaker's own 'I tell you' (WEB). A writer names both readings in each place (INFERRED).
- **A canticle stays with its frame.**
  - 1:46-55: the frame Καὶ εἶπεν Μαριάμ, is inside 1:46.
  - 1:68-79: the frame is 1:67, καὶ προεφήτευσεν, λέγων,.
  - 2:14: the frame is the end of 2:13, καὶ λεγόντων,.
  - 2:29-32: the frame is the end of 2:28, καὶ εἶπεν,.
  Each frame verse and its canticle stand in one row, and a canticle is never split. Whether the canticle shares that row with its wider scene is the writer's call, argued from both faces. The closing verses are 1:56, 1:80, 2:15 and 2:33, and each is a narrative resumption (INFERRED from the sliced openings).
- **A scripture quotation** runs from its citation formula, or the narrator's reading clause, to the point where narration or the speaker's own words resume.
  - 3:4-6: the formula ὡς γέγραπται ἐν βίβλῳ λόγων Ἠσαΐου τοῦ προφήτου, (3:4; the text names Isaiah as its source); narration resumes at Ἔλεγεν οὖν (3:7).
  - 4:18-19: the reading clause, in 4:17 after βιβλίον Ἠσαΐου τοῦ προφήτου (the text names Isaiah as its source), is εὗρεν τὸν τόπον οὗ ἦν γεγραμμένον, (a γεγραμμένον form, not a CITATION family member); narration resumes at Καὶ πτύξας τὸ βιβλίον,.
  - The other CITATION verses (2:23, 4:4, 4:8, 4:10, 7:27, 19:46, 20:42, 24:46) are inside speech or narration, and their quotations end inside the same verse or the next.
  No row seam falls inside a quotation.
- **Parables and sayings clusters with no formula seam (11:1-13; 15:1-32; 16:1-31; 18:9-14).** A row seam inside a speech is allowed only at one of these:
  - a narrator's speech-introduction (εἶπεν or ἔλεγεν δέ, with καί or an addressee);
  - a PARABLE_INTRODUCTION hit;
  - the opening of a parable or sayings unit that the text marks by form, after a closing saying, where the writer names the form.
  Topic change alone is not a seam (the over-split guard). The under-split guard is that a unit with its own speech-introduction is never merged into the previous row unless a tie (a)-(g) binds it.
  - In 15:1-32 the singular τὴν παραβολὴν ταύτην, introduces what follows. 15:8 opens with a disjunctive question continuing 15:4-7, and 15:11 has its own introduction. Name both readings; do not pre-decide.
  - In 11:1-13 the request at 11:1 frames 11:2-4. 11:5 opens Καὶ εἶπεν πρὸς αὐτούς,, a speech-introduction to the same addressees.
  - 16:1-31 has introductions at 16:1 (with καί) and 16:15, a reacting party at 16:14, and a parable opening at 16:19 with no introduction.
  - 18:9-14 is introduced by Εἶπεν δὲ πρός τινας.

**The over-split risk in the travel narrative (INFERRED).** P38 (12:1-59), P45 (15:1-17:10) and P47 (17:20-18:14) are long speech parents. Their internal speech-introductions (12:13, 12:15, 12:16, 12:22, 12:41, 12:42, 12:54; 15:3, 15:11, 16:1, 16:15, 17:1, 17:5, 17:6; 17:22, 18:1, 18:6, 18:9) are the candidate row seams; each opens with a speech verb in RP (MEASURED, `s07_check.py`). A row seam elsewhere needs a named form signal, and the check in §10 (K6) lists every such row seam for the reviewers.

## §7 Expected low-confidence regions

**FLAGGED REGIONS: the nine prepared scrutiny targets (copied by script from the readiness record).** Each names the region and what the final checker must read in it:

1. FLAGGED REGION `1:1-4 preface`: Inside P01. The final checker reads 1:1-4 against 1:5 in RP and confirms the genre change and the period's end; no device stands at 1:5 (EXTRACTED: no family hit).
2. FLAGGED REGION `1:5-2:52 (canticles 1:46-55, 1:68-79, 2:14 variant, 2:29-32; 1:46 'Mary/Elizabeth')`: P02-P07, split between W01 and W02 at 1:80/2:1; read whole for the diptych. The checker reads each canticle frame (1:46; 1:67; 2:13; 2:28) with its canticle (K4), the GROWTH_NOTICE closures (1:80, 2:40, 2:52), the 2:14 difference (RP εὐδοκία, SBLGNT εὐδοκίας) and the 2:20/2:21 rival; the 1:46 'Elizabeth' reading is in no staged witness (MEASURED) and stays REPORTED metadata.
3. FLAGGED REGION `3:1-38 (3:19-20 order; 3:36 Cainan)`: P08-P09. The checker reads 3:19-20, the imprisonment narrated before the baptism, as the narrated close of P08 (no reordering), the genealogy 3:23-38 as one row, and the differences at 3:33 (signs) and 3:36 (Καϊνάν/Καϊνὰμ: both witnesses print the name, MEASURED).
4. FLAGGED REGION `4:16-30; 6:1 variant; 6:20-49 against Matt 5-7`: P11 (4:16-30), P17 (6:1, δευτεροπρώτῳ RP-only; the seam rests on shared wording) and P18 (6:20-49). The checker reads the sermon's frame (6:17 tie, 6:20 mid-verse pilcrow), its end at 6:49 and the 7:1 hinge (F5); Matthew 5-7 is CROSS_BOOK metadata only.
5. FLAGGED REGION `9:51-19:27 travel narrative (journey notices; 11:2-4; 15:1-32; 16:1-31; 17:20-37 with 17:21, 17:36; 18:9-14; 19:11-27)`: P31-P51 across W05-W09. The checker reads every narrated JOURNEY notice (9:51, 9:53, 13:22, 17:11, 19:28) and confirms 18:31 is speech; the RP plus-words at 11:2-4; the clusters 15:1-32, 16:1-31 and 18:9-14 against the K6 seam list, and the cluster 11:1-13 (P35; a hardness boundary risk) against the §6 speech-cluster rule; 17:20-37 across the 17:36 marker (no token names it; verse counts from luke_lib); 17:21 is a difference verse with one sign (RP 16 words, SBLGNT 15; ἐντὸς ὑμῶν in both; MEASURED s04); 19:11-27 inside P51.
6. FLAGGED REGION `21:5-38`: P57. The checker reads the frame 21:5-7, the discourse to 21:36 and the summary 21:37-38, and that no row seam inside 21:5-36 rests on WEB layout; prophecy breaks inside are interpretive and carry rivals.
7. FLAGGED REGION `22:7-46 (22:17-20 cup-bread-cup; 22:19b-20; 22:43-44)`: P59-P60. The checker reads 22:17-20 in both witnesses, SBLGNT's square brackets and cross-verse sign pair at 22:19-20, the sign pair across 22:43-44, and that no seam rests on the bracketed or signed words alone.
8. FLAGGED REGION `23:26-56 (23:34a; 23:43 comma; 23:17 verse)`: P63-P64. The checker reads 23:34a in both witnesses (SBLGNT sign), the 23:43 punctuation (each edition's own; never decided), 23:17 in P62 (RP quoted; the SBLGNT absence stated), and the 23:56/24:1 construction inside P64.
9. FLAGGED REGION `24:1-53 (Western non-interpolations; 24:50-53 into Acts 1)`: P64-P67. The region name is copied from the readiness record. 'Western non-interpolations' is Westcott and Hort's label for these passages and carries their text-critical judgement; it is REPORTED here as a label only, no row adopts it, and no row takes a position on whether a passage SBLGNT brackets or signs belongs to the original text. The checker reads 24:3, 24:12, 24:36, 24:40 and 24:51-52 in both witnesses (MEASURED in §4), the book end 24:50-53 with Acts 1:1-14 as CROSS_BOOK metadata only, and RP's closing Ἀμήν, absent in SBLGNT.

**Hard seams and rival readings (INFERRED; the writer weighs the evidence named, and this record pre-decides no row):**
- **2:20/2:21 against 2:21/2:22, inside P06.** For a row seam at 2:20/2:21: a narrated close at 2:20 (GLORIFYING_GOD), and 2:21's Καὶ ὅτε ἐπλήσθησαν ἡμέραι ὀκτὼ repeats the onset of 2:22, Καὶ ὅτε ἐπλήσθησαν αἱ ἡμέραι. For a row seam at 2:21/2:22: the naming fulfils the angel's word of 1:31 and parallels John's naming at 1:59-63 inside P05. Expect medium_low.
- **4:15/4:16 (inside P11, rule e) and 4:30/4:31.** Nazareth's placement is a synoptic difference (metadata: Mark 6:1-6). The seam rests on S1 alone.
- **6:16/6:17 and 6:19/6:20, inside P18.** The participant tie μετ’ αὐτῶν against the place change to the plain. The rival is a parent seam at 6:16/6:17 (synoptic metadata: Matthew's mountain).
- **6:49/7:1 (§7 F5).** 7:1 is a hinge. Its subordinate clause closes the sermon; its main clause, εἰσῆλθεν εἰς Καπερναούμ., opens the centurion scene. The verse goes to P19 (INFERRED: the main clause carries the scene). The rival is 7:1 as the sermon's closing frame. Matthew's similar closing formula (Matt 7:28-8:5) is metadata only. Expect medium_low.
- **8:39/8:40.** RP-only ἐγένετο (§2). The rival is 8:22-56 as one occasion (the return as frame tie b).
- **9:43a/9:43b**, the mid-verse pilcrow before Πάντων δὲ θαυμαζόντων. The second passion prediction begins mid-verse, and the verse goes whole to one row inside P30. Both readings are row-level.
- **9:56/9:57.** RP-only ἐγένετο; the continuing road ties it (inside P31).
- **10:24/10:25** (S2 after a closing saying; rival: 10:1-37 as one parent). **13:30/13:31** (S2 with the anchor Ἐν αὐτῇ τῇ ἡμέρᾳ; SBLGNT reads ὥρᾳ; rival: 13:22-35 as one parent). **12:59/13:1** (S2 with the anchor ἐν αὐτῷ τῷ καιρῷ; rival: 12:1-13:9 as one parent). **8:18/8:19** (S2 after the closing saying 8:18; rival: 8:4-21 as one occasion, since the crowd of 8:4 is still present at 8:19 and the hearing-and-doing saying of 8:21 answers 8:15 and 8:18; INFERRED). **18:14/18:15** (S2; rival: 18:9-17 as one occasion, the humbling saying of 18:14 answered by the child saying of 18:17, INFERRED; synoptic metadata, ASSUMED: Mark 10:13 parallels the episode; no source theory is stated, and it is never a reason). **20:47/21:1** (S2; the catchword "widows" links 20:47 to 21:2; rival: 20:27-21:4). Expect medium_low on the near-side rows.
- **16:13/16:14 and 16:31/17:1, inside P45.** Speech-introductions with an anaphor (Ἤκουον δὲ ταῦτα πάντα). The rivals are 15:1-32 / 16:1-31 / 17:1-10 as separate parents.
- **17:21/17:22 and 18:8/18:9, inside P47.** The rivals are 17:20-37 / 18:1-14 as separate parents.
- **19:27/19:28, 19:44/19:45 and 19:48/20:1 (§7 F2).**
- **23:56/24:1, inside P64.** The μέν/δέ construction (§5; the participant tie is not claimed here, because the women are named already at 23:49). The rival keeps a parent seam there, as the traditional chapter shape does. Synoptic metadata: Mark 16:1 dates the purchase of the spices after the sabbath. Expect low to medium_low wherever a row seam is drawn at 23:55/23:56 or at 23:56/24:1.
- **24:49/24:50 and the book end, P67, toward Acts 1:1-14 (CROSS_BOOK metadata).** 24:50 is S1 (Ἐξήγαγεν δὲ αὐτοὺς ἔξω) after the closing saying of 24:49. No time phrase stands at 24:50 (MEASURED absence in the sliced opening). Whether the departure falls on the day of 24:1 is interpretive. Acts 1:3's forty days is metadata and never a reason for a Luke seam. SBLGNT's brackets at 24:51-52 are disclosed in the row. Expect medium_low.

**Where a synoptic parallel or the Acts overlap makes a Luke seam consequential** (metadata only; the Luke seam is decided on Luke's bytes):
- 4:30/4:31 and 4:15/4:16 (Mark 6:1-6);
- 6:16/6:17 and 6:49/7:1 (Matthew 5-7 and 7:28-8:5);
- 9:50/9:51 (the travel section has no Markan parallel at its onset);
- 18:14/18:15 (Mark 10:13);
- 19:44/19:45 (Mark 11:11-15 places the cleansing on the next day);
- 21:5 (Mark 13:1-3 sets the discourse on the Mount of Olives; Luke's frame is in the temple);
- 22:24-30 (Mark 10:42-45);
- 23:56/24:1 (Mark 16:1);
- 24:12 and 24:36-43 (John 20:3-10 and 20:19-20);
- 5:1-11 (John 21:1-11);
- 24:49/24:50 and 24:50-53 (Acts 1:4-12).
The same list is in `report.json` `synoptic_consequential_seams`.

**Open owner question (Lowell's; not decided here; recorded in `report.json` `owner_questions`).** How is a row graded when its seam or rival argument rests on words that SBLGNT encloses in square brackets (22:19b-20, 24:40, 24:51-52), encloses in a sign pair (22:43-44, 23:34a) or does not print (23:17; 24:36b's greeting; 24:3's τοῦ κυρίου Ἰησοῦ)? Options: (a) disclosure only, no cap; (b) cap such rows at medium_low; (c) the seam rests on wording both witnesses print, and RP-only wording is supplementary evidence only. Working answer until Lowell rules (INFERRED): (c), the practice §2 already follows at 6:1, 8:40 and 10:38. Rows in P59-P60, P62-P64 and P66-P67 record the question as open.

**For Fable at the campaign's end (OW-28; each with its working answer in the plan's `for_fable_end_review`).** F1 the parent rule; F2 the journey's end; F3 the 23:49/23:50 macro seam; F4 the device-onset working rule; F5 the 7:1 hinge; F6 the mid-verse onsets; F7 2:21; F8 the book end; F9 the third lens's rung; F10-F12 the long speech parents (P38, P45, P47); and the six device-inventory items.

## §8 Register and hygiene

(This section is copied verbatim into every writer brief.)

1. **Register.** A planning-and-evidence record for scholars and later agents: plain, exact, neutral. No devotional, polemical or adjudicating language. A doctrinal or confessional reading is named with the tradition that holds it, and never weighed.
2. **Tier words (OW-18; method record section 18).**
   - Every sentence in a row's evidence, warrant, rationale, rival or uncertainty field that states one of the following carries exactly one tier word, in upper case and in parentheses, directly after the claim: a count; the presence or absence of a mark; a witness reading; a device hit; a verse's wording; a cross-book or reception fact. The form is `(MEASURED)`, `(EXTRACTED)`, `(TRANSCRIBED)`, `(REPORTED)`, `(INFERRED)`, `(ASSUMED)` or `(UNAVAILABLE)`.
   - A negative claim is MEASURED only when the writer names the sweep that measured it; otherwise it is INFERRED.
   - A mark-layer claim read from `pmarks_Luke.json` is EXTRACTED; one the writer's own script counted is MEASURED.
   - A synoptic or Luke-Acts statement is ASSUMED or UNAVAILABLE (Matthew, Mark, John and Acts are not staged); a reception statement is REPORTED or INFERRED. None is ever boundary evidence.
   - A missing tier word in a required field is a defect, not a note. The form check proves that a tier word stands; it does not prove the word is true.
3. **Quotation.**
   - Greek is quoted from RP, sliced by script, never typed.
   - Where a row's argument rests on RP wording at a difference verse, and the quotation falls on or across an SBLGNT sign or is not contiguous in SBLGNT, the SBLGNT wording at that verse is quoted beside it as a disclosure.
   - Every sign verse inside the row's span is listed as a bare location.
   - English is quoted from the WEB.
   - Each quotation is short and carries its siglum: (RP), (SBLGNT) or (WEB).
   - A row re-checks every quotation against the witness bytes before return and reports the count checked.
4. **Unquoted runs.** Five or more consecutive witness words (ASSUMED threshold) standing unquoted in any prose field of a row, tag and gloss text included, are a defect. Words are compared as skeleton tokens: case-folded, accents and sigla stripped, punctuation removed. They are checked against the row's own span and every verse the field cites.
5. **Witness disclosures.**
   - A row holding 23:17 quotes RP and states that SBLGNT prints no such verse.
   - A row holding 22:19-20, 24:40 or 24:51-52 discloses SBLGNT's square brackets.
   - A row holding 22:43-44 discloses SBLGNT's sign pair across the verses.
   - A row holding 23:34 discloses the SBLGNT sign pair that encloses 34a: ⸂ before ὁ δὲ Ἰησοῦς and ⸃ after ποιοῦσιν.
   - No row cites 17:36, which no staged witness prints.
   - An SBLGNT sign or bracket is never boundary evidence, and its content is UNAVAILABLE.
6. **Numbering.**
   - Spans are written `C:V-C:V`, with an ASCII hyphen, on the WEB face.
   - No dual and no MT-face token is ever written.
   - No token of any witness names 17:36, and an `sbl:` token never names 23:17.
   - A verse count comes from `luke_lib`, never from a numeric extent: chapter 17 has 36 verses and ends at 37.
7. **Marks.**
   - The three mark types are never conflated.
   - Both paragraph layers mark a paragraph's first verse. The disclosure set is the front-seam mark, every interior mark and the end-seam mark, read in that direction.
   - At a chapter's first verse, write "RP layer silent at chapter openings".
   - WEB paragraphing, footnotes, capitals, punctuation, quotation marks and the poetry-layout line after 6:23 never drive or corroborate a boundary.
   - An RP pilcrow informs and never decides.
   - A mid-verse pilcrow (6:20, 6:21, 6:25, 9:43, 19:38) is disclosed in the row holding its verse.
8. **Seams.**
   - A row never straddles a parent seam.
   - A seam is argued from both faces.
   - The device-onset working rule (§2, rules 1-6) and the parent rule (§5, with its ties (a)-(g)) apply as written, and a row that departs from either says so and why. Every writer brief carries both verbatim beside this section, and names method record section 18 (item 2) and ledger entry E-65 (item 10) by exact path and line range, pinned by digest.
9. **Cross-book and reception.** A synoptic parallel, the Luke-Acts overlap, an unstaged witness, a version or a reading tradition is metadata, in prose only. It is never a reason for a seam, never a refs entry, and never counterevidence.
10. **No predecessor figure.** No count, span, device or ruling from another book is a Luke fact (E-65). A figure from another book is labelled as lineage.

## §9 Writer part plan

11 parts tile the 1150 WEB verses (MEASURED by `gen_strategy.py`; re-summed by the validator). Each part boundary is a parent seam, so no parent is split between writers. A part holding several parents carries the seams between them as internal parent seams: both faces of each such seam are in one reviewer's hands (Ezekiel's ruled invariant, 2026-09-08).

| id | span | verses | parents | internal parent seams (count) |
|---|---|---|---|---|
| W01 | 1:1-1:80 | 80 | P01-P05 | 4 |
| W02 | 2:1-4:13 | 103 | P06-P10 | 4 |
| W03 | 4:14-6:49 | 119 | P11-P18 | 7 |
| W04 | 7:1-8:56 | 106 | P19-P26 | 7 |
| W05 | 9:1-10:42 | 104 | P27-P34 | 7 |
| W06 | 11:1-13:9 | 122 | P35-P39 | 4 |
| W07 | 13:10-14:35 | 61 | P40-P44 | 4 |
| W08 | 15:1-18:30 | 129 | P45-P48 | 3 |
| W09 | 18:31-21:4 | 112 | P49-P56 | 7 |
| W10 | 21:5-22:71 | 105 | P57-P61 | 4 |
| W11 | 23:1-24:53 | 109 | P62-P67 | 5 |

Internal parent seams, disclosed per part:

- W01: internal parent seam 1:4/1:5; internal parent seam 1:25/1:26; internal parent seam 1:38/1:39; internal parent seam 1:56/1:57
- W02: internal parent seam 2:40/2:41; internal parent seam 2:52/3:1; internal parent seam 3:20/3:21; internal parent seam 3:38/4:1
- W03: internal parent seam 4:30/4:31; internal parent seam 4:44/5:1; internal parent seam 5:11/5:12; internal parent seam 5:16/5:17; internal parent seam 5:26/5:27; internal parent seam 5:39/6:1; internal parent seam 6:11/6:12
- W04: internal parent seam 7:10/7:11; internal parent seam 7:17/7:18; internal parent seam 7:35/7:36; internal parent seam 7:50/8:1; internal parent seam 8:18/8:19; internal parent seam 8:21/8:22; internal parent seam 8:39/8:40
- W05: internal parent seam 9:17/9:18; internal parent seam 9:27/9:28; internal parent seam 9:36/9:37; internal parent seam 9:50/9:51; internal parent seam 9:62/10:1; internal parent seam 10:24/10:25; internal parent seam 10:37/10:38
- W06: internal parent seam 11:13/11:14; internal parent seam 11:36/11:37; internal parent seam 11:54/12:1; internal parent seam 12:59/13:1
- W07: internal parent seam 13:21/13:22; internal parent seam 13:30/13:31; internal parent seam 13:35/14:1; internal parent seam 14:24/14:25
- W08: internal parent seam 17:10/17:11; internal parent seam 17:19/17:20; internal parent seam 18:14/18:15
- W09: internal parent seam 18:34/18:35; internal parent seam 18:43/19:1; internal parent seam 19:27/19:28; internal parent seam 19:48/20:1; internal parent seam 20:19/20:20; internal parent seam 20:26/20:27; internal parent seam 20:47/21:1
- W10: internal parent seam 21:38/22:1; internal parent seam 22:6/22:7; internal parent seam 22:38/22:39; internal parent seam 22:53/22:54
- W11: internal parent seam 23:25/23:26; internal parent seam 23:49/23:50; internal parent seam 24:12/24:13; internal parent seam 24:35/24:36; internal parent seam 24:49/24:50

**Why 11 parts, and how review depth is balanced (INFERRED).**
- Part sizes run from 61 to 129 verses, against a mean of 104.5.
- W06 (122) and W08 (129) run above the mean on purpose: each holds one of the two seams among §5's six weakest that a1 had placed on part boundaries, 12:59/13:1 and 18:14/18:15, as an internal parent seam, so one reviewer reads both faces and a writer may adopt the merging rival (a2, C2-D8).
- The other parts that carry the most flagged material are held near or below the mean: W01 and W02 (the canticles and the genealogy), W07 (the travel narrative's speech parents), W10 (the discourse and the supper) and W11 (the text-critical cluster in chapters 23-24).
- W07 (61) is the smallest part, because its neighbours' long speech parents (P38 in W06, P45 in W08) cannot be split and each neighbour also holds a weak seam.
- W09 (112) is the fourth largest part, after W08 (129), W06 (122) and W03 (119). It carries the least flagged material: 19:11-27 lies inside the travel-narrative target and is the only flagged region in it.
- Every flagged region lies inside a single part, with two exceptions. Target 2 (1:5-2:52) is split at the parent seam 1:80/2:1, between the John panel and the Jesus panel, so the final checker reads it whole for the diptych. Target 5 (9:51-19:27) runs across W05 to W09 by its size.

## §10 Self-checks

**How a reviewer tests this record against the bytes:**
1. Run `_validate_strategy_luke.py` (tiling, spans, straddle disclosures, tokens, sections, lens, coverage).
2. Re-slice every opening-words cell and every quotation from the pinned witnesses; each must collate at the 'byte' level. The count at build was 135.
3. Re-derive the device counts in §2 from `luke_device_inventory.json`.
4. Re-run the independence check in §4.
5. For each parent seam in §5, read the last verse before it and its first verse in RP, and confirm the stated class and closure.
6. Confirm the measured statements in §3 and §4 at the named verses.
7. Confirm the numbers audit in `report.json`: no number is unsourced.

**Conventions to install as checks before the writers run (method record section 5; rule 12 of the brief).** Whether each check exists yet is not settled here; each line says what it must test:
- **K1 device onset.** For each row whose first verse is in `cal_no_onset.verses_web`, the onset warrant names an S1, S2 or S3 signal or a tie, and not the device word alone. Fails on a row whose only onset evidence is a family word.
- **K2 notice closure.** Each GROWTH_NOTICE verse (1:80, 2:40, 2:52) is the last verse of its row. A narrated JOURNEY notice (9:51, 9:53, 13:22, 17:11, 19:28) is never the last verse of a row unless the row is that notice alone.
- **K3 discourse frame.** The speech-introduction verse and the first verse of its speech stand in one row: 6:20 with itself (frame inside the verse), 21:5 with 21:6, 22:14 with 22:15.
- **K4 canticle frame.** These pairs share a row: (1:67, 1:68), (2:13, 2:14), (2:28, 2:29). No canticle (1:46-55, 1:68-79, 2:14, 2:29-32) is split across rows.
- **K5 quotation extent.** No row seam falls inside 3:4-6 or 4:17-19. The reading clause in 4:17 stands with the quotation.
- **K6 speech clusters.** Inside P38, P45 and P47, every row onset is either one of the listed speech-introduction verses (§6) or carries a named form signal. The check lists the second kind for the reviewers.
- **K7 witness disclosure.**
  - Rows spanning 22:19-20, 24:40 or 24:51-52 contain the string "square bracket".
  - Rows spanning 22:43-44 contain "sign pair".
  - A row spanning 23:17 quotes RP 23:17 and states the SBLGNT absence.
  - No token names 17:36, and no `sbl:` token names 23:17.
  - Every SBLGNT sign verse in a row's span is listed.
  - Every RP quotation at a difference verse that touches a sign carries the SBLGNT disclosure (method record section 7, rule 3, duties a and b).
- **K8 book end.** The row holding 24:50-53 names Acts 1:1-14 only as metadata (CROSS_BOOK) and gives it no role in its seam reasons.
- **K9 tier form.** Every required sentence (§8 item 2) carries exactly one tier word in the allowed form.
- **K10 unquoted runs.** The §8 item 4 predicate, with a must-fail fixture for each clause.
- **K11 mark disclosure.** Each row lists its front-seam, interior and end-seam marks for each layer, with the direction of §4. A chapter-opening front seam uses the silent-layer phrase.

**The record's [pre-writer] obligations, as far as this lane's reading ranges reach (generated by `gen_strategy.py` from the marked list items in method record lines 157-352, 562-689 and 690-997).** Lines 1-156 and 353-561 were outside this lane's use line, so this table may be incomplete. The orchestrator's generated list governs.

| method line | obligation (first words) | where this strategy meets it |
|---|---|---|
| line 230 | 1. [pre-writer] Before the writer brief is built, the strategy gives the convention as the pattern the tool us | §10 K1-K11 (each convention given as a pattern with the check it needs) and §8 |
| line 231 | 2. [pre-writer] For the tier layer (section 18) the strategy fixes, before any row is written: which fields mu | §8 item 2 (fields, the one annotation form, the tier of negative and mark-layer claims, missing tier = defect); no language zone in Luke |
| line 232 | 3. [pre-writer] The same holds for placeholder strings, and for reference notation in a numbering zone (sectio | §8 item 6 and §3 (offset-zero refs; 17:36 and 23:17 token rules); no placeholder strings are defined in this strategy |
| line 233 | 4. [pre-writer] Check the conventions against each other before the writers run. In Daniel one rule asked for  | §10 (K-list read against §8 together; the tier form and the unquoted-run predicate do not conflict: quotations carry sigla, not file names) |
| line 234 | 5. [pre-writer] A convention introduced or changed by ruling after the writers have run is applied to every ro | applies after the writers run; §10 asks the close record to list any row left in an earlier form |
| line 316 | 3. [pre-writer] There are two duties and two checks. (a) Every sign verse inside a row's span is listed in the | §8 items 3 and 5, §10 K7 (duties a and b; fields read: every prose field of the row, none left out) |

## §11 Lens record (OW-19)

- **Count: 3.** The two floor lanes are blind, non-author and decorrelated by method and read order (rung 1). The third lens is **CROSS_BOOK**.
- **Reason.** HARD track with three severe axes (connections, ecclesial_contestedness, translation_difficulty; EXTRACTED). Two blind lanes are the floor (OW-19). Every lane runs on claude-opus-5-5 (OW-25), so model-family decorrelation is unavailable and a third lane counts only by a different evidence base. CROSS_BOOK is the one decorrelating kind whose evidence base could be pinned from bytes (the RP texts of the synoptic parallels, of Acts 1:1-14 and of John 20-21) if the campaign stages them; whether it does is UNAVAILABLE here (not probed, E-19); RECEPTION_TRADITION and ORIGINAL_LANGUAGE_OR_VERSIONAL would need an apparatus, versions or reception sources that are not staged (OW-35), so such a lane would argue from memory (rung 1 at best). The third lane reads every row (not targeted, so no selection leak); if the parallel witnesses are not pinned to it before the review wave, its verdicts are recorded as one correlated voice with the floor lanes and the book's independent count stays 2.
- **What the third lens reads.** Each row against the pinned parallel witness bytes, for whether a Luke seam was moved to match a parallel (forbidden), and whether the row's CROSS_BOOK metadata is stated as metadata. It never votes a seam by majority with the floor lanes: a 2-1 split among same-model lanes is not a majority verdict (method record section 19).
- **Recorded beside the result:** whether the round read first-draft or repaired rows, and what counted as agreement.

## Provenance and limits

- Every count above comes from one of: the inventory; a Phase 0 record; or this lane's scripts (`s02_facts.py`, `s04_seams.py`, `s05_detail.py`, `s06_more.py`, `gen_strategy.py`), which read the pinned files read-only. Every such count is tiered at its sentence or table header.
- The hardness entry's claims are REPORTED unless measured here. Its 1:46 reading, its "LXX-only" note on 3:36, and its statements about unstaged witnesses stay REPORTED.
- The parent rule, the classes, the ties and every rival are INFERRED. Nothing in this record decides a row.
- This lane read no other lane's output. It ran no listing and no glob.
- John's strategy was a model of form only. Romans is the lineage of the ported validator and tools, never of a Luke fact.
- Matthew, Mark and Acts were not read. Every parallel named here is metadata from general knowledge, unpinned: ASSUMED, and UNAVAILABLE as bytes (Matthew, Mark, John and Acts are not staged). Where the hardness entry names the same parallel, that entry is REPORTED.
- The method record was read only in its use-line ranges.
