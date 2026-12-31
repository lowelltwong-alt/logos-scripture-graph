# KR7: records, file 1 of 10

## W7-004, Romans 12:9-12:13

Ids: public M8-Rom-063, part W7-004; this index keys it as W7-004 (from Rom/close/row_id_crosswalk.v1.json).
W7-004  Rom.12.9-Rom.12.13  confidence: medium_low  (full process, this checkout)
  hardness: 29 in Rom (score 4.869)
  signals: confidence 0.405, boundary_contested 0.6, objections 0.607, escalated 0.429, language 0.4, left_open 1.0

  WHY THIS UNIT (the writer's reason): Onset, near side: 12:8 ends the list of gifts (INFERRED). Onset, far side: 12:9 opens 'Ἡ ἀγάπη ἀνυπόκριτος' (rp:Rom.12.9), an asyndetic verbless heading on love, followed by participles (INFERRED); no RP pilcrow at 12:9 (EXTRACTED) and no inventory device (EXTRACTED). Interior: every verse 12:9-12:13 carries participle-like endings and no finite second-person form, and 12:10-12:13 each open with an article in the dative, as 'Τῇ φιλαδελφίᾳ' (rp:Rom.12.10) (MEASURED) [this lane's ending sweep over the RP skeleton, the form labels are INFERRED, the writer had no morphology layer]. Close: 12:13 ends 'τὴν φιλοξενίαν διώκοντες' (rp:Rom.12.13), in the last verse of the run 12:10-12:13, whose four verses each open on an article form in RP by the review's sweep (MEASURED), dative by form (INFERRED); the quoted clause itself is headed by an accusative article (INFERRED). Far side: 12:14 opens 'Εὐλογεῖτε τοὺς διώκοντας ὑμᾶς' (rp:Rom.12.14), a second-person imperative with a new object, those who persecute (INFERRED); 12:14 and 12:15 carry no nominative plural participle ending (MEASURED); the participles they do carry stand in oblique cases, an accusative at 12:14 and two genitives at 12:15 (INFERRED). Against the seam: the pursue stem of 12:13 returns at 12:14 as a catchword (MEASURED), so the two verses are linked (INFERRED).

  STRONGEST ALTERNATIVE REJECTED (the writer's): Rejected: one row for all of 12:9-12:21 (13 verses), reading the maxims as one series framed by the good stem at 12:9 and 12:21 (MEASURED) (INFERRED). Why rejected: §6 asks for a split at a text signal and the change of form at 12:14 is one (MEASURED); the frame is recorded as evidence for the parent, not against these rows (INFERRED). Also rejected: 12:9-12:16 as one row, since participles resume at 12:16 (MEASURED); the 12:14-15 imperatives and infinitives interrupt the run and are kept apart (INFERRED).

  WHAT WOULD CHANGE IT: UNAVAILABLE (step 11)

  THE RULING IN ITS OWN WORDS (step 11, disputes record; the longest reason given): Romans 12:9-21 is a string of short sayings with almost no joining words, so any break inside it is hard to prove. The writer cut it at 12:14 and at 12:17 and called the middle piece, 12:14-16, the least certain in this stretch. One reviewer asked the boss whether the second cut is too weak, because the theme of answering hostility starts at 12:14, "bless those who persecute you", and runs to the end at 12:21. The other reviewer found that the writer had said something untrue about the Greek verb forms, but did not attack the cuts. The boss corrected the false statement and kept both breaks. The reason was one word: one Greek word for "evil" stands in 12:17 and again in 12:21, and nowhere else in these thirteen verses (the "evil" of 12:9 is another Greek word), so it holds 12:17-21 together like a frame. The writer's own words remain true, that both readings are close.  Other rulings: steps 7, 8, 9, 10

  TRAIL
   1. writer, claude-opus-5-5 (as launched): wrote the first saved version
        span: Rom.12.9-Rom.12.13
        confidence: medium_low
        fields_that_differ_in_the_closed_unit: ["boundary_rationale"]
        (tied to this unit by: span overlap with the first saved version)
        -> sp_durable/Rom/writer/draft_rows_combined.jsonl L68
   2. L1, claude-opus-5-5: checked the unit
        checks: [{"step": "1 seam from both sides", "result": "Onset near side 12:8 ends the gifts, far side asyndetic 'Ἡ ἀγάπη ἀνυπόκριτος' (rp:Rom.12.9); close 12:13 'τὴν φιλοξενίαν διώκοντες' (rp:Rom.12.13), far side 'Εὐλογεῖτε τοὺς διώκοντας ὑμᾶς' (rp:Rom.12.14), with the diok- catchword weighed against (chk.py stem: 12:13, 12:14)."}, {"step": "2 devices", "result": "No family device in 12:9-12:13 (confirmed: no inventory formula lists 12:9-13). Participle sweep (chk.py): nominative plural participles in every verse 12:9-12:13; but 12:14 holds 'διώκοντας' (rp:Rom.12.14) and 12:15 'χαιρόντων' (rp:Rom.12.15), so the row's 'no participle ending' at 12:14-15 is false (finding L1-W7-001)."}, {"step": "3 voice extent", "result": "No quotation or interlocutor in 12:9-13."}, {"step": "4 citations and catenae", "result": "No citation in 12:9-13; the 12:19 citation lies in W7-006."}, {"step": "5 parents, typing, granularity, confidence", "result": "Inside P27; maxim_series per §6 (12:9-21); split at 12:13/12:14 rests on a form change (participles to finite imperative), a text signal; medium_low consistent with §7's 12:9-12:21 region."}, {"step": "6 disputed passages and reception", "result": "No disputed passage in 12:9-13."}, {"step": "7 quotations, tiers, unquoted runs", "result": "No sign or difference verse in 12:9-13 (pmarks); 12:14 neighbour disclosed; universals flags the 'carry no participle' claim, which the bytes contradict."}]
        -> sp_durable/Rom/review/landed/lens_L1_W7.json /rows_checked/3
   3. L2, claude-fable-5-2: checked the unit
        checks: [{"step": "1 Splices", "result": "6 Greek strings in the row's fields, each followed by its rp: or sbl: token; 6 of 6 are exact substrings of the cited verse line of Rom_rp.txt or Rom_sbl.txt (s04_analyze.py section 1); no Greek character stands outside such a quotation; span 12:9-12:13"}, {"step": "2 Witness differences", "result": "difference verses in the span (pmarks rp_sbl_differences): none; sign verses in the span (sbl_variant_sites): none, each listed in device_notes as a bare C:V; RP quotations at a difference verse whose skeleton does not stand word-bounded in the SBLGNT verse: 2 (at ['12:14']), each with an sbl: token for that verse in the row (s04_analyze.py sections 1-2). No verse of 12:9-12:13 is a difference verse or a sign site. The row's far-side quotation at 12:14, 'Εὐλογεῖτε τοὺς διώκοντας ὑμᾶς' (rp:Rom.12.14), ends on a pronoun SBLGNT lacks ('εὐλογεῖτε τοὺς ⸀διώκοντας' (sbl:Rom.12.14)); the row discloses that and the catchword it argues, the participle at word 2, stands in both."}, {"step": "3 Numbering and zones", "result": "span Rom.12.9-Rom.12.13 on the WEB face, 5 verses, inside P27; 6 distinct ref tokens, every one a verse of the book; the 1 sbl: tokens name verses SBLGNT prints (rom_lib.sbl_prints); nothing names 14:24-26 or 16:25"}, {"step": "4 The seam in Greek, from both sides", "result": "Opening edge 12:8/12:9: near side the list of gifts ends; far side 'Ἡ ἀγάπη ἀνυπόκριτος' (rp:Rom.12.9), asyndetic and verbless, then nominative
~ participles. The Greek bears the parent seam. Closing edge 12:13/12:14: near side 'τὴν φιλοξενίαν διώκοντες' (rp:Rom.12.13), a participle clause headed by an accusative, not a dative (finding L2-W7-003); far side 'Εὐλογεῖτε τοὺς διώκοντας' (rp:Rom.12.14), a finite imperative. The change from nominative participles to finite imperatives bears the seam; the shared lexeme at 12:13 word 7 and 12:14 word 2 tells against it, as the row says. 12:14 and 12:15 do carry participles, in oblique cases (finding L2-W7-001)."}, {"step": "5 Marks", "result": "pmarks_Rom.json bears every mark the row claims: RP pilcrow present at no verse claimed; RP pilcrow absent at ['12:9']; WEB paragraph start at no verse claimed; each pilcrow claim is tiered EXTRACTED and said to inform only, each WEB start is said to drive nothing, and no sign site is argued as a reading"}, {"step": "6 The lexical layer", "result": "s04_analyze.py section 5: every verse of 12:9-12:13 has nominative plural participles and no finite verb, in both witnesses (for example rom_parsing.v1.jsonl line 5411 (rp:Rom.12.9:3, parse_code V-PAP-NPM, tier REPORTED); rom_parsing.v1.jsonl line 5452 (rp:Rom.12.13:7, parse_code V-PAP-NPM, tier REPORTED)); 12:10-12:13 each open on a dative article (rom_parsing.v1.jsonl line 5417 (rp:Rom.12.10:0, parse_code T-DSF, tier REPORTED); rom_parsing.v1.jsonl line 5445 (rp:Rom.12.13:0, parse_code T-DPF, tier REPORTED)). 12:14 word 0 is a second-person plural imperative (rom_parsing.v1.jsonl line
~ 5453 (rp:Rom.12.14:0, parse_code V-PAM-2P, tier REPORTED); twin rom_parsing.v1.jsonl line 12592 (sbl:Rom.12.14:0, parse_code V-2PAD-P--, tier REPORTED)). The catchword: rom_lemma.v1.jsonl line 5452 (rp:Rom.12.13:7, lexeme_keys G1377, lemma tier REPORTED, strongs tier REPORTED); rom_lemma.v1.jsonl line 5455 (rp:Rom.12.14:2, lexeme_keys G1377, lemma tier REPORTED, strongs tier REPORTED); rom_concordance_by_lemma.v1.jsonl line 1606 (key G1377: book_occurrences rp count 5, sbl count 5 with link_tier INFERRED; in this part rp ['12:13', '12:14'], sbl ['12:13', '12:14']). The good lexeme at 12:9 and 12:21: rom_concordance_by_lemma.v1.jsonl line 1532 (key G0018: book_occurrences rp count 21, sbl count 21 with link_tier INFERRED; in this part rp ['12:2', '12:9', '12:21', '13:3', '13:3', '13:4'], sbl ['12:2', '12:9', '12:21', '13:3', '13:3', '13:4'])."}, {"step": "7 Tiers on Greek claims", "result": "12:9-12:14: the ending sweep is MEASURED with its form labels marked INFERRED in the bracket; two MEASURED statements go beyond the bytes: 'no participle ending' at 12:14-12:15 (finding L2-W7-001, DEFECT) and 'the last of the dative-headed run' for the accusative-headed clause of 12:13 (finding L2-W7-003, CONCERN). In strongest_rejected_alternative one claim on the good stem of 12:9 and 12:21 carries two tier words side by side, MEASURED then INFERRED; the stem count is the measured part (recorded here, no finding)."}]
        -> sp_durable/Rom/review/landed/lens_L2_W7.json /rows_checked/3
   4. L1, claude-opus-5-5: OBJECTED [L1-W7-001]
        kind: DEFECT
        tier: byte
        field: boundary_rationale
        exact_correction: {"field": "boundary_rationale", "old": "12:14 and 12:15 carry no participle ending (MEASURED)", "new": "12:14 and 12:15 carry no nominative plural participle ending (MEASURED)"}
        evidence: ["Rom_rp.txt Rom.12.14 holds the participle 'διώκοντας' (rp:Rom.12.14)", "Rom_rp.txt Rom.12.15 holds the participles 'χαιρόντων' (rp:Rom.12.15) and 'κλαιόντων' (rp:Rom.12.15)", "chk.py ending sweep over RP 12:9-12:21: nominative plural participles in every verse 12:9-12:13 and none in 12:14-12:15; substantival participle forms present in both 12:14 and 12:15", "run_validator_suite.py universals member flags the claim 'carry no participle' in this row"]
        -> sp_durable/Rom/review/landed/lens_L1_W7.json /findings/0
   5. L2, claude-fable-5-2: OBJECTED [L2-W7-001]
        kind: DEFECT
        tier: byte
        field: boundary_rationale
        exact_correction: {"field": "boundary_rationale", "old": "12:14 and 12:15 carry no participle ending (MEASURED)", "new": "12:14 and 12:15 carry no nominative plural participle ending (MEASURED); the participles they do carry stand in oblique cases, an accusative at 12:14 and two genitives at 12:15 (INFERRED)"}
        evidence: ["Row text: '12:14 and 12:15 carry no participle ending (MEASURED)'. Rom_rp.txt prints a participle in each verse.", "Rom_rp.txt Rom.12.14 word 2 (0-based): 'διώκοντας' (rp:Rom.12.14); rom_parsing.v1.jsonl line 5455 (rp:Rom.12.14:2, parse_code V-PAP-APM, tier REPORTED); its twin rom_parsing.v1.jsonl line 12594 (sbl:Rom.12.14:2, parse_code V--PAPAPM-, tier REPORTED): an accusative plural participle in both witnesses.", "Rom_rp.txt Rom.12.15 words 2 and 6: 'χαιρόντων' (rp:Rom.12.15) and 'κλαιόντων' (rp:Rom.12.15); rom_parsing.v1.jsonl line 5463 (rp:Rom.12.15:2, parse_code V-PAP-GPM, tier REPORTED); rom_parsing.v1.jsonl line 5467 (rp:Rom.12.15:6, parse_code V-PAP-GPM, tier REPORTED); twins rom_parsing.v1.jsonl line 12601 (sbl:Rom.12.15:2, parse_code V--PAPGPM-, tier REPORTED) and rom_parsing.v1.jsonl line 12604 (sbl:Rom.12.15:5, parse_code V--PAPGPM-, tier REPORTED): two genitive plural participles in both witnesses.", "s04_analyze.py section 5 (inputs Rom_rp.txt, Rom_sbl.txt, rom_lemma.v1.jsonl, rom_parsing.v1.jsonl): 12:14 participles = 1 (accusative plural), 12:15 participles = 2 (genitive plural), nominative plural participles in 12:14-12:15 = 0, in RP and in SBLGNT alike. The negative holds only for nominative participles, so the change of form the row argues at 12:13/12:14 survives; the sentence as written does not."]
        -> sp_durable/Rom/review/landed/lens_L2_W7.json /findings/0
   6. L2, claude-fable-5-2: OBJECTED [L2-W7-003]
        kind: CONCERN
        tier: tier
        field: boundary_rationale
        exact_correction: {"field": "boundary_rationale", "old": ", the last of the dative-headed run (MEASURED)", "new": ", an accusative-headed participle clause that follows the dative-headed clauses of 12:10-12:13 (INFERRED)"}
        evidence: ["Row text: 'Close: 12:13 ends ... , the last of the dative-headed run (MEASURED)'. The clause the row quotes there, 'τὴν φιλοξενίαν διώκοντες' (rp:Rom.12.13), is headed by an accusative article: rom_parsing.v1.jsonl line 5450 (rp:Rom.12.13:5, parse_code T-ASF, tier REPORTED); twin rom_parsing.v1.jsonl line 12589 (sbl:Rom.12.13:5, parse_code RA----ASF-, tier REPORTED).", "s06_flags.py (input lex_index.json, built by s04_analyze.py from rom_parsing.v1.jsonl): clause-initial words of RP 12:10-12:13, taken after each raised dot or full stop, are T-DSF, T-DSF (12:10); T-DSF, T-DSN, T-DSM (12:11); T-DSF, T-DSF, T-DSF (12:12); T-DPF, then T-ASF (12:13). The dative-headed run ends with the first clause of 12:13; the last clause before the 12:13/12:14 seam already leaves it, while keeping the nominative participle.", "The MEASURED tier therefore covers a statement the bytes and the pinned parse (tier REPORTED) do not bear for the quoted clause; the case label is a reading (section 8 rule 8)."]
        -> sp_durable/Rom/review/landed/lens_L2_W7.json /findings/2
   7. boss: ruled
        verdict: CONFIRM
        ruling: Rom/review/landed/ruling_PB_W7.json
        why: PB accepts part W7 (ACCEPT_WITH_CORRECTIONS), and the part replays to the reviewed bytes
        -> sp_durable/Rom/review/rom_boss_audit.v1.json /rows/62
   8. part_boss, claude-fable-5-2: ruled [L1-W7-001]
        disposition: correction
        reason: Upheld and re-measured: participle endings stand at 12:14 (one) and 12:15 (two), in oblique cases; only the nominative plural endings are absent there.
        ref: 1
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W7.json /rulings/0
   9. part_boss, claude-fable-5-2: ruled [L2-W7-001]
        disposition: correction
        reason: Same defect as L1-W7-001, confirmed from the staged parsings (one accusative participle at 12:14, two genitive participles at 12:15).
        ref: 1
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W7.json /rulings/10
  10. part_boss, claude-fable-5-2: ruled [L2-W7-003]
        disposition: correction
        reason: Upheld: the quoted clause of 12:13 is headed by an accusative, not a dative; the verse opens the fourth verse-initial article form of the run.
        ref: 2
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W7.json /rulings/12
  11. disputes record: stated its reason
        listed_because: ["Rom.12.14-Rom.12.16: confidence low", "Rom.12.17-Rom.12.21: confidence medium_low", "Rom.12.9-Rom.12.13: confidence medium_low", "a reviewer questioned the boundary or the reasons given for it"]
        escalation: The first reviewer handed the second cut to the boss as a possible merger of 12:14-21. The boss had already been asked, for the whole book, what kind of signal can carry a break inside this chain of sayings.
        ruling: {"by": "the judges named in the reason (claude-fable-5-2, as ordered)", "decision": "No boundary moved: 12:9-13, 12:14-16 and 12:17-21 stand, and so do their grades (12:14-16 low, the others fairly low).", "reason": "The class ruling (claude-fable-5-2) was that ‘a seam inside 12:9-12:21 needs a text signal of section 8 rule 3 measured from the bytes’, and that a frame counts when both ends are measured and ‘the stem stands nowhere else in the parent’. On that test the objection was dismissed: ‘the evil stem stands at 12:17 and 12:21 only within 12:9-12:21 in both witnesses’, so that the frame opens at the first verse of the passage and closes at its last. (An inclusio is a frame made by repeating a word at both ends.) The false claim was upheld as an error and rewritten.", "evidence": "Rom/review/landed/ruling_PB_W7.json; Rom/review/landed/ruling_TB_BOOK.json"}
        outcome: The boundary did not move. No boundary moved: 12:9-13, 12:14-16 and 12:17-21 stand, and so do their grades (12:14-16 low, the others fairly low). The text changed in two ways. The claim about participles now speaks only of the nominative plural forms. The account of 12:17 now says openly that “form does not mark the seam”.
        before_after: (part of the text of step 11, word for word)
        still_open: No numbered item was sent on for this boundary. The low grade is the mark of the doubt: a reader who finds the hostility theme a stronger signal than the "evil" frame would join 12:14-21.
        would_change_it: UNAVAILABLE
        story: Romans 12:9-21 is a string of short sayings with almost no joining words, so any break inside it is hard to prove. The writer cut it at 12:14 and at 12:17 and called the middle piece, 12:14-16, the least certain in this stretch. One reviewer asked the boss whether the second cut is too weak, because the theme of answering hostility starts at 12:14, "bless those who persecute you", and runs to the end at 12:21. The other reviewer found that the writer had said something untrue about the Greek verb forms, but did not attack the cuts. The boss corrected the false statement and kept both breaks. The reason was one word: one Greek word for "evil" stands in 12:17 and again in 12:21, and nowhere else in these thirteen verses (the "evil" of 12:9 is another Greek word), so it holds 12:17-21 together like a frame. The writer's own words remain true, that both readings are close.
        story_by: the lane that wrote Romans' disputes record (claude-opus-5-5), corrected after a fresh reader
        story_date: 2026-12-14
        (tied to this unit by: the verse the record names)
        -> sp_durable/Rom/disputes.json /entries/35
  12. low-confidence register: left open
        why_low_confidence: Against the seam: the pursue stem of 12:13 returns at 12:14 as a catchword (MEASURED), so the two verses are linked (INFERRED). Onset, near side: 12:8 ends the list of gifts (INFERRED). Recorded alternative: Rejected: one row for all of 12:9-12:21 (13 verses), reading the maxims as one series framed by the good stem at 12:9 and 12:21 (MEASURED) (INFERRED).
        (tied to this unit by: the passage this number meant in a saved rows file)
        -> low_confidence_register.jsonl L630
  13. specialist-review queue: left open
        why_frontier_review_needed: Rival reading on record: Why rejected: §6 asks for a split at a text signal and the change of form at 12:14 is one (MEASURED); the frame is recorded as evidence for the parent, not against these rows (INFERRED).
        concern_type: open_question_carried
        (tied to this unit by: the passage this number meant in a saved rows file)
        -> frontier_escalation_queue.jsonl L630
  14. risk feed: left open
        possible_downstream_risk: It shares seams with the adjacent units at Rom.12.3-Rom.12.8 and Rom.12.14-Rom.12.16, so moving either boundary moves two units. It sits inside a frame shared with 2 other units of this book. 2 questions on record name it, the widest of them classed one book. The review record names it together with 4 other units.
        (tied to this unit by: the passage this number meant in a saved rows file)
        -> atlas_candidate_feed.jsonl L630
  language mention (greek_witnesses_differ, device_notes): ...xims expected to yield low or medium_low rows (EXTRACTED) [book_strategy_Rom.md]. The neighbouring 12:14 is a difference verse: SBLGNT reads 'εὐλογεῖτε τοὺς ⸀διώκοντας' (sbl:Rom.12.14) at 12:14 where RP has 'Εὐλογεῖτε τοὺς διώκοντας ὑμᾶς' (rp:Rom.12.14) (MEASURED) [by slicing]; the ...
  language mention (word_form_challenged, step 10): ...Upheld: the quoted clause of 12:13 is headed by an accusative, not a dative; the verse opens the fourth verse-initial article form of the run....
  No separate step found for: cross_check, author_response, escalation, change, final_check, later_audit (it may still be recorded, for example in the disputes record)

