import json, sys
sys.path.insert(0, r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W1\work")
from common import *
br, sra, dn, refs, ltg = "boundary_rationale", "strongest_rejected_alternative", "device_notes", "boundary_evidence_refs", "literature_type_guess"
POS = "Only the part-of-speech label differs; no case, gender, number, person or mood decode conflicts. Both are cited and neither is chosen."
# ---------------------------------------------------------------- W1-001
r = "W1-001"
lr = [
 L(r, br, C(r, br, "it ends on the reason clause", "(rp:Rev.1.3)"), ["1.3:17"], "HOLDS", lemmas=["G1063"]),
 L(r, br, C(r, br, "That clause answers the time words of the title verse", "(rp:Rev.1.1)"), ["1.1:16", "1.3:18", "1.3:19"], "HOLDS", lemmas=["G5034", "G2540", "G1451"]),
 L(r, br, C(r, br, "1:1-1:2 speak of the seer in the third person", "(rp:Rev.1.1)"), ["1.1:25", "1.2:1"], "HOLDS"),
 L(r, br, C(r, br, "1:4 names him as sender and addresses hearers in the second person", "(rp:Rev.1.4)"), ["1.4:0", "1.4:9"], "HOLDS"),
 L(r, br, "a change of person and addressee, and a closing reason clause", ["1.4:9", "1.3:17"], "HOLDS", lemmas=["G1063"]),
 L(r, refs, C(r, refs, "the beatitude ends on the reason clause", "(INFERRED)", 1), ["1.3:17"], "HOLDS", lemmas=["G1063"], idx=1),
]
save(r, [
 "Every Greek run of the row is an exact, word-bounded substring of the Rev_rp.txt verse it cites, at 1:1, 1:3 and 1:4 (s02_bytes.py).",
 "1:1, 1:2 and 1:3 carry no SBLGNT sign and no skeleton difference (recomputed with rev_lib.skeleton), as the row says. The 1:4 words it quotes from outside the span, at a difference verse, are contiguous and unsigned in SBLGNT: the difference there is RP's noun before the divine title, which the row does not quote.",
 "Span 1:1-1:3 on the WEB face, offset zero; every token names a verse on its face; the standing clause is not touched.",
 f"Close 1:3/1:4: the near side ends on the clause with the postpositive {S('rp','1.3',17,17)}; 1:4 starts without a connective on a nominative sender, {S('rp','1.4',0,0)}, with a dative address and then {S('rp','1.4',9,9)}. The Greek bears the seam. There is no onset seam: 1:1 is the book's first verse.",
 "pmarks_Rev.json rp_paragraph_starts holds 1:4 and none of 1:1, 1:2, 1:3: the row discloses all four, says the pilcrow at 1:4 agrees without deciding, and concludes nothing from 1:1 as a chapter's first verse.",
 "No WEB wording is quoted or argued from; rev_web_departures.v1.json lists no place in 1:1-1:4.",
 "Person, addressee and reason-clause labels carry INFERRED; inventory and mark claims carry EXTRACTED with the file named. No tier is raised.",
 f"Six claims, all HOLDS: {S('rp','1.2',1,1)} is 3rd singular in both editions, {S('rp','1.4',9,9)} is 2nd plural in the RP parse (the SBLGNT code gives no person for pronouns), and the lexicon entries give G1063 a causal sense, G2540 and G1451 a sense of time, and the adverbial phrase of 1:1 under G5034 as quickly, speedily, soon (Abbott-Smith, REPORTED).",
], lr, [], [ER(r, ["1.2:11"], POS)])
# ---------------------------------------------------------------- W1-002
r = "W1-002"
f = [
 F(1, r, sra, "DEFECT", "row", [
   f"rp:Rev.1.8 reads {S('rp','1.8',7,10)}; the layer gives the verb of that formula, rp:Rev.1.8:7, V-PAI-3S (REPORTED, A:REV.csv) and its twin sbl:Rev.1.8:7, V- 3PAI-S-- (REPORTED, B:87-Re-morphgnt.txt): third person in both editions.",
   f"The first person of rp:Rev.1.8 stands in {S('rp','1.8',0,1)} (rp:Rev.1.8:0 P-1NS, rp:Rev.1.8:1 V-PAI-1S), which is the saying and not the speech formula. The sibling rows W1-003 and W1-004 keep the two apart.",
   "The row uses the mislabelled signal against its rival 1:4-1:8; the rejection still stands on the correct description."],
   "the first-person speech formula of 1:8", "the first-person self-naming and the speech formula of 1:8"),
 F(2, r, dn, "DEFECT", "byte", [
   f"No field of W1-002 quotes an RP word of 1:5 as seam evidence. The row's one RP quotation from 1:5 is {S('rp','1.5',22,27)} (rp:Rev.1.5), in device_notes.",
   f"Those words are not contiguous in SBLGNT and meet two signs: sbl:Rev.1.5 prints {S('sbl','1.5',22,27)} (s02_bytes.py: sbl_contig=False, with the skeleton of rev_lib).",
   f"The seam words that do run across signs are the doxology words of 1:6: sbl:Rev.1.6 prints {S('sbl','1.6',16,20)} where the row's warrant quotes rp:Rev.1.6 {S('rp','1.6',16,20)}. The sentence omits 1:6."],
   "The RP words quoted at 1:4 and 1:5 as seam evidence stand contiguously and without a sign in SBLGNT's verses, per Rev_sbl.txt (EXTRACTED).",
   "The RP words quoted at 1:4 as seam evidence stand contiguously and without a sign in SBLGNT's verse, per Rev_sbl.txt (EXTRACTED). The doxology words quoted at 1:6 run across the paired signs there, per Rev_sbl.txt (EXTRACTED)."),
 F(3, r, br, "CONCERN", "row", [
   "pmarks_Rev.json rp_paragraph_starts holds 1:4, 1:8 and 1:9 in 1:1-1:20 and not 1:7 (s02_bytes.py); the row's confidence sentence gives that absence as a reason.",
   "Under this lens the absence of a mark is no counter-evidence; strategy §2 ruling 5 says a pilcrow informs and never decides, and §8 rule 9 orders the absence disclosed, which the row does in its own sentence. Strategy §8 rule 9 bars a conclusion in terms only at a chapter's first verse, so this is for the BOSS to weigh. The two open rivals carry the grade without it."],
   "Confidence is medium because the close has no RP mark and two rivals stay open (INFERRED).", "Confidence is medium because two rivals stay open (INFERRED)."),
]
lr = [
 L(r, br, "a fresh announcement about a third person", ["1.7:1"], "HOLDS"),
 L(r, refs, "a fresh third-person announcement", ["1.7:1"], "HOLDS", idx=3),
 L(r, sra, "the first-person speech formula of 1:8", ["1.8:7", "1.8:0", "1.8:1"], "CONFLICTS", "L2O-W1-001"),
 L(r, dn, "without the noun", ["1.4:13"], "HOLDS"),
 L(r, dn, C(r, dn, "The WEB, \u201cwashed us from our sins\u201d", "follows RP's verb here"), ["1.5:23"], "HOLDS", lemmas=["G3068"]),
]
save(r, [
 "Every Greek run is an exact, word-bounded substring of the verse and witness it cites: RP at 1:3, 1:4, 1:5, 1:6, 1:7, and the two SBLGNT disclosures at 1:4 and 1:5 with their signs kept (s02_bytes.py). The WEB quotation stands in web:Rev.1.5.",
 f"Sign verses 1:4, 1:5 and 1:6 are listed as the bytes have them; the skeletons differ at 1:4 and 1:5 and agree at 1:6, as the row says. The difference wordings at 1:4 ({S('rp','1.4',12,15)} against {S('sbl','1.4',12,14)}) and at 1:5 are disclosed, and the content of the 1:6 site is written UNAVAILABLE. The closing sentence on 1:4 and 1:5 does not fit the row's own quotations (L2O-W1-002).",
 "Span 1:4-1:6 on the WEB face, offset zero; no token is out of range; the standing clause is not touched.",
 f"Onset 1:3/1:4: nominative sender without a connective after the clause with {S('rp','1.3',17,17)}; the Greek bears it. Close 1:6/1:7: {S('rp','1.6',21,21)} ends the doxology and {S('rp','1.7',0,1)} follows without a connective, with a new third-person verb; the pronouns of 1:7 point back to the figure praised in 1:5-1:6, so the Greek bears the close but not strongly.",
 "RP pilcrow at 1:4 disclosed and weighed; 1:5, 1:6 and 1:7 have none and are disclosed. The signs are kept apart from the pilcrows. The absence at 1:7 is then used as a reason for the confidence (L2O-W1-003).",
 "The WEB follows RP's verb at 1:5, quoted and tiered REPORTED; rev_web_departures.v1.json lists no place in 1:4-1:6, and no WEB-only feature is offered as evidence.",
 "Readings carry EXTRACTED with both witness files named; the person label of 1:7 carries INFERRED; the device families carry EXTRACTED.",
 f"Five claims: four HOLDS ({S('rp','1.7',1,1)} 3rd singular; the word before the divine title at 1:4 a genitive noun; G3068 to wash), one CONFLICTS: the speech formula of 1:8 has a third-person verb in both editions.",
], lr, f, [])
# ---------------------------------------------------------------- W1-003
r = "W1-003"
old3 = ROWS[r][refs]; new3 = list(old3)
fs = S("rp", "1.8", 0, 6)
new3[3] = f"rp:Rev.1.8 [WARRANT-close:far] ALPHA_OMEGA {fs} in rev_device_inventory.json (EXTRACTED), in the first person with the speech formula {S('rp','1.8',7,10)} (INFERRED)"
f = [
 F(4, r, refs, "DEFECT", "tier", [
   f"Entry 4 tiers the person label and the speech formula {S('rp','1.8',7,10)} (rp:Rev.1.8) as EXTRACTED from rev_device_inventory.json. That file holds no such formula: s05_lex.py finds neither the accented words nor their skeleton anywhere in it. Its 1:8 keys are the alpha-and-omega forms, the divine title and the almighty title (s04_tokens.py).",
   "Strategy §8 rule 3: a grammatical label is a reading of the bytes and is INFERRED. The row's own boundary_rationale gives the same two facts the tier INFERRED."],
   old3, new3),
 F(5, r, sra, "CONCERN", "tier", [
   "The last sentence joins a reading (the change to the first person at 1:8 marks an end or a new voice) to a mark claim and closes both with one tier word, EXTRACTED from pmarks_Rev.json. pmarks_Rev.json records the pilcrow at 1:8 and nothing about person.",
   "Strategy §8 rule 3: a grammatical label is INFERRED."],
   "mark an end or a new voice, and RP sets a pilcrow at 1:8", "mark an end or a new voice (INFERRED), and RP sets a pilcrow at 1:8"),
]
lr = [
 L(r, br, "an announcement about a third person", ["1.7:1"], "HOLDS"),
 L(r, br, "1:8 turns to the first person", ["1.8:0", "1.8:1"], "HOLDS"),
 L(r, br, "the first-person turn with a speech formula in 1:8 after it", ["1.8:0", "1.8:1", "1.8:7"], "HOLDS"),
 L(r, br, "the verse speaks of a third person", ["1.7:1", "1.7:7"], "HOLDS"),
 L(r, refs, "a third-person announcement with no speech formula", ["1.7:1"], "HOLDS", idx=0),
 L(r, refs, "in the first person with the speech formula", ["1.8:0", "1.8:1", "1.8:7"], "HOLDS", "L2O-W1-004", idx=3),
 L(r, sra, C(r, sra, "their shared verb of coming would favour", "(rp:Rev.1.8)"), ["1.7:1", "1.8:18"], "HOLDS", lemmas=["G2064"], strongs=True),
 L(r, sra, "the change to the first person", ["1.8:0", "1.8:1"], "HOLDS", "L2O-W1-005"),
 L(r, dn, "no first-person self-naming", ["1.7:1", "1.7:6", "1.7:13", "1.7:15"], "HOLDS"),
 L(r, dn, C(r, dn, "which speaks in the first person plural", "(rp:Rev.1.6)"), ["1.6:2"], "HOLDS"),
 L(r, dn, "a saying that takes up the verb of coming", ["1.8:18"], "HOLDS", lemmas=["G2064"], strongs=True),
 L(r, ltg, "a double affirmation", ["1.7:23", "1.7:24"], "HOLDS", lemmas=["G3483", "G0281"]),
]
save(r, [
 "Every Greek run is an exact, word-bounded substring of its RP verse, at 1:6, 1:7 and 1:8 (s02_bytes.py).",
 "1:7 carries no SBLGNT sign and no skeleton difference, as the row says; the words it quotes from 1:6 and 1:8 are contiguous and unsigned in SBLGNT.",
 "Span 1:7-1:7 on the WEB face; a one-verse row with a warrant on both faces, as strategy §6 asks; the standing clause is not touched.",
 f"Onset 1:6/1:7: {S('rp','1.6',21,21)} before, {S('rp','1.7',0,1)} after, no connective and no speech-introducing form. Close 1:7/1:8: {S('rp','1.7',23,24)} before, {S('rp','1.8',0,1)} after, no connective and a change from third to first person. The Greek bears the close well and the onset moderately.",
 "No pilcrow at 1:7 and an RP pilcrow at 1:8 (pmarks_Rev.json), both disclosed; the row says the pilcrow at 1:8 agrees without deciding.",
 "No WEB wording is argued from; the WEB footnote site at 1:7 is disclosed as no evidence; rev_web_departures.v1.json lists no place at 1:7 or 1:8.",
 "boundary_rationale tiers its person labels INFERRED; entry 4 of boundary_evidence_refs and the last sentence of strongest_rejected_alternative put the same labels under EXTRACTED (L2O-W1-004, L2O-W1-005).",
 f"Twelve claims, all HOLDS: {S('rp','1.7',1,1)} 3rd singular, {S('rp','1.8',0,1)} 1st singular, {S('rp','1.6',2,2)} 1st plural in the RP parse, the two forms of coming under one number (G2064; INFERRED on the SBLGNT side), and the lexicon entries of G3483 and G0281 as words of affirmation (REPORTED). The speaker stays contested: no RP word of 1:7 has a first-person parse.",
], lr, f, [ER(r, ["1.7:0"], "Verb form against particle for one written form; no claim of the row rests on the choice. Both are cited and neither is chosen."), ER(r, ["1.7:23"], POS)])
# ---------------------------------------------------------------- W1-004
r = "W1-004"
old4 = ROWS[r][refs]; new4 = list(old4)
new4[0] = f"rp:Rev.1.8 [WARRANT-onset:near] ALPHA_OMEGA {fs} by rev_device_inventory.json (EXTRACTED), in the first person with the speech formula {S('rp','1.8',7,10)} inside the verse (INFERRED)"
f = [
 F(6, r, refs, "DEFECT", "tier", [
   f"Entry 1 tiers the person label and the speech formula {S('rp','1.8',7,10)} (rp:Rev.1.8) as EXTRACTED by rev_device_inventory.json. The file holds neither (s05_lex.py: accented words and skeleton both not found; s04_tokens.py: its 1:8 keys are the alpha-and-omega forms, the divine title and the almighty title).",
   "Strategy §8 rule 3: a grammatical label is INFERRED. The second sentence of the row's boundary_rationale gives the formula the tier INFERRED."],
   old4, new4),
 F(7, r, br, "CONCERN", "tier", [
   "The first sentence closes the person label and the device hit with one tier word, EXTRACTED by rev_device_inventory.json, which records the ALPHA_OMEGA hit at 1:8 and no person.",
   "Strategy §8 rule 3: a grammatical label is INFERRED."],
   "1:8 opens in the first person, ", "1:8 opens in the first person (INFERRED), "),
 F(8, r, sra, "CONCERN", "tier", [
   "The second sentence closes the change of grammatical person and the speech formula with EXTRACTED by pmarks_Rev.json, which records the pilcrow at 1:8 and nothing about person or formula.",
   "Strategy §8 rule 3: a grammatical label is INFERRED."],
   "carries its own speech formula, and RP sets a pilcrow at 1:8", "carries its own speech formula (INFERRED), and RP sets a pilcrow at 1:8"),
 F(9, r, br, "CONCERN", "wording", [
   "pmarks_Rev.json rp_paragraph_starts holds 1:8 and 1:9. The row says what it concludes from 1:8 (it bears on 1:7/1:8) and only records the pilcrow at 1:9, the mark on its end seam.",
   "Strategy §8 rule 9: disclose the mark on the verse after the last and say what you conclude from each separately."],
   "and RP sets a pilcrow at 1:9 by pmarks_Rev.json (EXTRACTED).", "and RP sets a pilcrow at 1:9 by pmarks_Rev.json (EXTRACTED), which agrees with the seam without deciding it (INFERRED)."),
]
lr = [
 L(r, br, "1:8 opens in the first person", ["1.8:0", "1.8:1"], "HOLDS", "L2O-W1-007"),
 L(r, br, "speaks of its subject in the third person", ["1.7:1"], "HOLDS"),
 L(r, br, "a new first-person self-naming that begins narrative", ["1.9:0", "1.9:17"], "HOLDS"),
 L(r, br, "a turn to the first person with a speech formula", ["1.8:0", "1.8:1", "1.8:7"], "HOLDS"),
 L(r, refs, C(r, refs, "first-person", "inside the verse", 0), ["1.8:0", "1.8:1", "1.8:7"], "HOLDS", "L2O-W1-006", idx=0),
 L(r, sra, C(r, sra, "joined by the verb of coming", "(rp:Rev.1.8)"), ["1.7:1", "1.8:18"], "HOLDS", lemmas=["G2064"], strongs=True),
 L(r, sra, "1:8 changes the grammatical person", ["1.7:1", "1.8:0", "1.8:1"], "HOLDS", "L2O-W1-008"),
 L(r, ltg, "divine first-person self-declaration with a speech formula", ["1.8:0", "1.8:1", "1.8:7"], "HOLDS"),
]
save(r, [
 "Every Greek run is an exact, word-bounded substring of its RP verse, at 1:7, 1:8 and 1:9 (s02_bytes.py).",
 f"1:8 carries no SBLGNT sign and no skeleton difference, as the row says. {S('rp','1.9',0,1)}, quoted from the difference verse 1:9, is contiguous and unsigned in SBLGNT.",
 "Span 1:8-1:8 on the WEB face; a one-verse row with a warrant on both faces; it ends at the parent seam 1:8/1:9 and does not cross it; the standing clause is not touched.",
 f"Onset 1:7/1:8: {S('rp','1.7',23,24)} before, {S('rp','1.8',0,1)} after, a change of person without a connective; the Greek bears it. Close 1:8/1:9: the saying ends on {S('rp','1.8',19,20)} and 1:9 starts without a connective on {S('rp','1.9',0,1)}, a second first-person pronoun with another name; the Greek bears it.",
 "RP pilcrows at 1:8 and 1:9 (pmarks_Rev.json) are both disclosed, and the row places the mark at 1:8 rightly between 1:7 and 1:8. It draws no stated conclusion from the mark at 1:9 (L2O-W1-009).",
 "No WEB wording is argued from; the WEB footnote sites at 1:8 are disclosed as no evidence; rev_web_departures.v1.json lists no place at 1:8.",
 "Person labels stand under EXTRACTED in three fields (L2O-W1-006, L2O-W1-007, L2O-W1-008); the remaining labels carry INFERRED and the device and mark claims EXTRACTED.",
 f"Eight claims, all HOLDS: {S('rp','1.8',0,1)} 1st singular and {S('rp','1.8',7,7)} 3rd singular in both editions, G2064 at both verbs of coming. The speaker, God, rests on {S('rp','1.8',7,10)}, whose subject is nominative in both parses.",
], lr, f, [])
