# Everything reviewer 2 wrote on this part. It was written on an earlier wording; judge it against the wording above (1 of 2)

## Reviewer 2, finding L2-W2-001
id: L2-W2-001
row_id: W2-001
field: device_notes
kind: DEFECT
tier: row
- evidence:
  - pmarks_Rom.json rp_sbl_differences and sbl_variant_sites both list Rom.2.16, the verse before the span (s3.py text).
  - W2-001 boundary_rationale rests its onset on the RP wording of 2:16 and quotes it through the names: Rom_rp.txt Rom.2.16 ends 'κατὰ τὸ εὐαγγέλιόν μου, διὰ Ἰησοῦ χριστοῦ'.
  - Rom_sbl.txt Rom.2.16 ends 'διὰ ⸂Χριστοῦ Ἰησοῦ⸃': the skeleton of the row's quotation does not stand in SBLGNT 2:16, while the skeleton of 'κατὰ τὸ εὐαγγέλιόν μου' does (s5.py section B; build.py assert).
  - The row carries no sbl:Rom.2.16 token and names 2:16 neither as a difference verse nor as a sign site (s5.py section C: 'sbl token for that verse in row: False'). Strategy section 8 rule 5 asks for the SBLGNT reading wherever an argument rests on wording at a difference verse. The difference is the order of the two names; the close on the gospel phrase stands in both witnesses, so no seam moves.
- exact_correction:
  field: device_notes
  old: SBLGNT sign verse in the span, as a bare location: 2:17 (EXTRACTED).
  new: SBLGNT sign verse in the span, as a bare location: 2:17 (EXTRACTED). Before the span, 2:16 is a difference verse and a sign site (EXTRACTED): the onset quotes RP διὰ Ἰησοῦ χριστοῦ (rp:Rom.2.16) where SBLGNT reads διὰ ⸂Χριστοῦ Ἰησοῦ⸃ (sbl:Rom.2.16), the names in the other order (EXTRACTED), which moves no seam (INFERRED).

## Reviewer 2, finding L2-W2-002
id: L2-W2-002
row_id: W2-002
field: confidence
kind: CONCERN
tier: row
- evidence:
  - The onset seam 2:24/2:25 is shared with W2-001, whose device_notes hold that row below medium in part because 'the far seam rests on a gar-linked change of subject'; W2-002 opens on that same seam and is graded medium.
  - Greek at the onset, Rom_rp.txt Rom.2.25 'Περιτομὴ μὲν γὰρ': the third word is the conjunction gar in both witnesses (rom_parsing.v1.jsonl lines 915, 8116, REPORTED), which ties 2:25 to what precedes.
  - The second person singular runs on across the seam: 2:25 holds two 2nd-singular subjunctives and a 2nd-singular genitive pronoun, and 2:27 a 2nd-singular accusative pronoun 'σὲ' (rom_parsing.v1.jsonl lines 919, 924, 927, 955, REPORTED codes V-PAS-2S, V-PAS-2S, P-2GS, P-2AS).
  - For the seam: the noun for circumcision stands first in the letter at 2:25 (rom_concordance_by_lemma.v1.jsonl lines 356, book_occurrences.rp refs begin Rom.2.25, MEASURED there; s5.py section B finds the stem in no verse of 1:1-2:24 in either witness), and the citation formula ends 2:24.
  - So the Greek connective and the person tell against this seam and one new noun tells for it; the two rows weigh the same seam differently in their confidence.
exact_correction: null
no_correction_reason: The remedy is a judgment between the two rows' grades (lower W2-002, or state in W2-002 why the weak onset does not cap it); the bytes do not fix which.

## Reviewer 2, finding L2-W2-003
id: L2-W2-003
row_id: W2-003
field: boundary_rationale
kind: CONCERN
tier: row
- evidence:
  - The last second-person-singular form before 3:1 is 'σὲ' at Rom_rp.txt Rom.2.27 (rom_parsing.v1.jsonl lines 955, 8156, REPORTED code P-2AS; SBLGNT twin line 8156 agrees in case and number).
  - s5.py section D, census of RP parse codes: 2nd-singular forms stand in 2:17, 2:18, 2:19, 2:21, 2:22, 2:23, 2:25 and 2:27, and in none of 2:28, 2:29, 3:1, 3:2 or 3:3. The person changes at 2:27/2:28, inside row W2-002, and 2:28-29 and 3:1 are alike in the third person.
  - At the seam 2:29/3:1 itself no addressee changes, so the closure kind that convention C1 asks the 3:1 onset to name (3:1 is in cal_no_onset.verses_web) is not located at this seam. What closes 2:29 in the Greek is the antithesis and the sentence end, which the row also names. The refs entry for rp:Rom.3.1 repeats 'after an addressee change' under the tier EXTRACTED.
- exact_correction:
  field: boundary_rationale
  old: The unit before 3:1 has closed with an addressee change: the second-person singular of 2:17-27 gives way to a third-person question about the Jew and circumcision (INFERRED).
  new: The unit before 3:1 has closed on that antithesis; the addressee change lies inside it, where the second-person singular of 2:17-27 gives way to the third person at 2:28, and the question of 3:1 about the Jew and circumcision continues in the third person (INFERRED).

## Reviewer 2, finding L2-W2-004
id: L2-W2-004
row_id: W2-003
field: boundary_rationale
kind: CONCERN
tier: tier
- evidence:
  - Rom_rp.txt Rom.3.4 holds the formula 'καθὼς γέγραπται' at words 11-12 and the quoted words after it to the end of the verse; rom_device_inventory.json lists kathos_gegraptai and me_genoito at Rom.3.4 in both witnesses (s3.py dev), which is what EXTRACTED covers.
  - No staged file marks where the quotation ends. That it ends with the verse is read from the Greek: the quotation is in the second person singular (rom_parsing.v1.jsonl lines 1056, 1060, 1062, 1066, REPORTED) and 3:5 resumes in the first person plural, 'Εἰ δὲ ἡ ἀδικία ἡμῶν' (rom_parsing.v1.jsonl lines 1071, 1076, REPORTED codes P-1GP and V-FAI-1P).
  - The extent claim is an inference set under EXTRACTED (strategy section 8 rule 8). The neighbouring part's row W3-001 tiers the same kind of claim '[for the formula; extent (INFERRED)]'.
- exact_correction:
  field: boundary_rationale
  old: , so the citation ends with the verse (EXTRACTED)
  new:  (EXTRACTED); that the quotation runs to the end of the verse is read from the first person plural that resumes at 3:5 (INFERRED)

## Reviewer 2, finding L2-W2-005
id: L2-W2-005
row_id: W2-004
field: boundary_rationale
kind: CONCERN
tier: tier
- evidence:
  - The same extent claim as in L2-W2-004, on the same verse: the me genoito and the formula at Rom.3.4 are EXTRACTED from rom_device_inventory.json; the end of the quotation at the verse end is read from the change of person at 3:5 (rom_parsing.v1.jsonl lines 1071, 1076, REPORTED) and is in no staged list.
- exact_correction:
  field: boundary_rationale
  old: answered the question before it and the citation ends with that verse (EXTRACTED)
  new: answered the question before it (EXTRACTED) and the citation is read as ending with that verse (INFERRED)

## Reviewer 2, finding L2-W2-006
id: L2-W2-006
row_id: W2-007
field: device_notes
kind: CONCERN
tier: tier
- evidence:
  - The device_notes tier two reception statements REPORTED and name no source: the two readings of the genitive at 3:22 and 3:26, and three readings of 'ἱλαστήριον' (rp:Rom.3.25) as propitiation, expiation and the mercy seat.
  - What the pinned lexical layer reports for that word (rom_concordance_by_lemma.v1.jsonl lines 493, key G2435, lexicon entries tier REPORTED): Abbott-Smith and TBESG give 'propitiatory', LSJ gives 'propitiatory' and, as its sense II, 'the mercy-seat'; the string 'expiat' occurs in none of the three entries (s6.py).
  - A lexicon sense is that lexicon's claim about the word; it does not report which tradition reads the verse which way. The strategy's own disposition for this target tiers the genitive's reading INFERRED and names propitiation and expiation only. So REPORTED here stands on no named source, and 'expiation' and the split by tradition have no staged source at all.
exact_correction: null
no_correction_reason: The honest tier depends on which source the campaign admits for reception statements (the strategy's rule 7 list, a lexicon line, or none); that is the BOSS's call, and the replacement prose cannot be grounded in the bytes by this lane.

## Reviewer 2, finding L2-W2-007
id: L2-W2-007
row_id: W2-007
field: device_notes
kind: CONCERN
tier: wording
- evidence:
  - The premise is out of date against the pinned lexical layer: for 'πίστεως Ἰησοῦ χριστοῦ' at Rom.3.22 both witnesses' parsing rows give the genitive (rom_parsing.v1.jsonl lines 1291, 1292, 1293, 8492, 8493, 8494), and for the phrase at Rom.3.26 likewise (rom_parsing.v1.jsonl lines 1372, 1373, 8570, 8571); every one of these parse fields carries tier REPORTED, and the twins agree in case, gender and number.
  - The conclusion stands: a parse gives the case and never the genitive's sense, so UNAVAILABLE is the right tier for the sense. TOOLKIT.md line 255 still carries the same sentence about morphology, so the row copied a pinned statement that the lexical layer has since overtaken; no fact about the seam changes.
- exact_correction:
  field: device_notes
  old: No morphology layer is staged, so the genitive's sense is not measurable here (UNAVAILABLE).
  new: Both witnesses' parsing gives the genitive case (REPORTED); no staged layer gives the genitive's sense, which is not measurable here (UNAVAILABLE).

## Reviewer 2, finding L2-W2-008
id: L2-W2-008
row_id: W2-008
field: device_notes
kind: CONCERN
tier: tier
- evidence:
  - The device_notes state that reception of 3:28 is divided between justification by faith alone and works of law as markers of covenant identity, tiered REPORTED, and name no source.
  - No reception source is staged (strategy section 11: 'no apparatus, version or reception source staged'), and the pinned lexical outputs report word senses, not the reception of a verse. The strategy's disposition for this target says only that the 3:28 reception item is metadata. The neighbouring claim in the same field, that neither witness prints a word for 'alone' at 3:28, is reproduced by this lane (s5.py section B: the stem is in neither skeleton of 3:28 and stands at 3:29).
exact_correction: null
no_correction_reason: As in L2-W2-006: which tier an unsourced reception statement may carry is the BOSS's ruling, and no replacement can be grounded in the bytes.

## Reviewer 2, finding L2-W2-009
id: L2-W2-009
row_id: W2-008
field: boundary_rationale
kind: CONCERN
tier: row
- evidence:
  - Rom_rp.txt Rom.3.27 opens 'Ποῦ οὖν'; its second word is the inferential conjunction in both witnesses (rom_parsing.v1.jsonl lines 1375, 8573, lemma and part of speech REPORTED), and the two twins align.
  - The lens tests an inferential first as a conclusion of the row before: the question about boasting is drawn from the period 3:21-26. The row's onset account gives only the turn to question and answer, and W2-007 cites the same particle as a reason for the seam; neither records it as evidence against the seam, though the merge rival is listed in the refs.
  - The same particle heads the inner steps at 3:28 (RP only) and 3:31 (rom_concordance_by_lemma.v1.jsonl lines 335, book_occurrences.rp refs in chapter 3: 3:1, 3:9, 3:27, 3:28, 3:31), so in this parent it marks steps of one argument as well as its onset.
- exact_correction:
  field: boundary_rationale
  old: and two further questions on which law (INFERRED).
  new: and two further questions on which law (INFERRED). Against the seam, the oun of 3:27 draws the question from the period before it (INFERRED).

## Reviewer 2, notes on the steps for W2-001
row_id: W2-001
- checks:
  [1]
    step: 1 Splices
    result: 18 Greek runs, each bound to the rp: or sbl: token that follows it (or leads its refs entry), each an exact substring of that verse line in Rom_rp.txt or Rom_sbl.txt; 0 misses (build.py, same method as s5.py)
  [2]
    step: 2 Witness differences
    result: pmarks: sign verse in 2:17-2:24 is 2:17 only, equal to the row's bare list; difference verse in the span is 2:17 only, disclosed with sbl: quotes for the opening (RP 'Ἴδε', SBLGNT '⸂Εἰ δὲ⸃') and for the article before the law noun. The verse before the span, 2:16, is a difference verse whose RP wording the onset quotes with no SBLGNT disclosure: finding L2-W2-001.
  [3]
    step: 3 Numbering and zones
    result: span Rom.2.17-Rom.2.24 on the WEB face; every ref token is web:, rp: or sbl: inside chapters 2-4; 0 tokens name 14:24, 14:25, 14:26 or 16:25 (build.py)
  [4]
    step: 4 The seam in Greek, from both sides
    result: Onset 2:16/2:17: 2:16 ends a sentence in both witnesses. 2:17 opens with an imperative form in RP (rom_parsing.v1.jsonl lines 817: code V-2AAM-2S, lemma headword of key G2396) and with two conjunctions in SBLGNT (rom_parsing.v1.jsonl lines 8018, 8019); those tokens have no twin. Both witnesses then print the 2nd-singular nominative pronoun and a 2nd-singular verb (rom_parsing.v1.jsonl lines 818, 820, 8020, 8022; twins agree in person and number, and the voice labels differ by scheme only). The Greek bears the seam on the address, as the row says, not on the particle. Close 2:24/2:25: the formula ends 2:24 in both witnesses; 2:25 has gar and keeps the second person singular, which tell against, and its first noun is new to the letter, which tells for (see L2-W2-002). Interior 2:21: its inferential is the first of that lemma in the letter (rom_concordance_by_lemma.v1.jsonl lines 335, first RP ref Rom.2.21), resuming the list.
  [5]
    step: 5 Marks
    result: pmarks: RP pilcrow at 2:17 and none at 2:25; WEB paragraph start at 2:17 and none at 2:25; SBLGNT sign site at 2:17. All three match the row, are kept apart, and the pilcrow is said to inform only.
  [6]
    step: 6 The lexical layer
    result: The row calls the RP opening word an interjection at INFERRED; the parsing output reports it as a verb, imperative 2nd singular (rom_parsing line 817, REPORTED). A label at INFERRED is not a finding. The teacher link 2:20/2:21 joins two lemmas of one stem (rom_lemma.v1.jsonl lines 853, 868, 872: keys G1320 and G1321), which the row words as a stem link at INFERRED.
  [7]
    step: 7 Tiers on Greek claims
    result: The MEASURED sweep (circumcision in none of 2:17-2:24, 8 verses) is reproduced: s5.py finds the stem in 0 of the 8 verses in RP and in SBLGNT. The citation formula at 2:24 is in the inventory for both witnesses and ends the verse in the bytes. Grammatical labels are at INFERRED.

## Reviewer 2, notes on the steps for W2-002
row_id: W2-002
- checks:
  [1]
    step: 1 Splices
    result: 18 Greek runs, each bound to the rp: or sbl: token that follows it (or leads its refs entry), each an exact substring of that verse line in Rom_rp.txt or Rom_sbl.txt; 0 misses (build.py, same method as s5.py)
  [2]
    step: 2 Witness differences
    result: pmarks: sign verse and difference verse in 2:25-2:29 are both 2:26 only, equal to the row's list; the two forms of the negative are disclosed with rp: and sbl: quotes and carry no seam. 2:24 and 3:1 are not difference verses.
  [3]
    step: 3 Numbering and zones
    result: span Rom.2.25-Rom.2.29 on the WEB face; every ref token is web:, rp: or sbl: inside chapters 2-4; 0 tokens name 14:24, 14:25, 14:26 or 16:25 (build.py)
  [4]
    step: 4 The seam in Greek, from both sides
    result: Onset 2:24/2:25: gar (rom_parsing lines 915, 8116) and the continuing second person singular tell against; the new noun tells for: finding L2-W2-002. Close 2:29/3:1: 2:29 ends a sentence in both witnesses on an ouk ... alla antithesis; 3:1 opens 'Τί οὖν' in both witnesses (rom_parsing.v1.jsonl lines 1002, 1003, 8203, 8204; ti_oun_any, a DIATRIBE_QUESTION member, both witnesses). Tested as a conclusion, the inferential draws the question from 2:25-29, and the circumcision noun of 2:25-29 returns in 3:1 (rom_concordance_by_lemma line 356); the Greek bears the seam as a question that looks back, which is how the row states it.
  [5]
    step: 5 Marks
    result: pmarks: no RP pilcrow at 2:25 or 3:1; WEB paragraph start at 3:1 and none at 2:25. Both match the row; the WEB start is said not to be weighed.
  [6]
    step: 6 The lexical layer
    result: The row's 'addressee runs from 2:17 to 2:27' matches the parse census: 2nd-singular forms at 2:25 (rom_parsing lines 919, 924, 927) and 2:27 (line 955), none in 2:26, 2:28 or 2:29.
  [7]
    step: 7 Tiers on Greek claims
    result: The MEASURED punctuation claim at 2:27 is reproduced: the last character is U+003B in Rom_rp.txt and U+002E in Rom_sbl.txt (s5.py). The DIATRIBE_QUESTION at 3:1 is EXTRACTED from the inventory; labels are at INFERRED.

## Reviewer 2, notes on the steps for W2-003
row_id: W2-003
- checks:
  [1]
    step: 1 Splices
    result: 20 Greek runs, each bound to the rp: or sbl: token that follows it (or leads its refs entry), each an exact substring of that verse line in Rom_rp.txt or Rom_sbl.txt; 0 misses (build.py, same method as s5.py)
  [2]
    step: 2 Witness differences
    result: pmarks: sign verses in 3:1-3:4 are 3:2 and 3:4, equal to the row's list; the one difference verse, 3:4, is disclosed (the verb form in the quotation, and the sign before the formula). The words the close rests on at 3:4, the me genoito and the formula, stand in SBLGNT on the skeleton. 3:3 is not in rp_sbl_differences, as the row says, and the punctuation difference it reports there is in the bytes (SBLGNT sets a question mark after the second word).
  [3]
    step: 3 Numbering and zones
    result: span Rom.3.1-Rom.3.4 on the WEB face; every ref token is web:, rp: or sbl: inside chapters 2-4; 0 tokens name 14:24, 14:25, 14:26 or 16:25 (build.py)
  [4]
    step: 4 The seam in Greek, from both sides
    result: Onset 2:29/3:1: as under W2-002; the row's claim that the unit before closed with an addressee change is mislocated: finding L2-W2-003. Close 3:4/3:5: 3:4 holds the answer and the quotation to its end; 3:5 opens 'Εἰ δὲ ἡ ἀδικία ἡμῶν' with de (rom_parsing.v1.jsonl lines 1068, 8269) in the first person plural. The stem link the row records across this seam joins two lemmas (rom_lemma.v1.jsonl lines 1056, 1073: keys G1344 at 3:4 and G1343 at 3:5). The Greek bears the seam weakly: a continuative connective and a word link against, a change of person and a new conditional for; the row grades medium and keeps the merge as its rival.
  [5]
    step: 5 Marks
    result: pmarks: no RP pilcrow at 3:1 or 3:5; WEB paragraph starts at 3:1 and 3:5; sign site at 3:2 in the refs. All match; the row says the seam stands without the WEB starts.
  [6]
    step: 6 The lexical layer
    result: The only 2nd-singular forms in 3:1-3:8 are the four inside the quotation at 3:4 (rom_parsing lines 1056, 1060, 1062, 1066). The SBLGNT lemma row for the verb of saying at 3:5 carries contested_keys (rom_lemma line 8277) and is used here for no meaning.
  [7]
    step: 7 Tiers on Greek claims
    result: ti_gar at 3:3 is a formula of the inventory outside the DIATRIBE_QUESTION members, and 3:3 is in the strategy's sweep list (section 2), so 'outside the family (EXTRACTED)' holds. The citation-extent claim is tiered above its evidence: finding L2-W2-004.

## Reviewer 2, notes on the steps for W2-004
row_id: W2-004
- checks:
  [1]
    step: 1 Splices
    result: 18 Greek runs, each bound to the rp: or sbl: token that follows it (or leads its refs entry), each an exact substring of that verse line in Rom_rp.txt or Rom_sbl.txt; 0 misses (build.py, same method as s5.py)
  [2]
    step: 2 Witness differences
    result: pmarks: sign verse and difference verse in 3:5-3:8 are both 3:7 only, equal to the row's list; the connective difference is disclosed with rp: and sbl: quotes and the row says its inner rival turns on it. 3:4, the verse before, is a difference verse from which the row quotes nothing.
  [3]
    step: 3 Numbering and zones
    result: span Rom.3.5-Rom.3.8 on the WEB face; every ref token is web:, rp: or sbl: inside chapters 2-4; 0 tokens name 14:24, 14:25, 14:26 or 16:25 (build.py)
  [4]
    step: 4 The seam in Greek, from both sides
    result: Onset 3:4/3:5: as under W2-003. Close 3:8/3:9: 3:8 ends a sentence in both witnesses on the verdict clause. 3:9 opens 'Τί οὖν' in RP and 'Τί οὖν' in SBLGNT, the same bytes, each followed by a question mark (ti_oun_bare, both witnesses); the verbs after it are first person plural in both (rom_parsing.v1.jsonl lines 1142, 1143, 1146, 8343, 8344, 8347). Tested as a conclusion, the bare inferential question draws from 3:1-8, which is the single-parent rival the row and the strategy record; the seam is graded C and the row is medium_low.
  [5]
    step: 5 Marks
    result: pmarks: no RP pilcrow at 3:5; RP pilcrow at 3:9; WEB paragraph starts at 3:5 and 3:9. All match; the pilcrow is said to inform only.
  [6]
    step: 6 The lexical layer
    result: The connective at 3:7 is gar in RP and de in SBLGNT, tokens with no twin (rom_parsing lines 1098, 8299), which agrees with the row's disclosure. The inventory lists no formula at 3:7 or 3:8 in either witness (s3.py dev), as the row says.
  [7]
    step: 7 Tiers on Greek claims
    result: The MEASURED dash claim is reproduced: two hyphen dashes in Rom_rp.txt at 3:5 and two at 3:8, none in Rom_sbl.txt (s5.py). The citation-extent claim carried over from 3:4 is tiered above its evidence: finding L2-W2-005.

## Reviewer 2, notes on the steps for W2-005
row_id: W2-005
- checks:
  [1]
    step: 1 Splices
    result: 17 Greek runs, each bound to the rp: or sbl: token that follows it (or leads its refs entry), each an exact substring of that verse line in Rom_rp.txt or Rom_sbl.txt; 0 misses (build.py, same method as s5.py)
  [2]
    step: 2 Witness differences
    result: pmarks: sign verses in 3:9-3:18 are 3:11 and 3:12, equal to the row's list; the one difference verse, 3:12, is disclosed as a spelling difference. 3:11 differs in accent only (skeletons equal), so it is rightly not called a difference.
  [3]
    step: 3 Numbering and zones
    result: span Rom.3.9-Rom.3.18 on the WEB face; every ref token is web:, rp: or sbl: inside chapters 2-4; 0 tokens name 14:24, 14:25, 14:26 or 16:25 (build.py)
  [4]
    step: 4 The seam in Greek, from both sides
    result: Onset 3:8/3:9: as under W2-004. The closure the row names for C1 is the me genoito at 3:6, two verses before the close; the row adds the verdict of 3:8 and holds the row at medium_low under the C grade. 3:9 ends on a comma in both witnesses and 3:10 begins with the formula, so 3:9-10 is one sentence, as the row says. Close 3:18/3:19: 3:18 ends a sentence in both witnesses; 3:19 opens 'Οἴδαμεν δὲ', a perfect indicative first person plural with de in both witnesses (rom_parsing.v1.jsonl lines 1234, 1235, 8435, 8436), after nine verses with no first person. The Greek bears the seam by person and connective, with a backward reference in the clause on what the law says.
  [5]
    step: 5 Marks
    result: pmarks: RP pilcrows at 3:9 and 3:19; WEB paragraph starts at 3:9 and 3:19; sign site at 3:11 in the refs. All match; both pilcrows are said to inform only, and no seam falls inside 3:10-3:18.
  [6]
    step: 6 The lexical layer
    result: The SBLGNT lemma row of the opening verb of 3:19 carries contested_keys (rom_lemma line 8435); its person and number agree with the RP twin and nothing here rests on its key.
  [7]
    step: 7 Tiers on Greek claims
    result: kathos_gegraptai at 3:10 and ti_oun_bare at 3:9 are in the inventory for both witnesses. ho_nomos_legei at 3:19 has family 'citation' in the formulae list and is not among family_members CITATION; the row's words 'of the citation family' match the formula's own field (see unresolved_uncertainty).

## Reviewer 2, notes on the steps for W2-006
row_id: W2-006
- checks:
  [1]
    step: 1 Splices
    result: 10 Greek runs, each bound to the rp: or sbl: token that follows it (or leads its refs entry), each an exact substring of that verse line in Rom_rp.txt or Rom_sbl.txt; 0 misses (build.py, same method as s5.py)
  [2]
    step: 2 Witness differences
    result: pmarks: 3:19 and 3:20 are neither sign sites nor difference verses, as the row states; the two witnesses' skeletons are equal in both verses (s3.py text).
  [3]
    step: 3 Numbering and zones
    result: span Rom.3.19-Rom.3.20 on the WEB face; every ref token is web:, rp: or sbl: inside chapters 2-4; 0 tokens name 14:24, 14:25, 14:26 or 16:25 (build.py)
  [4]
    step: 4 The seam in Greek, from both sides
    result: Onset 3:18/3:19: as under W2-005. Close 3:20/3:21: 3:20 ends a sentence in both witnesses on a gar clause; 3:21 opens 'Νυνὶ δὲ' in both witnesses (rom_parsing.v1.jsonl lines 1273, 1274, 8474, 8475; nyni_de in the inventory for both), the adverb's first use in the letter (rom_concordance_by_lemma.v1.jsonl lines 478, first RP ref Rom.3.21, MEASURED there), and the phrase for God's righteousness stands in RP at 1:17, 3:21 and 3:22 and in no verse between (s5.py). The Greek bears the seam.
  [5]
    step: 5 Marks
    result: pmarks: RP pilcrow at 3:19 and none at 3:21; WEB paragraph starts at 3:19 and 3:21. Both match the row.
  [6]
    step: 6 The lexical layer
    result: The causal conjunction opening 3:20 is one lemma in both witnesses (rom_lemma lines 1258, 8459); the row's reading of 3:20 as the conclusion is a label at INFERRED.
  [7]
    step: 7 Tiers on Greek claims
    result: NYNI_DE at 3:21 and the A grade are EXTRACTED from the inventory and the strategy table; the no-mark statement is EXTRACTED from pmarks; nothing is tiered above its evidence.

## Reviewer 2, notes on the steps for W2-007
row_id: W2-007
- checks:
  [1]
    step: 1 Splices
    result: 29 Greek runs, each bound to the rp: or sbl: token that follows it (or leads its refs entry), each an exact substring of that verse line in Rom_rp.txt or Rom_sbl.txt; 0 misses (build.py, same method as s5.py)
  [2]
    step: 2 Witness differences
    result: pmarks: sign verses and difference verses in 3:21-3:26 are 3:22, 3:25 and 3:26, equal to the row's lists; each is disclosed with rp: and sbl: quotes. The RP-only phrase the rationale quotes at 3:22 is disclosed beside it. 3:20 and 3:27 are not difference verses.
  [3]
    step: 3 Numbering and zones
    result: span Rom.3.21-Rom.3.26 on the WEB face; every ref token is web:, rp: or sbl: inside chapters 2-4; 0 tokens name 14:24, 14:25, 14:26 or 16:25 (build.py)
  [4]
    step: 4 The seam in Greek, from both sides
    result: Onset 3:20/3:21: as under W2-006; the row itself says the onset follows a concluding statement and not a listed closure kind, and the Greek agrees (no me genoito, citation end or doxology at 3:20; the catena ended at 3:18). Close 3:26/3:27: 3:26 ends a sentence in both witnesses. The dependence the row claims inside 3:21-26 is in the parses of both witnesses: a nominative plural participle opens 3:24 and an accusative singular masculine relative opens 3:25 (rom_parsing.v1.jsonl lines 1314, 8512, 1326, 8524). 3:27 opens with an inferential question: see L2-W2-009.
  [5]
    step: 5 Marks
    result: pmarks: no RP pilcrow at 3:21 or 3:27; WEB paragraph starts at 3:21 and 3:27; WEB footnote at 3:25. All match the row.
  [6]
    step: 6 The lexical layer
    result: The genitive phrases at 3:22 and 3:26 are genitive in both witnesses' parsing: finding L2-W2-007. The word at 3:25 is a noun under an adjectival lemma in RP's parsing and an adjective in SBLGNT's (rom_parsing.v1.jsonl lines 1330, 8528); case, gender and number agree, the row makes no part-of-speech claim, and the lemma forms differ by edition convention only. Lexicon senses for its key: finding L2-W2-006.
  [7]
    step: 7 Tiers on Greek claims
    result: Two reception statements are tiered REPORTED with no source: finding L2-W2-006. The WEB quotation at 3:22 passed the suite's web_quotes member; marks and differences are EXTRACTED from pmarks.

## Reviewer 2, notes on the steps for W2-008
row_id: W2-008
- checks:
  [1]
    step: 1 Splices
    result: 30 Greek runs, each bound to the rp: or sbl: token that follows it (or leads its refs entry), each an exact substring of that verse line in Rom_rp.txt or Rom_sbl.txt; 0 misses (build.py, same method as s5.py)
  [2]
    step: 2 Witness differences
    result: pmarks: sign verses and difference verses in 3:27-3:31 are 3:28, 3:29, 3:30 and 3:31, equal to the row's lists; each is disclosed with rp: and sbl: quotes, the connective at 3:28 among them (the must-fail case of C5 is met). 4:1, the verse after, is disclosed as a difference verse; the words quoted from 3:26, the verse before, stand in SBLGNT.
  [3]
    step: 3 Numbering and zones
    result: span Rom.3.27-Rom.3.31 on the WEB face; every ref token is web:, rp: or sbl: inside chapters 2-4; 0 tokens name 14:24, 14:25, 14:26 or 16:25 (build.py)
  [4]
    step: 4 The seam in Greek, from both sides
    result: Onset 3:26/3:27: the inferential is not recorded as evidence against the seam: finding L2-W2-009. Close 3:31/4:1: 3:31 holds its question and the me genoito in both witnesses, and the verb after it is one lemma in two forms (rom_lemma.v1.jsonl lines 1433, 8630). The phrase 'διὰ τῆς πίστεως' that ends 3:30 returns in 3:31 in both witnesses (SBLGNT 'διὰ τῆς πίστεως' and 'διὰ τῆς πίστεως'; s5.py), which ties 3:31 back to 3:30 and tells against the rival seam 3:30/3:31. 4:1 opens 'Τί οὖν ἐροῦμεν' in both witnesses, and the patriarch's name stands first in the letter at 4:1 in both (s5.py). The Greek bears the 3:31/4:1 seam from both sides, and W3-001 names the same two signals.
  [5]
    step: 5 Marks
    result: pmarks: no RP pilcrow at 3:27, 3:31 or 4:1; WEB paragraph starts at 3:27, 3:31 and 4:1. All match; the row says the WEB start at 3:31 coincides with the rival seam and is not weighed.
  [6]
    step: 6 The lexical layer
    result: The 3:28 connective is the inferential in RP and gar in SBLGNT, tokens with no twin (rom_parsing.v1.jsonl lines 1390, 8588); the 3:30 conjunctions are two lexemes, keys G1897 and G1512 (rom_lemma.v1.jsonl lines 1409, 8606); the word opening 3:29 is the disjunctive particle in both (rom_parsing.v1.jsonl lines 1397, 8595). Each agrees with the row.
  [7]
    step: 7 Tiers on Greek claims
    result: The MEASURED claim that neither witness prints a word for 'alone' at 3:28 is reproduced (s5.py). 3:27 and 3:31 are in the strategy's sweep list of question forms; ME_GENOITO at 3:31 and ti_oun_eroumen at 4:1 are in the inventory. The reception statement on 3:28 is tiered REPORTED with no source: finding L2-W2-008.
