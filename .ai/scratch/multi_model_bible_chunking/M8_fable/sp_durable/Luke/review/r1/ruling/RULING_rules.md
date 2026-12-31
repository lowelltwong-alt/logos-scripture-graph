# Luke's rules for witnesses, seams, unit types and size

Copied by script from the book's strategy. Lines that name a verse of 21:5-38 are left out.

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
