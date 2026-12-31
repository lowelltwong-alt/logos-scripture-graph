# Follow-up on Q5, step 2: the rows' reasons and the strategy's grades

Open this only after your answers to step 1 are saved.

## Strategy line 233

Seam grade and row confidence (method record, open question on seam grades; a working rule, for Fable). A row's confidence is not higher than its weaker seam allows: a row whose first or last verse stands on a C-graded parent seam is not graded above medium unless its warrant names the recorded rival and the evidence against it. The number of rows this moves is to be recorded at the first review round.

## What the strategy's seam table says at the edges that are parent seams

| P01 | 1:1-1:3 | 3 | This is the Revelation of Jesus Christ | [-] the book's first verse; a title phrase, Ἀποκάλυψις Ἰησοῦ χριστοῦ; no formula of the inventory |
| P02 | 1:4-1:8 | 5 | John, to the seven assemblies that are | [B] near: the beatitude ends the title: ὁ γὰρ καιρὸς ἐγγύς // far: EPISTOLARY_FRAME: Ἰωάννης ταῖς ἑπτὰ ἐκκλησίαις; RP pilcrow // against: the beatitude family is labelled an onset candidate, not a closer |
| P05 | 2:8-2:11 | 4 | “To the angel of the assembly in | [A] near: HEARING and VICTOR in 2:7 // far: LETTER_OPENING; RP pilcrow // against: - |
| P06 | 2:12-2:17 | 6 | “To the angel of the assembly in | [A] near: HEARING and VICTOR in 2:11 // far: LETTER_OPENING; RP pilcrow // against: - |
| P07 | 2:18-2:29 | 12 | “To the angel of the assembly in | [A] near: HEARING and VICTOR in 2:17 // far: LETTER_OPENING; RP pilcrow // against: - |
| P08 | 3:1-3:6 | 6 | “And to the angel of the assembly | [A] near: HEARING at 2:29 // far: LETTER_OPENING // against: no verse-start pilcrow (mid-verse only) |
| P09 | 3:7-3:13 | 7 | “To the angel of the assembly in | [A] near: HEARING at 3:6 // far: LETTER_OPENING; RP pilcrow // against: - |
| P10 | 3:14-3:22 | 9 | “To the angel of the assembly in | [A] near: HEARING at 3:13 // far: LETTER_OPENING; RP pilcrow // against: - |
| P30 | 18:1-18:24 | 24 | After these things, I saw another angel | [B] near: 17:18 ends an explanation // far: VISION_META_TAUTA: Μετὰ ταῦτα εἶδον ἄλλον // against: no pilcrow; the same city |

## What each row says of its own confidence and edges

### 1:1-1:3, title

Onset, near side: the book's opening verse begins with the title phrase Ἀποκάλυψις Ἰησοῦ χριστοῦ (rp:Rev.1.1), and no device family of the inventory's pairs names 1:1 per rev_device_inventory.json (EXTRACTED). There is no far side to the onset, because 1:1 opens Rev_web_clean.txt and Rev_rp.txt (EXTRACTED). Close, near side: 1:3 is a beatitude, Μακάριος ὁ ἀναγινώσκων (rp:Rev.1.3), BEATITUDE per rev_device_inventory.json (EXTRACTED). Its objects point back to the book the title names, τοὺς λόγους τῆς προφητείας (rp:Rev.1.3), and it ends on the reason clause ὁ γὰρ καιρὸς ἐγγύς (rp:Rev.1.3) (INFERRED). That clause answers the time words of the title verse, ἃ δεῖ γενέσθαι ἐν τάχει (rp:Rev.1.1), so the three verses hold one frame about the book itself (INFERRED). Close, far side: 1:4 opens with the EPISTOLARY_FRAME prescript Ἰωάννης ταῖς ἑπτὰ ἐκκλησίαις (rp:Rev.1.4) and its salutation χάρις ὑμῖν καὶ εἰρήνη (rp:Rev.1.4) per rev_device_inventory.json (EXTRACTED). The person changes there: 1:1-1:2 speak of the seer in the third person, τῷ δούλῳ αὐτοῦ Ἰωάννῃ (rp:Rev.1.1), while 1:4 names him as sender and addresses hearers in the second pers
on, ὑμῖν (rp:Rev.1.4) (INFERRED). RP pilcrow at 1:4, the verse after this row's end, per pmarks_Rev.json (EXTRACTED), and it agrees with the seam without deciding it (INFERRED). The seam 1:3/1:4 is a parent seam graded B in book_strategy_Rev.md §5 (EXTRACTED). Confidence is high because the opening is the book's edge and the closing seam carries a formula on its far side, a change of person and addressee, and a closing reason clause on its near side (INFERRED).

The rival it sets aside:

Rejected: a seam placed before the beatitude of 1:3 that would let it open the epistolary unit, since the inventory labels BEATITUDE an onset candidate per rev_device_inventory.json (EXTRACTED). It fails on the bytes: no speech formula heads 1:3, so under the plan's cal_no_onset rule a beatitude opens no row there per strategy_plan_Rev.json (EXTRACTED). The beatitude's objects also point back to the book the title names, and the prescript formula stands at 1:4 per rev_device_inventory.json (EXTRACTED). A one-verse row for 1:3 is rejected too, because book_strategy_Rev.md §6 and §7 state that the beatitude closes the title and is no row of its own (EXTRACTED).

### 2:8-2:11, proclamation

Onset near side: 2:8 opens with the commission Καὶ τῷ ἀγγέλῳ τῆς ἐν Σμύρνῃ ἐκκλησίας γράψον (rp:Rev.2.8), then Τάδε λέγει (rp:Rev.2.8), the LETTER_OPENING and TADE_LEGEI pair, per rev_device_inventory.json (EXTRACTED). Onset far side: 2:7 ends the prior proclamation with the hearing formula Ὁ ἔχων οὖς ἀκουσάτω (rp:Rev.2.7), per rev_device_inventory.json (EXTRACTED). Close near side: 2:11 carries Ὁ ἔχων οὖς ἀκουσάτω (rp:Rev.2.11) and Ὁ νικῶν (rp:Rev.2.11), HEARING with VICTOR, per rev_device_inventory.json (EXTRACTED). Close far side: 2:12 opens with the commission Καὶ τῷ ἀγγέλῳ τῆς ἐν Περγάμῳ ἐκκλησίας γράψον (rp:Rev.2.12), per rev_device_inventory.json (EXTRACTED). Both edges carry the full formula on both sides, and four verses make one unit within the four-to-seven range for a proclamation, per book_strategy_Rev.md (EXTRACTED).

The rival it sets aside:

The chief rival splits at 2:9/2:10, where the speech turns from what the speaker knows of the assembly to commands about coming suffering (INFERRED). Rejected because the same assembly is still addressed across that verse line, and the noun θλίψιν (rp:Rev.2.9) returns on its far side as θλίψιν (rp:Rev.2.10) (INFERRED). No device family stands at the head of 2:10, per rev_device_inventory.json (EXTRACTED).

### 2:12-2:17, proclamation

Onset near side: 2:12 opens with the commission Καὶ τῷ ἀγγέλῳ τῆς ἐν Περγάμῳ ἐκκλησίας γράψον (rp:Rev.2.12), then Τάδε λέγει (rp:Rev.2.12), the LETTER_OPENING and TADE_LEGEI pair, per rev_device_inventory.json (EXTRACTED). Onset far side: 2:11 ends the prior proclamation with Ὁ ἔχων οὖς ἀκουσάτω (rp:Rev.2.11), per rev_device_inventory.json (EXTRACTED). Close near side: 2:17 carries Ὁ ἔχων οὖς ἀκουσάτω (rp:Rev.2.17) and Τῷ νικῶντι (rp:Rev.2.17), HEARING with VICTOR, per rev_device_inventory.json (EXTRACTED). Close far side: 2:18 opens with the commission Καὶ τῷ ἀγγέλῳ τῆς ἐν Θυατείροις ἐκκλησίας γράψον (rp:Rev.2.18), per rev_device_inventory.json (EXTRACTED). Six verses make one unit within the four-to-seven range for a proclamation, per book_strategy_Rev.md (EXTRACTED).

The rival it sets aside:

The chief rival splits at 2:13/2:14, where ALLA_ECHO turns from praise to charge, per rev_device_inventory.json (EXTRACTED). The turn reads Ἀλλ’ ἔχω κατὰ σοῦ (rp:Rev.2.14), which SBLGNT prints as ἀλλὰ ἔχω κατὰ σοῦ (sbl:Rev.2.14), per Rev_rp.txt and Rev_sbl.txt (EXTRACTED). Rejected because the charge leads straight into Μετανόησον (rp:Rev.2.16), the call that answers it, so the halves would split one argument (INFERRED).

### 3:1-3:6, proclamation

Onset near side: 3:1 opens with the commission Καὶ τῷ ἀγγέλῳ τῆς ἐν Σάρδεσιν ἐκκλησίας γράψον (rp:Rev.3.1), then Τάδε λέγει (rp:Rev.3.1), the LETTER_OPENING and TADE_LEGEI pair, per rev_device_inventory.json (EXTRACTED). Onset far side: 2:29 ends the prior proclamation with Ὁ ἔχων οὖς ἀκουσάτω (rp:Rev.2.29), per rev_device_inventory.json (EXTRACTED). Close near side: 3:6 carries Ὁ ἔχων οὖς ἀκουσάτω (rp:Rev.3.6), the HEARING formula, per rev_device_inventory.json (EXTRACTED). Close far side: 3:7 opens with the commission Καὶ τῷ ἀγγέλῳ τῆς ἐν Φιλαδελφείᾳ ἐκκλησίας γράψον (rp:Rev.3.7), per rev_device_inventory.json (EXTRACTED). Inside the row, Οἶδά σου τὰ ἔργα (rp:Rev.3.1) opens the assessment, per rev_device_inventory.json (EXTRACTED). The VICTOR promise Ὁ νικῶν (rp:Rev.3.5) stands before the closing hearing formula, per rev_device_inventory.json (EXTRACTED). Six verses make one unit within the four-to-seven range for a proclamation, per book_strategy_Rev.md (EXTRACTED).

The rival it sets aside:

The chief rival splits at 3:3/3:4, where the speech turns from the call to repent to the few in the assembly who are commended (INFERRED). Rejected because 3:4 still speaks to the same assembly before its VICTOR promise, and three-verse halves would cut the charge from its exception (INFERRED).

### 3:7-3:13, proclamation

Onset near side: 3:7 opens with the commission Καὶ τῷ ἀγγέλῳ τῆς ἐν Φιλαδελφείᾳ ἐκκλησίας γράψον (rp:Rev.3.7), then Τάδε λέγει (rp:Rev.3.7), the LETTER_OPENING and TADE_LEGEI pair, per rev_device_inventory.json (EXTRACTED). Onset far side: 3:6 ends the prior proclamation with Ὁ ἔχων οὖς ἀκουσάτω (rp:Rev.3.6), per rev_device_inventory.json (EXTRACTED). Close near side: 3:13 carries Ὁ ἔχων οὖς ἀκουσάτω (rp:Rev.3.13), the HEARING formula, per rev_device_inventory.json (EXTRACTED). Close far side: 3:14 opens with the commission Καὶ τῷ ἀγγέλῳ τῆς ἐν Λαοδικείᾳ ἐκκλησίας γράψον (rp:Rev.3.14), per rev_device_inventory.json (EXTRACTED). Inside the row, Οἶδά (rp:Rev.3.8) opens the assessment, per rev_device_inventory.json (EXTRACTED). The VICTOR promise Ὁ νικῶν (rp:Rev.3.12) stands before the closing hearing formula, per rev_device_inventory.json (EXTRACTED). Seven verses make one unit within the four-to-seven range for a proclamation, per book_strategy_Rev.md (EXTRACTED).

The rival it sets aside:

The chief rival splits at 3:10/3:11 at the COMING_SOON formula, per rev_device_inventory.json (EXTRACTED). The formula reads Ἔρχομαι ταχύ (rp:Rev.3.11), per Rev_rp.txt (EXTRACTED). Rejected because it leads into the VICTOR promise and the hearing formula of the same proclamation, leaving a three-verse tail cut off from its commission (INFERRED).

### 6:9-6:11, septet_member

Onset, near side of 6:8/6:9: the fourth rider's grant ends 6:8, ἐπὶ τὸ τέταρτον τῆς γῆς (rp:Rev.6.8), and rev_device_inventory.json lists no closing-family formula in 6:8 (EXTRACTED). Onset, far side: 6:9 heads with the SEAL formula and the ordinal, Καὶ ὅτε ἤνοιξεν τὴν πέμπτην σφραγῖδα (rp:Rev.6.9), and the seer reports what he saw, εἶδον ὑποκάτω τοῦ θυσιαστηρίου (rp:Rev.6.9), in Rev_rp.txt (EXTRACTED). From the near side too, rev_device_inventory.json lists SEAL_ERCHOU at 6:1, 6:3, 6:5 and 6:7 (EXTRACTED). rev_device_inventory.json lists no SEAL_ERCHOU at 6:9 (EXTRACTED). The pattern of the first four members therefore does not run into 6:9 (INFERRED). At 6:9 an RP pilcrow stands, and it informs this onset without settling it (INFERRED). Inside the row the souls cry out, καὶ ἔκραξαν φωνῇ μεγάλῃ, λέγοντες (rp:Rev.6.10), asking Ἕως πότε (rp:Rev.6.10), and receive an answer, Καὶ ἐδόθη αὐτοῖς ἑκάστῳ στολὴ λευκή (rp:Rev.6.11) and καὶ ἐρρέθη αὐτοῖς (rp:Rev.6.11), from Rev_rp.txt (EXTRACTED). Close, near side of 6:11/6:12: the answer completes the exchange that the cry of 6:10 began (INFERRED). Close, far side: 6:12 heads with the VISION 
and SEAL formulae and the ordinal, Καὶ εἶδον ὅτε ἤνοιξεν τὴν σφραγῖδα τὴν ἕκτην (rp:Rev.6.12), from Rev_rp.txt (EXTRACTED). The RP pilcrow at 6:12 informs this close and decides nothing alone (INFERRED). Both seams carry a seal formula with its ordinal at the head of the verse and an RP pilcrow, and the row holds one exchange between the souls and the answer they receive, which is why it stands at high (INFERRED).

The rival it sets aside:

Rival: a row boundary at 6:10/6:11 on KAI_EDOTHE, Καὶ ἐδόθη αὐτοῖς ἑκάστῳ στολὴ λευκή (rp:Rev.6.11), which rev_device_inventory.json lists at 6:11 (EXTRACTED). I reject it because book_strategy_Rev.md section 2 lists KAI_EDOTHE as row-internal evidence (EXTRACTED). 6:11 answers the question Ἕως πότε (rp:Rev.6.10) with ἔτι χρόνον (rp:Rev.6.11) (INFERRED). A second rival joins the fifth seal to the sixth, but 6:12 heads with its own formula and ordinal (INFERRED).

### 7:9-7:12, throne_scene

Onset, near side of 7:8/7:9: the tribe list ends ἐκ φυλῆς Βενιαμίν, δώδεκα χιλιάδες ἐσφραγισμέναι (rp:Rev.7.8), closing the count of the sealed, in Rev_rp.txt (EXTRACTED). Onset, far side: 7:9 heads with VISION_META_TAUTA and KAI_IDOU, Μετὰ ταῦτα εἶδον, καὶ ἰδού, ὄχλος πολύς (rp:Rev.7.9), and the multitude, a new participant, stands ἐνώπιον τοῦ θρόνου (rp:Rev.7.9), in Rev_rp.txt (EXTRACTED). The RP pilcrow at 7:9 informs this onset and decides nothing alone (INFERRED). Inside the row the multitude cries out, καὶ κράζουσιν φωνῇ μεγάλῃ, λέγοντες (rp:Rev.7.10), and the angels respond as another group with narrative verbs of a new subject, Καὶ πάντες οἱ ἄγγελοι εἱστήκεισαν (rp:Rev.7.11) and καὶ προσεκύνησαν (rp:Rev.7.11), before they speak, λέγοντες, Ἀμήν (rp:Rev.7.12), from Rev_rp.txt (EXTRACTED). Close, near side of 7:12/7:13: the angels' speech ends on AMEN after the duration phrase of DOXOLOGY, εἰς τοὺς αἰῶνας τῶν αἰώνων (rp:Rev.7.12) and Ἀμήν (rp:Rev.7.12), both families listed at 7:12 in rev_device_inventory.json (EXTRACTED). Close, far side: 7:13 opens with a narrative verb of a new subject and a speech formula addressed to the s
eer, Καὶ ἀπεκρίθη εἷς ἐκ τῶν πρεσβυτέρων, λέγων μοι (rp:Rev.7.13), an amen followed by a change of addressee (INFERRED). At 7:13 an RP pilcrow stands, and it informs the close without settling it (INFERRED). The acclamations of 7:10 and 7:12 stay with the scene they answer, opened by the vision formula of 7:9, so the row is a throne scene and not a hymn row (INFERRED). The onset has its formulae, its new participant and its RP pilcrow all on 7:9, after a list that 7:8 closes, and the close has an amen at 7:12 on one side and a new speaker with an RP pilcrow at 7:13 on the other, which is why the row stands at high (INFERRED).

The rival it sets aside:

Rival: 7:9-7:17 as one row, since the elder's question returns to the robes of 7:9, περιβεβλημένους στολὰς λευκάς (rp:Rev.7.9) and οἱ περιβεβλημένοι τὰς στολὰς τὰς λευκάς (rp:Rev.7.13), whose robe words gen_w4_rows.py finds in both verses (MEASURED). I reject it because 7:13 turns from the scene to a dialogue with the seer after an amen, and book_strategy_Rev.md section 6 names 7:13-7:17 among its interpretation examples (EXTRACTED). A second rival splits the acclamations, 7:9-7:10 against 7:11-7:12, but item 3 of section 2 in book_strategy_Rev.md keeps a hymn in the row of the scene it answers, and 7:11 heads with no formula (EXTRACTED).

### 18:1-18:3, vision_report

On the near side of the opening edge, 17:18 closes the angel's explanation on Καὶ ἡ γυνή, ἣν εἶδες, ἐστὶν ἡ πόλις ἡ μεγάλη (rp:Rev.17.18), and the speech ends there (INFERRED). Across the edge, 18:1 opens with Μετὰ ταῦτα εἶδον ἄλλον ἄγγελον καταβαίνοντα ἐκ τοῦ οὐρανοῦ (rp:Rev.18.1), the VISION_META_TAUTA formula listed at 18:1 in rev_device_inventory.json, and a new participant (EXTRACTED). The descending figure cries out at once, Καὶ ἔκραξεν ἰσχυρᾷ φωνῇ, λέγων, Ἔπεσεν Βαβυλὼν ἡ μεγάλη (rp:Rev.18.2), and 18:3 gives the cause with Ὅτι ἐκ τοῦ οἴνου τοῦ θυμοῦ τῆς πορνείας αὐτῆς (rp:Rev.18.3) (INFERRED). Beyond the row's end, 18:4 brings a narrative verb in the first person and another voice, Καὶ ἤκουσα ἄλλην φωνὴν ἐκ τοῦ οὐρανοῦ, λέγουσαν (rp:Rev.18.4), which rev_device_inventory.json lists as AUDITION (EXTRACTED). RP pilcrow at 18:4 per pmarks_Rev.json, beside that turn (EXTRACTED).

The rival it sets aside:

The main rival runs the row on through 18:8, reading the second voice as the continuation of one heavenly announcement (INFERRED). It is not taken because the speaker changes at 18:4 from the descending angel to a voice from heaven and the seer reports a fresh hearing there (INFERRED). pmarks_Rev.json records an RP pilcrow at 18:4 (EXTRACTED).

## All 95 rows: confidence, and the grade of an edge that is a parent seam

An edge inside a parent has no grade in the strategy and is printed as a dot.

1:1-1:3 high (-, B); 1:4-1:6 medium (B, .); 1:7-1:7 medium_low (., .); 1:8-1:8 medium_low (., B); 1:9-1:11 medium (B, .); 1:12-1:16 medium (., .); 1:17-1:20 medium (., B); 2:1-2:7 medium (B, A); 2:8-2:11 high (A, A); 2:12-2:17 high (A, A); 2:18-2:23 medium (A, .); 2:24-2:29 medium (., A); 3:1-3:6 high (A, A); 3:7-3:13 high (A, A); 3:14-3:22 medium (A, A); 4:1-4:11 medium_low (A, B); 5:1-5:10 medium_low (B, .); 5:11-5:14 medium_low (., A); 6:1-6:2 medium (A, .); 6:3-6:4 medium (., .); 6:5-6:6 medium (., .); 6:7-6:8 medium (., .); 6:9-6:11 high (., .); 6:12-6:17 medium (., B); 7:1-7:8 medium (B, .); 7:9-7:12 high (., .); 7:13-7:17 medium_low (., C); 8:1-8:1 medium_low (C, .); 8:2-8:5 low (., C); 8:6-8:6 medium_low (C, .); 8:7-8:7 medium_low (., .); 8:8-8:9 medium (., .); 8:10-8:11 medium (., .); 8:12-8:12 medium_low (., C); 8:13-8:13 medium_low (C, .); 9:1-9:12 medium (., A); 9:13-9:21 medium (A, B); 10:1-10:7 medium_low (B, .); 10:8-10:11 medium_low (., .); 11:1-11:2 medium_low (., .); 11:3-11:6 medium_low (., .); 11:7-11:13 medium_low (., .); 11:14-11:14 medium_low (., A); 11:15-11:19 medium_low (A, C); 12:1-12:6 medium (C, .); 12:7
-12:12 medium_low (., .); 12:13-12:17 medium_low (., C); 13:1-13:4 low (C, .); 13:5-13:10 medium_low (., B); 13:11-13:18 medium (B, B); 14:1-14:5 medium (B, B); 14:6-14:13 medium_low (B, B); 14:14-14:16 medium (B, .); 14:17-14:20 medium (., C); 15:1-15:1 medium_low (C, .); 15:2-15:4 medium_low (., .); 15:5-15:8 medium_low (., C); 16:1-16:1 medium_low (C, .); 16:2-16:2 medium (., .); 16:3-16:3 medium (., .); 16:4-16:7 medium (., .); 16:8-16:9 medium (., .); 16:10-16:11 medium (., .); 16:12-16:16 medium_low (., .); 16:17-16:21 medium (., B); 17:1-17:6 medium (B, .); 17:7-17:14 medium_low (., .); 17:15-17:18 medium_low (., B); 18:1-18:3 high (B, .); 18:4-18:8 medium_low (., .); 18:9-18:10 medium_low (., .); 18:11-18:16 medium_low (., .); 18:17-18:20 low (., .); 18:21-18:24 medium_low (., B); 19:1-19:4 medium_low (B, .); 19:5-19:8 medium_low (., .); 19:9-19:10 medium_low (., B); 19:11-19:16 medium (B, .); 19:17-19:21 medium_low (., C); 20:1-20:3 medium_low (C, .); 20:4-20:6 medium (., .); 20:7-20:10 medium (., B); 20:11-20:15 medium (B, B); 21:1-21:4 medium (B, .); 21:5-21:8 medium_low (., B); 21:9-21:14 medium (B, .); 21:15-21:21 mediu
m_low (., .); 21:22-21:27 medium_low (., .); 22:1-22:5 medium_low (., C); 22:6-22:7 low (C, .); 22:8-22:9 medium_low (., C); 22:10-22:15 medium_low (C, .); 22:16-22:17 medium_low (., .); 22:18-22:20 low (., .); 22:21-22:21 medium (., end)

## What to decide

### 1. The confidence rule

Line 233 speaks of parent seams only. Your rule also reaches edges inside a parent, and so it reaches rows of every grade. Say whether the rule stands as you wrote it, or should say less, and why.

Compare step 1 with the rows. Where a row's confidence is higher than the rule allows, either the confidence changes (give the exact correction, with the words of the row that state it) or the rule changes. If you keep the wider rule, name from the table and from your packets any row below high that it would also lower, or say that you cannot tell without reading its edges. If you narrow the rule, say what then becomes of your correction at 7:9-7:12. No outcome is preferred, and no boundary is in question.

### 2. The reason given at 8:2-8:5

Your correction to the row for 8:2-8:5 now reads: "I reject this rival because it would part 8:2 from the 8:6 that resumes its angels and trumpets, and because 8:2 heads with a vision formula and new participants after the complete sentence of 8:1 (INFERRED). The two strategy lines just cited speak of what stands between members of a series and do not reach 8:2, which follows the seventh seal, so the rejection does not rest on them (INFERRED)."

The rival it speaks of makes 8:3-8:5 a row and joins 8:2 to 8:1. The text at the places concerned:

RP 8:1  Καὶ ὅτε ἤνοιξεν τὴν σφραγῖδα τὴν ἑβδόμην, ἐγένετο σιγὴ ἐν τῷ οὐρανῷ ὡς ἡμιώριον.
SBLGNT 8:1  Καὶ ⸀ὅταν ἤνοιξεν τὴν σφραγῖδα τὴν ἑβδόμην, ἐγένετο σιγὴ ἐν τῷ οὐρανῷ ὡς ἡμιώριον.
RP 8:2  Καὶ εἶδον τοὺς ἑπτὰ ἀγγέλους οἳ ἐνώπιον τοῦ θεοῦ ἑστήκασιν, καὶ ἐδόθησαν αὐτοῖς ἑπτὰ σάλπιγγες.
SBLGNT 8:2  καὶ εἶδον τοὺς ἑπτὰ ἀγγέλους οἳ ἐνώπιον τοῦ θεοῦ ἑστήκασιν, καὶ ἐδόθησαν αὐτοῖς ἑπτὰ σάλπιγγες.
RP 8:3  Καὶ ἄλλος ἄγγελος ἦλθεν, καὶ ἐστάθη ἐπὶ τοῦ θυσιαστηρίου, ἔχων λιβανωτὸν χρυσοῦν· καὶ ἐδόθη αὐτῷ θυμιάματα πολλά, ἵνα δώσῃ ταῖς προσευχαῖς τῶν ἁγίων πάντων ἐπὶ τὸ θυσιαστήριον τὸ χρυσοῦν τὸ ἐνώπιον τοῦ θρόνου.
SBLGNT 8:3  Καὶ ἄλλος ἄγγελος ἦλθεν καὶ ἐστάθη ἐπὶ τοῦ θυσιαστηρίου ἔχων λιβανωτὸν χρυσοῦν, καὶ ἐδόθη αὐτῷ θυμιάματα πολλὰ ἵνα ⸀δώσει ταῖς προσευχαῖς τῶν ἁγίων πάντων ἐπὶ τὸ θυσιαστήριον τὸ χρυσοῦν τὸ ἐνώπιον τοῦ θρόνου.
RP 8:5  Καὶ εἴληφεν ὁ ἄγγελος τὸν λιβανωτόν, καὶ ἐγέμισεν αὐτὸν ἐκ τοῦ πυρὸς τοῦ θυσιαστηρίου, καὶ ἔβαλεν εἰς τὴν γῆν· καὶ ἐγένοντο βρονταὶ καὶ φωναὶ καὶ ἀστραπαὶ καὶ σεισμός.
SBLGNT 8:5  καὶ εἴληφεν ὁ ἄγγελος τὸν λιβανωτόν, καὶ ἐγέμισεν αὐτὸν ἐκ τοῦ πυρὸς τοῦ θυσιαστηρίου, καὶ ἔβαλεν εἰς τὴν γῆν· καὶ ἐγένοντο βρονταὶ καὶ φωναὶ καὶ ἀστραπαὶ καὶ σεισμός.
RP 8:6  Καὶ οἱ ἑπτὰ ἄγγελοι οἱ ἔχοντες τὰς ἑπτὰ σάλπιγγας ἡτοίμασαν ἑαυτοὺς ἵνα σαλπίσωσιν.
SBLGNT 8:6  Καὶ οἱ ἑπτὰ ἄγγελοι οἱ ἔχοντες τὰς ἑπτὰ σάλπιγγας ἡτοίμασαν ⸀αὑτοὺς ἵνα σαλπίσωσιν.

An earlier reviewer remarked that the row itself also ends before 8:6. Under the row, 8:6 stands in another row than 8:2; under the rival it does too, with 8:3-8:5 as a row between them. Your ruling keeps the reason from 8:6 and does not mention the remark.

Say whether the reason from 8:6 tells for the row and against the rival. If it does, say how, and word the sentence so that a reader sees it. If it does not, say what the rejection rests on, and give the exact correction. The same sentence in the row for 8:1 ('the angels and trumpets of 8:2 are taken up again at 8:6') may be looked at in the same way.
