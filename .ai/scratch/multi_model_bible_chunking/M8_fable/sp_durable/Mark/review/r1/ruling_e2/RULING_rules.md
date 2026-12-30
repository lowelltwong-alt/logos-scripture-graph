# Mark's rules for witnesses, unit types and confidence

Copied by script from the book's strategy. The general rules only.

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

## A rule on audience

- A change of audience with the same speaker (4:10, 7:14, 7:17, 8:34, 9:28, 10:10, 10:23, 13:3) counts as a cast signal for a row onset and opens no parent by itself (INFERRED, for Fable).
