# Acts' rules for witnesses, unit types and size

Copied by script from the book's strategy, sections 3 and 6. Lines that name a verse of the text you are given are left out. Two source notes that name the step and the model that wrote a rule are left out too, each marked [source note left out]: each said that its rule is a working answer, not a ruling.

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

**Verse-division shifts.** Definition [source note left out]: an adjacent pair is two verses consecutive in RP's verse order that RP and SBLGNT both print, and it is a verse-division shift when, after the skeleton words of the pair are aligned between the two witnesses, at least two aligned identical words stand on opposite sides of the verse boundary. Under that definition the two Greek witnesses divide seven adjacent pairs differently (MEASURED by measure_a2_acts.py, lane A2): four exactly, the moved words being the whole tail of one witness's verse and the whole head of the other's next verse (2:10/2:11, 2:47/3:1, 3:19/3:20 and 5:39/5:40), and three after alignment, with a variant inside the moved run (13:32/13:33, 13:38/13:39 and 24:18/24:19). 25:7/25:8 does not meet the definition, because no aligned word crosses its boundary: it is a boundary-adjacent word-order variant, kept in the table and labelled outside the count. Pairs with one crossing word (17:32/17:33 and 27:41/27:42) fall below the definition. Lane S's count of eight (s05_shifts.py) included 25:7/25:8. The offset map records none of these (phase0_defects):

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


## §6 unit_type vocabulary and granularity

**Vocabulary:**
- **For rows:** prologue; narrative_episode; speech_with_frame; retold_account (a speech row that retells an event told elsewhere in the book); community_summary; growth_notice; travel_notice; miracle_account; vision_account; hearing_scene; prayer; letter; catalogue (the lists at 1:13, 2:9-11 and 20:4); voyage_narrative.
- **Combined types:** a row takes one type, and a secondary type only where both run the whole row (for example hearing_scene with speech_with_frame at 24:1-21).

**Granularity:**
- **Target size:** a row is a scene or a speech section of about 4 to 9 verses.
- **Speeches:**
  - A speech shorter than about 9 verses, together with its introduction, is one row.
  - Working default [source note left out]: the reaction or interruption opens the next row in the same parent. Rival, weighed by the row from both sides: the reaction or interruption verse closes the speech row, as the audience-reaction close the hardness entry names (2:37-41, 7:54-60, 13:42-52, 17:32-34; REPORTED). A writer may depart from the default with stated evidence, and no row seam falls inside a verse. Exception: 19:40 and 19:41 always share one row, because SBLGNT prints 19:41's words at the end of its own 19:40, so a row seam between them would fall inside an SBLGNT verse.
- **Retold accounts:** a retelling is cut like any speech and never shares a row with the account it retells.
- **Voyages:** the voyage narrative (27:1-28:16) is cut at its stage and time notices.
- **Single-verse rows:** none is expected. A notice stands as a row only where both of its sides argue for that.

**Over-split risk.** Acts is long narrative with frequent small transitions: 63 NARRATIVE_TRANSITION verses (EXTRACTED) and 270 WEB paragraph starts. A writer who cuts at every transition, or at every WEB paragraph, produces fragments that separate actions from their outcomes. The test: a row seam needs a frame change argued from both sides, exactly as a parent seam does. A transition device inside a running scene (for example the time notices inside 27:1-44) is texture unless the scene's cast, place or action changes there.

**Under-split risk.** The long parents are P03, P04, P08, P13, P34, P37, P38 and P39. Each of them is a set of rows, never one row.
