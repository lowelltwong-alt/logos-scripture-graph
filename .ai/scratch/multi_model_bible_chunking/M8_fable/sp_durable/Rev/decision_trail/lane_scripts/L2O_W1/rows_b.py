import json, sys
sys.path.insert(0, r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W1\work")
from common import *
br, sra, dn, refs, ltg = "boundary_rationale", "strongest_rejected_alternative", "device_notes", "boundary_evidence_refs", "literature_type_guess"
POS = "Only the part-of-speech label differs; no case, gender, number, person or mood decode conflicts. Both are cited and neither is chosen."
EK = S("rp", "1.12", 1, 1); KEK = S("rp", "1.12", 0, 1)
# ---------------------------------------------------------------- W1-005
r = "W1-005"
f = [
 F(10, r, br, "CONCERN", "row", [
   "The sentence that argues against the close counts the absence of an RP pilcrow at 1:12 beside the Greek. pmarks_Rev.json rp_paragraph_starts holds no 1:12, so the disclosure is true; its use as counter-evidence is the concern.",
   "Under this lens the absence of a mark is never counter-evidence; strategy §2 ruling 5 says a pilcrow informs and never decides. Strategy §8 rule 9 bars a conclusion from absence in terms only at a chapter's first verse, so the BOSS weighs it.",
   "The correction keeps the disclosure and gives the Greek argument its own tier; its place inside an EXTRACTED sentence also tiered a reading above INFERRED (strategy §8 rule 3)."],
   ", and there is no RP pilcrow at 1:12 according to pmarks_Rev.json (EXTRACTED).", " (INFERRED). There is no RP pilcrow at 1:12 according to pmarks_Rev.json (EXTRACTED)."),
 F(11, r, br, "CONCERN", "row", [
   f"rp:Rev.1.12 opens {S('rp','1.12',0,5)}; sbl:Rev.1.12 opens {S('sbl','1.12',0,4)}. The close 1:11/1:12 rests on this verse, and the row nowhere says that RP's second word is an adverb its secondary witness does not print.",
   f"{EK} (rp:Rev.1.12:1, ADV, REPORTED, no SBLGNT twin) is glossed as an adverb of place, there (G1563, Abbott-Smith and LSJ, REPORTED). That it looks back to a place already named, so that it ties 1:12 to 1:9-1:11 in RP alone, is this lane's reading (INFERRED).",
   "Strategy §8 rule 10 is not breached: the words the row quotes from 1:12 are contiguous and unsigned in SBLGNT. The row weighs evidence against the close and leaves this one piece out."],
   "the voice of 1:10 stays the object of the verb at 1:12",
   f"RP's {S('rp','1.12',0,2)} (rp:Rev.1.12), where SBLGNT prints {S('sbl','1.12',0,1)} (sbl:Rev.1.12) per Rev_sbl.txt (EXTRACTED), has an adverb of place that looks back, and the voice of 1:10 stays the object of the verb at 1:12"),
 F(12, r, br, "CONCERN", "wording", [
   "The RP pilcrow at 1:9, the row's front seam, is recorded (pmarks_Rev.json rp_paragraph_starts) and no conclusion from it is stated.",
   "Strategy §8 rule 9: disclose the mark on the first verse and say what you conclude from each separately. The rows W1-001 to W1-003 state it for their marks."],
   "RP pilcrow at 1:9 according to pmarks_Rev.json (EXTRACTED).", "RP pilcrow at 1:9 according to pmarks_Rev.json (EXTRACTED), and it agrees with the seam without deciding it (INFERRED)."),
 F(13, r, sra, "CONCERN", "tier", [
   "A person label is closed with EXTRACTED: book_strategy_Rev.md §8 rule 6 says that a first-person narrative verb is an end signal, and it does not say that 1:12 has one. Strategy §8 rule 3 makes the label INFERRED.",
   f"The wording is also loose: the verb is the third word of rp:Rev.1.12, after {KEK}, and the second of sbl:Rev.1.12."],
   "1:12 opens with a first-person narrative verb, an end signal", "1:12 returns to a first-person narrative verb (INFERRED), an end signal"),
]
obj = C(r, br, "the voice of 1:10 stays the object", "at 1:12")
lr = [
 L(r, br, C(r, br, "A first-person narrative verb follows in the same verse", "(rp:Rev.1.9)"), ["1.9:17"], "HOLDS"),
 L(r, br, C(r, br, "the legein form", "(rp:Rev.1.11)"), ["1.11:0"], "HOLDS", lemmas=["G3004"], strongs=True),
 L(r, br, C(r, br, "the command", "(rp:Rev.1.11)"), ["1.11:3"], "HOLDS"),
 L(r, br, C(r, br, "1:12 returns to first-person narrative", "(rp:Rev.1.12)"), ["1.12:2"], "HOLDS"),
 L(r, br, obj, ["1.12:3", "1.12:5"], "HOLDS"),
 L(r, refs, "the first-person narrative verb", ["1.12:2"], "HOLDS", idx=4),
 L(r, sra, C(r, sra, "1:12 makes the voice the object of the seer's turning", "(rp:Rev.1.12)"), ["1.12:2", "1.12:3", "1.12:5"], "UNAVAILABLE"),
 L(r, sra, "1:12 opens with a first-person narrative verb", ["1.12:2"], "HOLDS", "L2O-W1-013"),
 L(r, sra, "The two commands to write at 1:11 and 1:19", ["1.11:3", "1.19:0"], "HOLDS", lemmas=["G1125"], strongs=True),
]
save(r, [
 "Every Greek run is an exact, word-bounded substring of the verse and witness it cites: RP at 1:8 to 1:12 and the signed SBLGNT phrase at 1:10 (s02_bytes.py).",
 f"Sign verses 1:9 and 1:10 and the two difference verses are listed as the bytes have them. The seam words quoted from 1:9 and 1:10 are contiguous and unsigned in SBLGNT, and the order difference at 1:10 is disclosed with its signs. The words quoted from 1:12, a difference verse outside the span, are contiguous too, but the row does not say that SBLGNT prints 1:12 without {EK} (L2O-W1-011).",
 "Span 1:9-1:11 on the WEB face, offset zero; it opens at the parent seam 1:8/1:9 and crosses none; the standing clause is not touched.",
 f"Onset 1:8/1:9: no connective, {S('rp','1.9',0,1)} with a new name after {S('rp','1.8',19,20)}; the Greek bears it. Close 1:11/1:12: the speech ends on {S('rp','1.11',28,30)}, and 1:12 goes on with {KEK} and a first-person verb; the return to narrative bears the seam, while the conjunction and, in RP alone, the adverb bind it to what stands before. The Greek is divided, which medium fits.",
 "RP pilcrow at 1:9 disclosed (no stated conclusion, L2O-W1-012); none at 1:10, 1:11 or 1:12, disclosed; the absence at 1:12 is set among the evidence against the close (L2O-W1-010). The signs at 1:9 and 1:10 are kept apart from the pilcrows.",
 f"No WEB wording is quoted. At 1:12 the WEB has no word for {EK} (web:Rev.1.12 begins 'I turned to see the voice'), so a reader of the WEB cannot see the RP word the close has to carry. rev_web_departures.v1.json lists no place in 1:8-1:12.",
 "Person labels in boundary_rationale carry INFERRED, except the argument against the close, whose sentence ends on EXTRACTED (L2O-W1-010); one label in strongest_rejected_alternative stands under EXTRACTED (L2O-W1-013).",
 f"Nine claims: eight HOLDS and one UNAVAILABLE. {S('rp','1.12',2,2)} and {S('rp','1.9',17,17)} are 1st singular, both commands to write are 2nd singular imperatives, and {S('rp','1.11',0,0)} is a participle of G3004 in the genitive in both editions. {S('rp','1.12',5,5)} is accusative beside the infinitive {S('rp','1.12',3,3)}; that the voice is the object of the turning itself, and not of the infinitive, is syntax the layer does not carry.",
], lr, f, [ER(r, ["1.10:10", "1.10:13"], POS + " No claim of the row rests on either word's class.")])
# ---------------------------------------------------------------- W1-006
r = "W1-006"
f = [
 F(14, r, br, "DEFECT", "row", [
   f"rp:Rev.1.16 closes {S('rp','1.16',22,29)}, words the row itself quotes as its close. Their verb, rp:Rev.1.16:25, is V-PAI-3S (REPORTED, A:REV.csv) and its twin sbl:Rev.1.16:25 is V- 3PAI-S-- (REPORTED, B:87-Re-morphgnt.txt): a finite verb in both editions.",
   "So 1:13-1:16 do not run wholly in participles and verbless clauses. A sweep of the parse codes (s04_tokens.py) finds that one finite verb in RP and in SBLGNT between 1:13 and 1:16; the main clauses are as the row says, and its next statement, that the next first-person finite verb stands at 1:17, holds."],
   "in participles and verbless clauses, and the next", f"in participles and verbless clauses, with one finite verb, {S('rp','1.16',25,25)} (rp:Rev.1.16), in the comparison that ends the description, and the next"),
 F(15, r, br, "CONCERN", "row", [
   f"rp:Rev.1.12 opens {S('rp','1.12',0,2)}, not on a verb; sbl:Rev.1.12 opens {S('sbl','1.12',0,1)}. The onset warrant starts its quotation at the third word and says the verse opens with the verbs; the difference stands only in device_notes, where no bearing on the seam is stated.",
   f"{EK} (rp:Rev.1.12:1, ADV; G1563 there, of place, Abbott-Smith and LSJ; REPORTED) has no twin in SBLGNT. That it looks back to a place already named, and so tells in RP against a clean onset, is this lane's reading (INFERRED).",
   "Strategy §8 rule 10 is met by device_notes; the onset's first words are still owed to the argument, because the seam is read in RP."],
   "1:12 opens with first-person narrative verbs, ",
   f"1:12 opens on {KEK} (rp:Rev.1.12), an adverb after the conjunction that looks back to a place already named (INFERRED), and SBLGNT prints the verse without the adverb per Rev_sbl.txt (EXTRACTED). First-person narrative verbs follow, "),
 F(16, r, br, "CONCERN", "row", [
   "The confidence sentence gives as a reason that neither edge carries an RP mark. pmarks_Rev.json rp_paragraph_starts holds neither 1:12 nor 1:17, so the fact is right and already disclosed twice in the same field; strongest_rejected_alternative uses the same absence at 1:17 in favour of the rival.",
   "Under this lens the absence of a mark is never counter-evidence, and strategy §2 ruling 5 says a pilcrow informs and never decides. Strategy §8 rule 9 bars a conclusion from absence in terms only at a chapter's first verse, so the BOSS weighs it. The second reason carries the grade alone."],
   "Confidence is medium because neither edge carries an RP mark and both rest on a narrative verb (INFERRED).", "Confidence is medium because both edges rest on a narrative verb (INFERRED)."),
 F(17, r, br, "CONCERN", "tier", [
   "The sentence says that no morphology layer is staged. It was true when the row was written (strategy §8 rule 3 says the same); since then the original-language layer has been installed, and this part's extract gives every word of 1:12-1:17 a parse code at REPORTED (header line: 945 word rows, rev_words.v1.jsonl).",
   "Left in the row, the sentence is a denial that the staged files now contradict. The labels themselves may keep INFERRED as the row's own readings."],
   "No morphology layer is staged, so these grammatical labels are readings of the bytes (INFERRED).", "These grammatical labels are readings of the bytes (INFERRED)."),
 F(18, r, sra, "CONCERN", "tier", [
   "The sentence on why the rival is not taken joins a reading (the description closes before a new narrative verb) to a citation of book_strategy_Rev.md §8 rule 6 and closes both with EXTRACTED. The strategy states the rule and not the reading of 1:17.",
   "Strategy §8 rule 3: a grammatical label is INFERRED."],
   "and a new speaker's words begin at 1:17, and book_strategy_Rev.md", "and a new speaker's words begin at 1:17 (INFERRED), and book_strategy_Rev.md"),
]
pv = C(r, br, "1:13-1:16 describe what the seer saw", "verbless clauses")
lr = [
 L(r, br, C(r, br, "1:12 opens with first-person narrative verbs", "\u03c7\u03c1\u03c5\u03c3\u1fb6\u03c2 (rp:Rev.1.12)"), ["1.12:2", "1.12:12"], "HOLDS", "L2O-W1-015"),
 L(r, br, pv, ["1.13:9", "1.13:12", "1.14:7", "1.16:1", "1.16:17", "1.16:25"], "CONFLICTS", "L2O-W1-014"),
 L(r, br, "the next first-person finite verb stands at 1:17", ["1.12:12", "1.16:25", "1.17:2"], "HOLDS"),
 L(r, br, "a temporal clause and a first-person narrative verb of a new action", ["1.17:1", "1.17:2", "1.17:4"], "HOLDS", lemmas=["G3753"]),
 L(r, refs, "first-person narrative verbs", ["1.12:2", "1.12:12"], "HOLDS", idx=0),
 L(r, refs, "a first-person narrative verb of a new action", ["1.17:4"], "HOLDS", idx=3),
 L(r, sra, "a new narrative verb", ["1.17:4"], "HOLDS", "L2O-W1-018"),
 L(r, dn, "without the adverb", ["1.12:1"], "HOLDS", lemmas=["G1563"]),
 L(r, dn, "a difference of case in the noun", ["1.13:7", "sbl:Rev.1.13:6"], "HOLDS"),
]
save(r, [
 "Every Greek run is an exact, word-bounded substring of the verse and witness it cites: RP at 1:11, 1:12, 1:13, 1:16 and 1:17, and the two signed SBLGNT disclosures at 1:12 and 1:13 (s02_bytes.py). The WEB quotation stands in web:Rev.1.13.",
 f"Sign verses 1:12, 1:13, 1:15 and 1:16 and the same four difference verses are listed as the bytes have them; 1:14 has neither. The seam words of 1:12 and 1:16 are contiguous and unsigned in SBLGNT. The differences that touch quoted words are disclosed. Not described, and not owed under rule 10 because no RP words are quoted there: SBLGNT prints {S('sbl','1.13',3,4)} without the numeral and another form of the last adjective at 1:13, another participle form at 1:15, and another word order at 1:16.",
 "Span 1:12-1:16 on the WEB face, offset zero; both edges are row seams inside P03; the standing clause is not touched.",
 f"Onset 1:11/1:12: {KEK} and then the verb; the change back to narrative bears it, the conjunction and RP's adverb bind it back (L2O-W1-015). Close 1:16/1:17: the description ends on the comparison with {S('rp','1.16',25,25)}, and {S('rp','1.17',0,3)} resumes the seer's verb with a conjunction and a pronoun that points back to the figure. The Greek is close to neutral at the close; the new main verb {S('rp','1.17',4,4)} is its signal.",
 "No RP pilcrow from 1:12 to 1:17 (pmarks_Rev.json), all six disclosed by verse number; the four sign verses are kept apart from them. The absence is then used as a reason for the grade (L2O-W1-016).",
 f"The WEB quotation at 1:13 renders {S('rp','1.13',6,8)}, whose case difference the row discloses. Beyond the row's argument: web:Rev.1.12 has no word for {EK}, and web:Rev.1.13 says 'among the lamp stands' without RP's numeral, so at both places the WEB stands nearer SBLGNT; neither is a departure of person, number or speaker and rev_web_departures.v1.json lists none here.",
 "Labels carry INFERRED in boundary_rationale and device_notes; one reading stands under EXTRACTED (L2O-W1-018); the denial that a morphology layer is staged is out of date (L2O-W1-017).",
 f"Nine claims: eight HOLDS and one CONFLICTS. {S('rp','1.12',2,2)}, {S('rp','1.12',12,12)}, {S('rp','1.17',2,2)} and {S('rp','1.17',4,4)} are 1st singular indicatives in both editions; {S('rp','1.13',7,7)} is dative in RP and {S('sbl','1.13',6,6)} accusative in SBLGNT, two wordings and no parse disagreement; G3753 is a temporal particle (Abbott-Smith, REPORTED). The finite verb of 1:16 contradicts the description of 1:13-1:16 (L2O-W1-014).",
], lr, f, [ER(r, ["1.14:8", "1.14:11", "1.14:17", "1.15:6", "1.15:14", "1.16:22"], POS)])
# ---------------------------------------------------------------- W1-007
r = "W1-007"
old = C(r, sra, "and its opening words", "as its object (INFERRED)")
f = [
 F(19, r, sra, "CONCERN", "row", [
   f"The row rejects the rival 1:19/1:20 partly because {S('rp','1.20',0,1)} (rp:Rev.1.20) is the object of the command at 1:19. The layer reads both words as nominative in both editions: rp:Rev.1.20:0 T-NSN and rp:Rev.1.20:1 N-NSN (REPORTED, A:REV.csv), sbl:Rev.1.20:0 and sbl:Rev.1.20:1 nominative singular neuter (REPORTED, B:87-Re-morphgnt.txt). An object would be accusative.",
   f"The neuter form is the same in both cases, and the noun joined to it, {S('rp','1.20',12,14)} (rp:Rev.1.20:12 to 14, T-APF, A-NUI, N-APF), is accusative in both editions, so the object reading is possible; it is a reading the layer contradicts, and the row states no doubt (INFERRED).",
   "SBLGNT ends 1:19 with a full stop and RP with a raised dot, so SBLGNT's printing gives 1:19 no object at 1:20; the row does not say so, and punctuation is no evidence under strategy §8 rule 9.",
   "The rejection does not need the claim: no new speaker and no narrative verb stand at the head of 1:20."],
   old, f"and the speech begun at 1:17 runs on through its opening words {S('rp','1.20',0,1)} (rp:Rev.1.20) (INFERRED)"),
 F(20, r, br, "CONCERN", "row", [
   "pmarks_Rev.json: rp_paragraph_starts holds 1:9 and no later verse of chapter 1, nor 2:1; rp_paragraph_midverse holds 2:1 with offset 41, the index of the first letter after the commission clause (s02_bytes.py). RP's paragraph therefore runs from 1:9 through the commission clause of 2:1.",
   f"The row's end seam rests on that clause, {S('rp','2.1',0,6)} (rp:Rev.2.1), and the one RP mark near the seam stands after it. The row records the mark and draws no conclusion from it, nor lists it against the close.",
   "Strategy §8 rule 9: say what you conclude from each mark separately. Strategy §5 (P04) and §7 (1:20/2:1) name the mid-verse mark and rest the seam on the commission formula alone, so the parent seam stands."],
   "after the RP pilcrow mid-verse at 2:1 following pmarks_Rev.json (EXTRACTED).", "after the RP pilcrow mid-verse at 2:1 following pmarks_Rev.json (EXTRACTED). That mark stands inside 2:1, after the commission clause, so it lends the close no support (INFERRED)."),
]
lr = [
 L(r, br, "a temporal clause and a first-person narrative verb of a new action", ["1.17:1", "1.17:2", "1.17:4"], "HOLDS", lemmas=["G3753"]),
 L(r, br, C(r, br, "the legein form", "(rp:Rev.1.17)"), ["1.17:18"], "HOLDS", lemmas=["G3004"], strongs=True),
 L(r, br, C(r, br, "the speaker names himself in the first person", "(rp:Rev.1.17)"), ["1.17:21", "1.17:22"], "HOLDS"),
 L(r, br, C(r, br, "He renews the command to write", "(rp:Rev.1.19)"), ["1.11:3", "1.19:0"], "HOLDS", lemmas=["G1125"], strongs=True),
 L(r, br, "the speech begun at 1:17 runs on into 2:1 with no narrative verb between", ["1.18:4", "1.18:9", "1.18:17", "1.19:3", "1.19:6", "1.19:9", "1.20:6", "1.20:24", "1.20:32"], "UNAVAILABLE"),
 L(r, br, "the figure's first-person self-declaration", ["1.17:21", "1.17:22", "1.18:4", "1.18:9"], "HOLDS"),
 L(r, refs, "renews the command to write", ["1.19:0"], "HOLDS", lemmas=["G1125"], strongs=True, idx=2),
 L(r, sra, "1:20 opens with no new speaker and no narrative verb", ["1.20:0", "1.20:1"], "HOLDS"),
 L(r, sra, C(r, sra, "its opening words", "as its object"), ["1.20:0", "1.20:1"], "CONFLICTS", "L2O-W1-019"),
]
save(r, [
 "Every Greek run is an exact, word-bounded substring of the verse and witness it cites: RP at 1:16 to 1:20 and 2:1, and the two signed SBLGNT disclosures at 1:18 and 1:20 (s02_bytes.py). The recorded offset 41 is the index of the first letter after the commission clause in rp:Rev.2.1.",
 f"Sign verses 1:18, 1:19 and 1:20 and the difference verses 1:18 and 1:20 are listed as the bytes have them. RP's closing word at 1:18 and its relative at 1:20 ({S('rp','1.20',5,5)} against {S('sbl','1.20',5,5)}) are disclosed. The words quoted from 1:18 and 1:20 are contiguous and unsigned in SBLGNT. The commission words of 2:1 run across one sign at equal skeletons, and the row writes that site's content UNAVAILABLE.",
 "Span 1:17-1:20 on the WEB face, offset zero; it ends at the parent seam 1:20/2:1 and does not cross it; the standing clause is not touched.",
 f"Onset 1:16/1:17: {S('rp','1.17',0,4)}; a conjunction and a pronoun look back, the new main verb looks forward; near neutral in Greek. Close 1:20/2:1: {S('rp','1.20',29,32)} ends the explanation and 2:1 starts without a connective on a dative address, {S('rp','2.1',0,1)}, with the imperative later in the clause; the formula bears the seam, and the running speech tells against it, as the row says.",
 "No RP pilcrow from 1:17 to 1:20, disclosed; the mid-verse pilcrow inside 2:1 is disclosed with its offset, and no conclusion is drawn from it although it falls after the clause that carries the close (L2O-W1-020). Signs are kept apart from pilcrows.",
 "No WEB wording is argued from; the WEB footnote sites at 1:18 and 1:20 are disclosed as no evidence; rev_web_departures.v1.json lists no place from 1:17 to 2:1.",
 "Grammatical labels carry INFERRED; witness readings carry EXTRACTED with both files named; the echo of 1:19 in 4:1 carries REPORTED with the strategy named. No tier is raised.",
 f"Nine claims: seven HOLDS, one CONFLICTS ({S('rp','1.20',1,1)} nominative in both parses, against the object reading, L2O-W1-019) and one UNAVAILABLE (the layer does not tell narrative verbs from verbs inside speech, and 2:1 lies outside this part's extract). Finite verbs of 1:18-1:20 are first-person, second-person or third-person plural or singular forms inside the speech. RP's closing word at 1:18 has the code HEB and is not decoded here.",
], lr, f, [ER(r, ["1.17:1"], POS + " The row calls the clause temporal; the lexicon entries of G3753 support that under either label."), ER(r, ["1.18:7"], "Verb form against particle for one written form; no claim of the row rests on the choice. Both are cited and neither is chosen."), ER(r, ["1.17:9", "1.17:19"], POS)])
