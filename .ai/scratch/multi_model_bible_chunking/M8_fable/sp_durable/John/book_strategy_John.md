# John book strategy (Phase 0, lane S, attempt john_strategy_a1)

Face: WEB. Witnesses: RP primary, SBLGNT secondary, WEB the English face. Model claude-opus-5-5, grader_role controlling agent, grader_fallback (OW-25). Evidence tiers follow OW-18: MEASURED (computed here by script from pinned files), EXTRACTED (read from a staged inventory), INFERRED (my reasoning on those), ASSUMED. Every Greek or English quotation below is sliced by script from the pinned witness files; none is typed.

Version a2 (orchestrator reconcile, 2026-11-04): a1 corrected by the 14 exact corrections of blind checks C1 and C2 and by the orchestrator's working answers on their six judgement items (claude-opus-5-5, grader_fallback, OW-25; no Fable call, OW-30), recorded in a2_reconciliation.json. Lane S wrote a1; the text a2 adds is the orchestrator's. Every quotation line and opening-words cell was re-checked against the witness bytes by the a2 script.

## §1 Objective and shape

Objective: a parent spine for John that writers can row without straddling a parent seam, with every seam driven by the text's own signals and every witness difference disclosed, never decided, by the strategy.

Shapes tested (INFERRED from the EXTRACTED device lists and the MEASURED sweeps in s04_out.json; recorded in report.json tested_shapes):

- Two-book shape (1:1-12:50 and 13:1-21:25, prologue and epilogue framing). ADOPTED as the macro frame. The 13:1 FESTIVAL onset with the hour clause, the 12:37-12:50 summary-and-proclamation close, and the CLOSING_STATEMENT pairs at 20:30-31 and 21:24-25 are all text signals. The parts in §9 sit inside this frame: no part crosses 12:50/13:1. Evidence against, recorded: 12:23 already announces the hour before 13:1; chapters 11-12 are transitional (11:47-53 sets the plot); 20:30-31 speaks of the signs of the whole book, not of 13-20 alone. None of these moves a seam.
- Festival shape (Passover, an unnamed feast, Tabernacles, Dedication, Passover). Tested and REJECTED as the seam source: the FESTIVAL family drives only the onsets at 2:13, 5:1, 7:1-7:2, 10:22, 11:55 and 13:1, and it leaves 1:19, 4:1, 9:1, 11:1, 13:31, 15:1 and 18:1 without a driver. It is kept as onset evidence at those six heads.
- Geographical shape (Galilee, Judea, Jerusalem, Samaria). Tested and REJECTED as the seam source: the place stems (galilai- 16 verses, ierosolym- 13, samar- 7; MEASURED) mark 2:13, 4:1-4:4, 4:43, 5:1, 6:1 and 7:1. They do not separate the scenes of the long Jerusalem run from 7:14 to 12:50 (ierosolym- falls there only at 7:25, 10:22, 11:18, 11:55 and 12:12, mostly inside scenes), and they are absent from 13:1-17:26. They are kept as corroboration.
- Sign-and-discourse shape (a sign followed by an interpreting discourse). Tested: only two signs are numbered in the text (SIGN_COUNT at 2:11 and 4:54; EXTRACTED), so the pairing is an interpretive grouping, not a text signal. It survives as a description of parts W3 (5:1-6:71) and W5 (9:1-10:42), never as a seam source.

Result: 41 parents, 9 parts, tiling 879 WEB verses (MEASURED by the generator and re-summed by the validator).

## §2 Device matrix

All counts are EXTRACTED from john_device_inventory.json (RP verse lists). Roles are the inventory's family_role labels, which go to Fable unchanged.

| family | role | RP verses | use in this strategy |
|---|---|---|---|
| TRANSITION | onset_candidate | 2:12 3:22 5:1 5:14 6:1 7:1 11:7 11:11 13:7 19:28 19:38 21:1 | tier-1 skeleton: parent onset when narrator-framed at the head of a verse |
| FESTIVAL | onset_candidate | 2:13 5:1 6:4 7:2 10:22 11:55 12:1 13:1 | tier-1 skeleton at a scene head; see the calendar-onset decision below |
| DAY_SEQUENCE | onset_candidate | 1:29 1:35 1:43 2:1 6:22 12:12 | tier-1 skeleton: parent or row onset |
| DOUBLE_AMEN | onset_candidate | 1:51 3:3 3:5 3:11 5:19 5:24 5:25 6:26 6:32 6:47 6:53 8:34 8:51 8:58 10:1 10:7 12:24 13:16 13:20 13:21 13:38 14:12 16:20 16:23 21:18 | row-onset candidate inside speech; drives a parent only at 5:19 |
| PLACE_CLOSING | closing_candidate | 1:28 6:59 8:20 | closes the unit it ends (1:28, 6:59, 8:20) |
| SPEECH_CLOSING | closing_candidate | 9:6 11:43 12:36 13:21 14:25 15:11 16:1 16:4 16:6 16:33 17:1 18:1 | closes a speech row; drives the 12:36/12:37, 16:33/17:1 and 17:26/18:1 seams |
| CLOSING_STATEMENT | closing_candidate | 20:30 20:31 21:24 21:25 | disclosure object: the two endings stay whole rows |
| EGO_EIMI_PREDICATE | evidence | 6:35 6:41 6:48 6:51 8:12 10:7 10:9 10:11 10:14 11:25 14:6 15:1 15:5 | texture signal; corroborates 8:12 and 15:1 |
| EGO_EIMI_ABSOLUTE | evidence | 4:26 6:20 8:24 8:28 8:58 9:9 13:19 18:5 18:6 18:8 | texture only; rests on edition punctuation (Fable item) |
| FULFILMENT | evidence | 12:38 13:18 15:25 17:12 18:9 18:32 19:24 19:28 19:36 | texture; a fulfilment clause never opens a row on its own |
| BELOVED_DISCIPLE | evidence | 13:23 19:26 20:2 21:7 21:20 | texture; recorded per row as a character note |

Calendar-onset decision (INFERRED rule, restated at a2 from the text's practice after check C2 D1; verse lists EXTRACTED from pascha_any, heorte_any and FESTIVAL, with 19:31 and 19:42 added from a sweep of the RP witness for the Preparation stem, MEASURED at a2): A calendar mention (Passover, a feast, the Dedication, the feast's middle or last day, the Preparation) opens a parent only as the narrator's time-setting clause at the head of a new scene; the onset driver named in §5 is that clause or a text signal beside it, and the calendar word alone never decides. A calendar mention inside speech, or one that only dates or explains an action inside a running scene, opens no parent; it may open a row only with its own independent text signal. 12:1 dates the arrival at Bethany inside the Passover frame that 11:55 opens, so it opens no parent; the rival seam 11:57/12:1 is recorded (C, §7).
Calendar verses that open no parent under this rule: 2:23 4:45 6:4 7:2 7:8 7:10 7:11 11:56 12:1 13:29 18:39 19:14 19:42. Calendar verses that coincide with a parent onset (the driver is the signal named in §5, not the calendar word alone): 2:13 5:1 7:14 7:37 10:22 11:55 12:12 12:20 13:1 18:28 19:31. Each calendar verse is listed once.

Tier-1 skeleton: TRANSITION, FESTIVAL and DAY_SEQUENCE at a verse head, plus closing formulas on the preceding side. Rulings: an RP pilcrow informs and never decides; WEB paragraphing, footnotes, capitals and quotation marks never drive or corroborate; an SBLGNT sign marks a variant site only. Texture signals (ego eimi, fulfilment, the hour, beloved disciple) never open a parent. Disclosure objects: the two CLOSING_STATEMENT pairs, the PA (7:53-8:11) and 5:4.

Device-inventory review items disposed in §2 (for Fable; the plan's device_review_items, copied by script at a2):

- absolute ἐγώ εἰμι rests on edition punctuation: Texture only; absolute ego eimi never opens a parent or a row; carried to Fable unchanged.
- witness disagreements on a hit: None of the wording-caused disagreements drives a parent seam on its RP-only wording: 5:1 and 13:1 rest on shared formulas; 19:38 and 21:25 are row-internal; 1:20 is inside P02. Disclosed.
- hits inside the PA (7:53-8:11): No hits inside the PA; P17's seams rest on the departure clause and the palin resumption, the brackets disclosure only.
- G5: the WEB \nb at 8:1: WEB formatting, excluded from every decision; logged in phase0_defects (G5).
- claim-arm candidate: No claim-arm ruling in this strategy; carried to Fable unchanged.
- family membership and role labels: Roles adopted as given for onset/closing evidence only; membership confirmation goes to Fable.

## §3 Numbering and witnesses

Numbering is offset zero but not identity (EXTRACTED from web_greek_offset_map.json and the pmarks numbering note): WEB = RP in all 879 verses; SBLGNT is at offset zero in each of the 878 verses it prints and prints no 5:4. There are 12 zones: 5:4 is absent_in_sbl, and 11 are rp_alternate_file_differs (7:53, 8:1-7, 8:9-11; 8:8 has no zone). No dual applies; no plan entry carries one.

1:18, MEASURED by slicing both witnesses (a witness difference, disclosed and not decided):

- RP: Θεὸν οὐδεὶς ἑώρακεν πώποτε· ὁ μονογενὴς υἱός, ὁ ὢν εἰς τὸν κόλπον τοῦ πατρός, ἐκεῖνος ἐξηγήσατο.
- SBLGNT: θεὸν οὐδεὶς ἑώρακεν πώποτε· ⸂μονογενὴς θεὸς⸃ ὁ ὢν εἰς τὸν κόλπον τοῦ πατρὸς ἐκεῖνος ἐξηγήσατο.
- WEB: No one has seen God at any time. The only born[fn] Son,[fn] who is in the bosom of the Father, has declared him.

RP reads the noun for son with the article; SBLGNT reads the noun for God without it, inside a variant sign. A row containing 1:18 quotes RP and discloses the SBLGNT reading. The strategy rules on neither.

Attribution lines, copied verbatim into every writer brief:

- Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation
- World English Bible (WEB); its attribution terms travel with any quotation

## §4 Marker policy and cross-tradition scope

Three mark types, never conflated: (1) an RP pilcrow is edition paragraphing, which informs and never decides; (2) WEB paragraph markers, footnotes and quotation marks are translation formatting, which never drives or corroborates; (3) an SBLGNT sign marks a variant site only. EXTRACTED tallies (pmarks_John.json tally and lists): 72 RP pilcrow starts plus 3 mid-verse; 319 WEB starts, of which 54 coincide with an RP pilcrow, 18 are RP-only and 265 WEB-only; WEB mid-verse markers 53 entries over 46 distinct verses; SBLGNT sign verses 509; RP/SBLGNT differing verses 503; WEB footnote verses 44.

What each staged witness does at 5:3b-4, MEASURED:

- RP 5:3: Ἐν ταύταις κατέκειτο πλῆθος πολὺ τῶν ἀσθενούντων, τυφλῶν, χωλῶν, ξηρῶν, ἐκδεχομένων τὴν τοῦ ὕδατος κίνησιν.
- RP 5:4: Ἄγγελος γὰρ κατὰ καιρὸν κατέβαινεν ἐν τῇ κολυμβήθρᾳ, καὶ ἐτάρασσεν τὸ ὕδωρ· ὁ οὖν πρῶτος ἐμβὰς μετὰ τὴν ταραχὴν τοῦ ὕδατος, ὑγιὴς ἐγίνετο, ᾧ δήποτε κατείχετο νοσήματι.
- SBLGNT 5:3: ἐν ταύταις κατέκειτο ⸀πλῆθος τῶν ἀσθενούντων, τυφλῶν, χωλῶν, ⸀ξηρῶν. SBLGNT prints no 5:4.
- WEB prints both 5:3b and 5:4; WEB footnote at 5:4: yes; at 5:3: no.

What each staged witness does at 7:53-8:11, MEASURED: RP prints the PA in its running text. SBLGNT prints it between a double bracket opening at the head of 7:53 and closing at the end of 8:11:

- RP 7:53: Καὶ ἐπορεύθη ἕκαστος εἰς τὸν οἶκον αὐτοῦ· | SBLGNT: ⟦καὶ ἐπορεύθη ἕκαστος εἰς τὸν οἶκον αὐτοῦ·
- RP 8:11: Ἡ δὲ εἶπεν, Οὐδείς, κύριε. Εἶπεν δὲ ὁ Ἰησοῦς, Οὐδὲ ἐγώ σε κρίνω· πορεύου καὶ μηκέτι ἁμάρτανε. | SBLGNT: ἡ δὲ εἶπεν· Οὐδείς, κύριε. εἶπεν δὲ ὁ Ἰησοῦς· Οὐδὲ ἐγώ σε κρίνω· πορεύου καὶ μηκέτι ἁμάρτανε.⟧
- WEB prints the PA; WEB footnote verses inside 7:52-8:12: 8:11.

Cross-tradition scope: the PA's other placements, RP's PA.csv wording, the SBLGNT apparatus, the versions, displacement and transposition theories, and reception history are metadata in prose only. None of them is staged as a witness here, and none drives or corroborates a seam. The double brackets are not counted as sign sites by the inventory (gap G1); they are disclosed, not used.

## §5 Parent table

WEB opening words and the RP words on both sides of each seam are sliced by script (s06_build.py). The seam evidence names text signals; the RP pilcrow notes inside it are informative only and never decide.

| id | span | verses | WEB opening words | RP before the seam | RP after the seam | seam evidence |
|---|---|---|---|---|---|---|
| P01 | 1:1-1:18 | 18 | In the beginning was the Word, and the | - | Ἐν ἀρχῇ ἦν ὁ λόγος, καὶ | book start |
| P02 | 1:19-1:34 | 16 | This is John’s testimony, when the Jews sent | κόλπον τοῦ πατρός, ἐκεῖνος ἐξηγήσατο. | Καὶ αὕτη ἐστὶν ἡ μαρτυρία τοῦ | narrative onset after the prologue's hymn; RP pilcrow |
| P03 | 1:35-1:51 | 17 | Again, the next day, John was standing with | ἐστιν ὁ υἱὸς τοῦ θεοῦ. | Τῇ ἐπαύριον πάλιν εἱστήκει ὁ Ἰωάννης, | DAY_SEQUENCE onset (next-day clause); RP pilcrow |
| P04 | 2:1-2:12 | 12 | The third day, there was a wedding in | ἐπὶ τὸν υἱὸν τοῦ ἀνθρώπου. | Καὶ τῇ ἡμέρᾳ τῇ τρίτῃ γάμος | DAY_SEQUENCE onset (third-day clause); no pilcrow |
| P05 | 2:13-3:21 | 34 | The Passover of the Jews was at hand, | ἐκεῖ ἔμειναν οὐ πολλὰς ἡμέρας. | Καὶ ἐγγὺς ἦν τὸ Πάσχα τῶν | FESTIVAL onset (Passover near) with a place change to Jerusalem; 2:12 closes with a stay clause (TRANSITION + emein); RP pilcrow |
| P06 | 3:22-3:36 | 15 | After these things, Jesus came with his disciples | ὅτι ἐν θεῷ ἐστιν εἰργασμένα. | Μετὰ ταῦτα ἦλθεν ὁ Ἰησοῦς καὶ | TRANSITION onset (meta tauta) with a place change to Judea; RP pilcrow |
| P07 | 4:1-4:42 | 42 | Therefore when the Lord knew that the Pharisees | τοῦ θεοῦ μένει ἐπ’ αὐτόν. | Ὡς οὖν ἔγνω ὁ κύριος ὅτι | no formula; departure from Judea and a place change (Galilee 4:3, Samaria 4:4); grade B |
| P08 | 4:43-4:54 | 12 | After the two days he went out from | σωτὴρ τοῦ κόσμου, ὁ χριστός. | Μετὰ δὲ τὰς δύο ἡμέρας ἐξῆλθεν | time clause (after the two days) and a place change to Galilee; RP pilcrow |
| P09 | 5:1-5:18 | 18 | After these things, there was a feast of | τῆς Ἰουδαίας εἰς τὴν Γαλιλαίαν. | Μετὰ ταῦτα ἦν ἡ ἑορτὴ τῶν | TRANSITION and FESTIVAL onset with a place change to Jerusalem; no pilcrow |
| P10 | 5:19-5:47 | 29 | Jesus therefore answered them, “Most certainly, I tell | ἴσον ἑαυτὸν ποιῶν τῷ θεῷ. | Ἀπεκρίνατο οὖν ὁ Ἰησοῦς καὶ εἶπεν | DOUBLE_AMEN onset after the narrator's summary at 5:18; RP pilcrow |
| P11 | 6:1-6:21 | 21 | After these things, Jesus went away to the | πῶς τοῖς ἐμοῖς ῥήμασιν πιστεύσετε; | Μετὰ ταῦτα ἀπῆλθεν ὁ Ἰησοῦς πέραν | TRANSITION onset; Passover note at 6:4 inside the scene; no pilcrow |
| P12 | 6:22-6:59 | 38 | On the next day, the multitude that stood | τῆς γῆς εἰς ἣν ὑπῆγον. | Τῇ ἐπαύριον ὁ ὄχλος ὁ ἑστηκὼς | DAY_SEQUENCE onset (next-day clause); RP pilcrow |
| P13 | 6:60-6:71 | 12 | Therefore many of his disciples, when they heard | ἐν συναγωγῇ διδάσκων ἐν Καπερναούμ. | Πολλοὶ οὖν ἀκούσαντες ἐκ τῶν μαθητῶν | 6:59 is a PLACE_CLOSING (these things he said in the synagogue at Capernaum); RP pilcrow |
| P14 | 7:1-7:13 | 13 | After these things, Jesus was walking in Galilee, | εἷς ὢν ἐκ τῶν δώδεκα. | Καὶ περιεπάτει ὁ Ἰησοῦς μετὰ ταῦτα | TRANSITION onset; FESTIVAL at 7:2; no pilcrow |
| P15 | 7:14-7:36 | 23 | But when it was now the middle of | διὰ τὸν φόβον τῶν Ἰουδαίων. | Ἤδη δὲ τῆς ἑορτῆς μεσούσης, ἀνέβη | time clause (the feast at its middle); RP pilcrow |
| P16 | 7:37-7:52 | 16 | Now on the last and greatest day of | ἐγώ, ὑμεῖς οὐ δύνασθε ἐλθεῖν; | Ἐν δὲ τῇ ἐσχάτῃ ἡμέρᾳ τῇ | time clause (the last, great day of the feast); RP pilcrow |
| P17 | 7:53-8:11 | 12 | Everyone went to his own house, | ἐκ τῆς Γαλιλαίας οὐκ ἐγήγερται. | Καὶ ἐπορεύθη ἕκαστος εἰς τὸν οἶκον | departure clause (each to his own house); SBLGNT opens a double bracket here (disclosure only, never a driver); no pilcrow |
| P18 | 8:12-8:20 | 9 | Again, therefore, Jesus spoke to them, saying, “I | κρίνω· πορεύου καὶ μηκέτι ἁμάρτανε. | Πάλιν οὖν αὐτοῖς ὁ Ἰησοῦς ἐλάλησεν | resumption adverb (palin) with an EGO_EIMI_PREDICATE saying; 8:11 closes the PA (SBLGNT closing bracket, disclosure only); RP pilcrow |
| P19 | 8:21-8:30 | 10 | Jesus said therefore again to them, “I am | οὔπω ἐληλύθει ἡ ὥρα αὐτοῦ. | Εἶπεν οὖν πάλιν αὐτοῖς ὁ Ἰησοῦς, | resumption adverb (palin); 8:20 is a PLACE_CLOSING; RP pilcrow |
| P20 | 8:31-8:59 | 29 | Jesus therefore said to those Jews who had | λαλοῦντος πολλοὶ ἐπίστευσαν εἰς αὐτόν. | Ἔλεγεν οὖν ὁ Ἰησοῦς πρὸς τοὺς | address shift to those who had believed; RP pilcrow; grade B |
| P21 | 9:1-10:21 | 62 | As he passed by, he saw a man | μέσου αὐτῶν· καὶ παρῆγεν οὕτως. | Καὶ παράγων εἶδεν ἄνθρωπον τυφλὸν ἐκ | 8:59 closes with a departure from the temple; new scene by the way; no pilcrow |
| P22 | 10:22-10:42 | 21 | It was the Feast of the Dedication | δαιμόνιον δύναται τυφλῶν ὀφθαλμοὺς ἀνοίγειν; | Ἐγένετο δὲ τὰ Ἐγκαίνια ἐν Ἱεροσολύμοις, | FESTIVAL onset (Dedication) with a season clause (winter); RP pilcrow |
| P23 | 11:1-11:16 | 16 | Now a certain man was sick, Lazarus from | ἐπίστευσαν πολλοὶ ἐκεῖ εἰς αὐτόν. | Ἦν δέ τις ἀσθενῶν Λάζαρος ἀπὸ | new character introduced after the stay clause at 10:40-42; no pilcrow |
| P24 | 11:17-11:44 | 28 | So when Jesus came, he found that he | ἡμεῖς, ἵνα ἀποθάνωμεν μετ’ αὐτοῦ. | Ἐλθὼν οὖν ὁ Ἰησοῦς εὗρεν αὐτὸν | arrival clause at Bethany; RP pilcrow |
| P25 | 11:45-11:54 | 10 | Therefore many of the Jews who came to | Λύσατε αὐτόν, καὶ ἄφετε ὑπάγειν. | Πολλοὶ οὖν ἐκ τῶν Ἰουδαίων, οἱ | reaction clause; RP pilcrow |
| P26 | 11:55-12:11 | 14 | Now the Passover of the Jews was at | διέτριβεν μετὰ τῶν μαθητῶν αὐτοῦ. | Ἦν δὲ ἐγγὺς τὸ Πάσχα τῶν | FESTIVAL onset (Passover near); 11:54 closes with a withdrawal and stay (dietribe); no pilcrow |
| P27 | 12:12-12:19 | 8 | On the next day a great multitude had | καὶ ἐπίστευον εἰς τὸν Ἰησοῦν. | Τῇ ἐπαύριον ὄχλος πολὺς ὁ ἐλθὼν | DAY_SEQUENCE onset (next-day clause); RP pilcrow |
| P28 | 12:20-12:36 | 17 | Now there were certain Greeks among those who | ὁ κόσμος ὀπίσω αὐτοῦ ἀπῆλθεν. | Ἦσαν δέ τινες Ἕλληνες ἐκ τῶν | new characters (Greeks at the feast); RP pilcrow |
| P29 | 12:37-12:50 | 14 | But though he had done so many signs | καὶ ἀπελθὼν ἐκρύβη ἀπ’ αὐτῶν. | Τοσαῦτα δὲ αὐτοῦ σημεῖα πεποιηκότος ἔμπροσθεν | 12:36b is a SPEECH_CLOSING with a departure (RP mid-verse pilcrow inside 12:36); narrator summary opens; no pilcrow at the verse head |
| P30 | 13:1-13:30 | 30 | Now before the feast of the Passover, Jesus, | μοι ὁ πατήρ, οὕτως λαλῶ. | Πρὸ δὲ τῆς ἑορτῆς τοῦ Πάσχα, | FESTIVAL onset with the hour clause; no pilcrow |
| P31 | 13:31-14:31 | 39 | When he had gone out, Jesus said, “Now | εὐθέως ἐξῆλθεν· ἦν δὲ νύξ. | Ὅτε ἐξῆλθεν, λέγει ὁ Ἰησοῦς, Νῦν | 13:30 closes with a departure and a night clause; RP pilcrow |
| P32 | 15:1-16:33 | 60 | “I am the true vine, and my Father | οὕτως ποιῶ. Ἐγείρεσθε, ἄγωμεν ἐντεῦθεν. | Ἐγώ εἰμι ἡ ἄμπελος ἡ ἀληθινή, | 14:31 ends with a command to rise and go (aporia); the EGO_EIMI_PREDICATE saying at 15:1 is texture and corroborates only (§2); no pilcrow; grade B |
| P33 | 17:1-17:26 | 26 | Jesus said these things, then lifting up his | θαρσεῖτε, ἐγὼ νενίκηκα τὸν κόσμον. | Ταῦτα ἐλάλησεν ὁ Ἰησοῦς, καὶ ἐπῆρεν | SPEECH_CLOSING (these things Jesus spoke) with the hour clause; no pilcrow |
| P34 | 18:1-18:27 | 27 | When Jesus had spoken these words, he went | αὐτοῖς ᾖ, κἀγὼ ἐν αὐτοῖς. | Ταῦτα εἰπὼν ὁ Ἰησοῦς ἐξῆλθεν σὺν | SPEECH_CLOSING with a departure across the Kidron; no pilcrow |
| P35 | 18:28-19:16 | 29 | They led Jesus therefore from Caiaphas into the | Πέτρος, καὶ εὐθέως ἀλέκτωρ ἐφώνησεν. | Ἄγουσιν οὖν τὸν Ἰησοῦν ἀπὸ τοῦ | time clause (early) with the Passover note and a place change to the praetorium; RP pilcrow |
| P36 | 19:17-19:30 | 14 | He went out, bearing his cross, to the | δὲ τὸν Ἰησοῦν καὶ ἤγαγον· | καὶ βαστάζων τὸν σταυρὸν αὐτοῦ ἐξῆλθεν | 19:16a closes with the handing over; RP mid-verse pilcrow inside 19:16 informs only; no pilcrow at the verse head; grade B |
| P37 | 19:31-19:42 | 12 | Therefore the Jews, because it was the Preparation | τὴν κεφαλήν, παρέδωκεν τὸ πνεῦμα. | Οἱ οὖν Ἰουδαῖοι, ἵνα μὴ μείνῃ | Preparation-day clause; RP pilcrow |
| P38 | 20:1-20:18 | 18 | Now on the first day of the week, | τὸ μνημεῖον, ἔθηκαν τὸν Ἰησοῦν. | Τῇ δὲ μιᾷ τῶν σαββάτων Μαρία | time clause (first day of the week, early); no pilcrow |
| P39 | 20:19-20:31 | 13 | When therefore it was evening on that day, | κύριον, καὶ ταῦτα εἶπεν αὐτῇ. | Οὔσης οὖν ὀψίας, τῇ ἡμέρᾳ ἐκείνῃ | time clause (evening of that day); RP pilcrow |
| P40 | 21:1-21:14 | 14 | After these things, Jesus revealed himself again to | ἔχητε ἐν τῷ ὀνόματι αὐτοῦ. | Μετὰ ταῦτα ἐφανέρωσεν ἑαυτὸν πάλιν ὁ | TRANSITION onset after the CLOSING_STATEMENT at 20:30-31; no pilcrow |
| P41 | 21:15-21:25 | 11 | So when they had eaten their breakfast, Jesus | μαθηταῖς αὐτοῦ, ἐγερθεὶς ἐκ νεκρῶν. | Ὅτε οὖν ἠρίστησαν, λέγει τῷ Σίμωνι | 21:14 closes with a count clause (this is now the third time); RP pilcrow |

Titles (descriptive only, not part of any ruling): P01 Prologue; P02 John's testimony, two days; P03 First disciples, day sequence; P04 Wedding at Cana and the stay at Capernaum; P05 First Passover: temple, signs, Nicodemus; P06 Judean baptizing and John's last testimony; P07 Samaria; P08 Second Cana sign; P09 Feast healing at the pool and the Sabbath charge; P10 Discourse on the Son's work and witness; P11 Feeding and the crossing; P12 Bread discourse at Capernaum; P13 Division among the disciples; P14 Before Tabernacles; P15 Mid-feast teaching; P16 Last day of the feast; P17 The woman taken in adultery (PA, disclosed); P18 Light of the world, at the treasury; P19 Going away; lifted up; P20 Abraham dispute; P21 Man born blind and shepherd discourse; P22 Dedication and withdrawal beyond Jordan; P23 Lazarus: the report and the decision to go; P24 Lazarus: Bethany and the raising; P25 The council and the withdrawal to Ephraim; P26 Passover near; anointing at Bethany; P27 Entry; P28 The Greeks and the hour; P29 Unbelief summary and the closing proclamation; P30 Footwashing and the betrayer; P31 Farewell discourse I; P32 Farewell discourse II; P33 The prayer; P34 Arrest, Annas, Peter's denials; P35 Before Pilate; P36 Crucifixion; P37 Piercing and burial; P38 The tomb and Mary Magdalene; P39 Appearances to the disciples; first ending; P40 Appearance at the sea; P41 Peter and the beloved disciple; second ending.

## §6 unit_type vocabulary and granularity

unit_type values: prologue; narrative_scene; dialogue; discourse (one speaker, extended); prayer; narrator_comment (a summary or aside without direct speech); transition_bridge (a one-verse move or stay, e.g. 2:12); closing_statement (20:30-31, 21:24-25); disclosed_pericope (the PA rows; the label takes no position on the passage's origin or canonicity).

Granularity: a row is the smallest unit with a text-signalled onset and a closing or a change of speaker, place or time on its far side. Speech rows follow the speaker, not WEB quotation marks. A double-amen saying opens a row only where the preceding row closes (a speaker change, a narrator clause or a closing formula). A one-verse row is allowed for a transition bridge and for each closing statement. No row crosses a parent seam (§5). The PA parent is rowed alone and every PA row carries the disclosure.

## §7 Low-confidence regions

Grades: A = the seam is driven by a tier-1 formula with corroboration; B = driven by text signals that are not formulas; C = rival seams of similar strength (rival recorded). Each prepared scrutiny target, verbatim, with its handling:

- 1:1-18 (1:1c; 1:3-4 punctuation; 1:13; 1:18; insertions 1:6-8, 15): Parent P01 is the whole prologue (A at 1:18/1:19). The 1:6-8 and 1:15 insertions are row candidates, decided by the change of subject (narrator on John), not by WEB paragraphing. Where the Baptist's saying begun at 1:15 ends is contested (1:15 alone, or through 1:16-18, whose first-person plural may be the narrator's): disclosed, not decided; the rival extents are recorded for the writer. 1:1c and the 1:3-4 boundary rest on edition punctuation: disclosed, not decided. 1:18 is an RP/SBLGNT difference and sign site (MEASURED; slices in §3): quote RP and disclose SBLGNT. 1:3, 1:4 and 1:13 show no RP/SBLGNT difference in the staged texts (MEASURED); any reading beyond them is cross-tradition metadata in prose only.
- 2:23-3:36 (3:16-21; 3:31-36 speech seams): Parent seams 2:12/2:13 (A) and 3:21/3:22 (A). Speech extent at 3:16-21 and 3:31-36 is undecided: no row may end on the strength of WEB quotation marks. A row break at 3:15/3:16 or 3:30/3:31 needs a person shift (first person to third person about the Son) and is graded C, with the rival (one continuous speech row) recorded.
- 5:1-47 (5:3b-4; 5:24-29): Parents P09 5:1-5:18 and P10 5:19-5:47 (seam A, DOUBLE_AMEN plus a narrator summary). 5:3b-4: the row holding 5:3-5:4 quotes RP and discloses the SBLGNT short 5:3 and the absent 5:4 (§3, §4). 5:24-29: the double-amen sayings at 5:24 and 5:25 are row-onset candidates; one row or two is C, with the rival recorded.
- 6:22-71 (6:35; 6:41; 6:51-58; 6:60-71; 6:69 variant): Parents P12 6:22-6:59 (A, DAY_SEQUENCE) and P13 6:60-6:71 (A, PLACE_CLOSING at 6:59). 6:35 and 6:41 are EGO_EIMI_PREDICATE texture, not seams. 6:51-58 stays inside one parent, with the row decision left to the writers and disclosed. 6:69 is an RP/SBLGNT difference and sign site (MEASURED); that the difference falls in the predicate of the confession is the strategy's reading, since no morphology layer is staged: quote RP and disclose SBLGNT.
- 7:1-8:59 (7:37-39; 7:53-8:11; 8:12 resumption; 8:25; 8:58): Parents P14-P20 inside part W4 (7:1-8:59), with the PA as its own parent P17 7:53-8:11. Its seams are text-driven: the departure clause at 7:53 and the palin resumption at 8:12. The SBLGNT brackets are disclosure only. 7:37-39: whether the narrator aside at 7:39 (touto de eipen) stays in one row with 7:37-38 or stands as a narrator_comment row is the writer's to weigh, with the rival recorded. 8:25 and 8:58 are row-internal texture.
- 10:1-42 (10:21/22 Dedication seam): 10:1 is NOT a parent seam: 9:41 and 10:1 have the same speaker and audience and no narrator clause between them, and 10:6 and 10:19-21 refer back. So P21 is 9:1-10:21 (B). The 10:21/10:22 seam is A (FESTIVAL plus a season clause).
- 12:20-50 (12:44-50 detached discourse): 12:36b is a SPEECH_CLOSING with a departure (RP mid-verse pilcrow), so the parent seam is 12:36/12:37 (B; the mid-verse split cannot be represented on the WEB verse face and is disclosed). 12:44-50 is a row inside P29 12:37-12:50: the detached-discourse question goes to Fable.
- 13:1-17:26 (13:31 onset; 14:31 aporia; Paraclete sayings; 15:26; ch 17): Parent seams 12:50/13:1 (A), 13:30/13:31 (B), 14:31/15:1 (B; the aporia is kept as a seam and disclosed, not explained), 16:33/17:1 (A). The Paraclete sayings are row-internal. 15:26 is an RP/SBLGNT difference and sign site (MEASURED); it is quoted from RP and disclosed with reception neutrality (no Filioque position). Chapter 17 is one parent and is rowed by petition topic only where an address or vocative restarts.
- 18-19 (19:14; 19:26-27; 19:34-37): Parent seams 18:27/18:28 (A), 19:16/19:17 (B, RP mid-verse pilcrow informs only), 19:30/19:31 (A). 19:14 is a calendar mention that opens no parent (§2). 19:26-27 and 19:34-37 are row-internal; 19:35 is a narrator aside and may stand as a narrator_comment row.
- 20-21 (20:22-23; 20:30-31 verb; 21:15-17; 21:24-25): Parent seams 20:18/20:19 (A), 20:31/21:1 (A), 21:14/21:15 (A). 20:30-31 is a closing_statement row ending P39; the verb at 20:31 is an RP/SBLGNT difference and sign site (MEASURED: the two witnesses print different forms of the verb; reading that as a difference in the tense of the subjunctive is the strategy's reading, since no morphology layer is staged), so quote RP and disclose SBLGNT; the strategy does not rule on the purpose that tense is read to imply. 21:24-25 is a closing_statement row; 21:25 has an RP-only amen (EXTRACTED), disclosed. The class of the two endings (a closing_statement row inside its parent, or a parent seam of its own) is a working answer, not settled: the rival seams 20:29/20:30 and 21:23/21:24 are recorded and go to Fable (check C2 D3b).

Hardness boundary risks (EXTRACTED from the hardness batch), and how they are handled: speech ends unmarked at 3:16-21, 3:31-36 and 12:44-50 (above, C or Fable); 7:53-8:11 is its own disclosed unit inside the Tabernacles part (P17 within W4); 5:3b-4 (P09); the 14:31/15:1 aporia (a B seam); the two endings 20:30-31 and 21:24-25 (closing_statement rows); transpositions are metadata only.

My own finds (INFERRED): 2:12 is a bridge verse (TRANSITION plus a stay); it joins P04 as a transition_bridge row (C, with the rival 2:12 opening P05 recorded). 4:1 has no formula (B). 15:1-16:33 is kept as one parent, with rival seams at 15:17/15:18 and at 16:4/16:5 (16:4 holds a mid-verse turn) recorded, not adopted. 18:38 holds an RP mid-verse pilcrow inside P35 (row-level). 8:31 is a B seam (address shift only). 1:29 and 1:43 open with the same next-day formula (te epaurion) as 1:35 but are not parent seams (a2, check C2 D6): 1:19-34 is one testimony, opened at 1:19 by the narrator's 'this is the testimony' and closed at 1:34 by the Baptist's perfect 'I have testified', so 1:29 is texture inside it; at 1:35 the formula adds palin and the scene turns from the testimony to the disciples, which is the seam; 1:43 continues the gathering of disciples that 1:35 opens (MEASURED on RP at a2). The rivals 1:28/1:29 and 1:42/1:43 are recorded (C) and go to Fable.

## §8 Register and hygiene

Copy verbatim into every writer brief:

1. Rows never straddle a parent seam; a parent seam is a hard row boundary.
2. Spans are C:V-C:V on the WEB face. Write no dual and no Hebrew-Bible (MT) face token (John has none), and never write an SBLGNT token on 5:4.
3. The text's own signals drive a boundary. An RP pilcrow informs and never decides. WEB paragraphing, chapter and verse divisions, footnotes, capitalisation and punctuation (quotation marks included) never drive or corroborate. An SBLGNT sign marks a variant site only. Never conflate the three mark types.
4. Speech extent is decided without WEB quotation marks: speaker, address, person and narrator clauses only.
5. Quote Greek from RP, sliced by script; disclose the SBLGNT reading wherever an argument rests on a word where the two differ.
6. The PA (7:53-8:11) and 5:4 are disclosed in every row that contains them; their cross-tradition placement and reception are metadata in prose only.
7. Reception neutrality, including on 'the Jews': describe the text's referent in its scene (crowd, authorities, Judeans) without importing a later reception, and never generalise.
8. Tag every claim with its evidence tier (OW-18: MEASURED, EXTRACTED, TRANSCRIBED, REPORTED, INFERRED, ASSUMED, UNAVAILABLE); a figure measured on another book is never presented as John's.
9. Report defects upward; never patch around a pinned input.

## §9 Part table

| id | span | verses | parents | internal parent seams |
|---|---|---|---|---|
| W1 | 1:1-1:51 | 51 | P01, P02, P03 | 1:18/1:19, 1:34/1:35 |
| W2 | 2:1-4:54 | 115 | P04, P05, P06, P07, P08 | 2:12/2:13, 3:21/3:22, 3:36/4:1, 4:42/4:43 |
| W3 | 5:1-6:71 | 118 | P09, P10, P11, P12, P13 | 5:18/5:19, 5:47/6:1, 6:21/6:22, 6:59/6:60 |
| W4 | 7:1-8:59 | 112 | P14, P15, P16, P17, P18, P19, P20 | 7:13/7:14, 7:36/7:37, 7:52/7:53, 8:11/8:12, 8:20/8:21, 8:30/8:31 |
| W5 | 9:1-10:42 | 83 | P21, P22 | 10:21/10:22 |
| W6 | 11:1-12:50 | 107 | P23, P24, P25, P26, P27, P28, P29 | 11:16/11:17, 11:44/11:45, 11:54/11:55, 12:11/12:12, 12:19/12:20, 12:36/12:37 |
| W7 | 13:1-17:26 | 155 | P30, P31, P32, P33 | 13:30/13:31, 14:31/15:1, 16:33/17:1 |
| W8 | 18:1-19:42 | 82 | P34, P35, P36, P37 | 18:27/18:28, 19:16/19:17, 19:30/19:31 |
| W9 | 20:1-21:25 | 56 | P38, P39, P40, P41 | 20:18/20:19, 20:31/21:1, 21:14/21:15 |

Disclosures (each part contains the parent seams below; rows never straddle them):

- W1: internal parent seam 1:18/1:19; internal parent seam 1:34/1:35
- W2: internal parent seam 2:12/2:13; internal parent seam 3:21/3:22; internal parent seam 3:36/4:1; internal parent seam 4:42/4:43
- W3: internal parent seam 5:18/5:19; internal parent seam 5:47/6:1; internal parent seam 6:21/6:22; internal parent seam 6:59/6:60
- W4: internal parent seam 7:13/7:14; internal parent seam 7:36/7:37; internal parent seam 7:52/7:53; internal parent seam 8:11/8:12; internal parent seam 8:20/8:21; internal parent seam 8:30/8:31
- W5: internal parent seam 10:21/10:22
- W6: internal parent seam 11:16/11:17; internal parent seam 11:44/11:45; internal parent seam 11:54/11:55; internal parent seam 12:11/12:12; internal parent seam 12:19/12:20; internal parent seam 12:36/12:37
- W7: internal parent seam 13:30/13:31; internal parent seam 14:31/15:1; internal parent seam 16:33/17:1
- W8: internal parent seam 18:27/18:28; internal parent seam 19:16/19:17; internal parent seam 19:30/19:31
- W9: internal parent seam 20:18/20:19; internal parent seam 20:31/21:1; internal parent seam 21:14/21:15

Part count (a2, check C2 D8): nine parts are kept. Parts follow the two-book frame (§1) and the setting blocks, not reviewer load alone. W7 (13:1-17:26) is the supper and farewell setting; a split at 15:1 would put a part seam on the 14:31 aporia, a B seam whose difficulty is disclosed, not resolved. W4 (7:1-8:59) is the Tabernacles block and holds the PA as its own parent (P17). Parents per part run from 2 to 7 (MEASURED from the plan at a2). The ten-part rival (W7 split at 14:31/15:1) is recorded and goes to Fable.

## §10 Self-checks and conventions

Self-checks run before acceptance: the validator (tiling, re-summing, straddle declaration and disclosure, span presence, token reality, sections, lens, exact-once coverage); every Greek slice regenerated by script from RP; every number in report.json numbers_audit classed.

Conventions as testable patterns (method record rule 12; each needs a check tool with a must-fail fixture before the writers run):

- C1 transition-formula onset: a row opening on meta tauta/touto, a festival clause or a next-day clause must start at that verse (the formula is in the row's first verse). Must-fail: a row whose formula verse is its second verse.
- C2 speech extent: no row boundary may be justified by WEB quotation marks. Must-fail: a rationale citing a WEB quotation mark.
- C3 double-amen sayings: a DOUBLE_AMEN verse is a row start only if the previous verse has a speaker change, a narrator clause or a closing formula. Must-fail: a row starting at a mid-speech double amen with no such change, without a grade-C disclosure.
- C4 witness-difference disclosure: every row containing a verse in rp_sbl_differences on which its rationale rests names the SBLGNT reading. Must-fail: a 1:18 row with no SBLGNT disclosure.
- C5 absent verse: no sbl token on 5:4; the 5:4 row discloses the absence.
- C6 PA rows: every row in 7:53-8:11 carries the PA disclosure and stays inside P17.
- C7 closing statements: 20:30-31 and 21:24-25 are each one row, never merged with narrative.
- C8 calendar: a calendar-mention verse in the §2 no-onset list starts no row unless the rationale names an independent text signal.
- C9 the unquoted-run predicate (method record): as the next Greek book, John installs it as a tool with a must-fail fixture before the writers run.

## §11 Lens record

Lens count 3. OW-19 floor of two blind lanes for the spine and rows, plus one decorrelated ORIGINAL_LANGUAGE_OR_VERSIONAL lane, because John carries a large RP/SBLGNT difference load (503 verses), an absent verse (5:4) and the PA zones, where a same-family English-face lane would be one voice. The third lane counts only if the orchestrator staffs it decorrelated; if it cannot, the count falls to the floor of two and the reason is restated. A retrofit that reads shipped rows is an audit, not a lane. Model downgrade: every role ran on claude-opus-5-5, recorded as grader_fallback (OW-25).

## Provenance and limits

Inputs: all pinned files verified by sha256 (inputs_verified.json). Measurements: s03_out.txt (device inventory extract), s04_out.json (place and time sweeps on the RP skeleton), s05_seams.json (seam slices). Not staged, so not used: the SBLGNT apparatus and RP PA.csv. INFERRED: the shape verdicts, the B and C grades, and the calendar rule. Speech-extent claims have no tool behind them yet (C2 and C9). Tier note (a2, check C1 D8b): the MEASURED claims in §1 (geography counts), §3 (the 1:18 slices), §4 (5:3b-4 and the PA) and §7 (1:18; 1:3, 1:4 and 1:13; 6:69; 15:26; 20:31) were measured by lane S's own scripts, whose outputs named above are not pinned inputs; read from this file they are REPORTED. Blind check C1 re-measured each value against the pinned witnesses and found it true. Interrupted once by an HTTP 429 and resumed in the same execution at the device sweep.
