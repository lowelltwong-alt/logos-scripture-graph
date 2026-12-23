from mk import *
E=edges('10')
LAB="Copied words with a reading attached; nothing was counted or compared, so EXTRACTED (copied from a file) fits and MEASURED (counted or compared) does not."
rows=[
row(E,'M8-Heb-051','Heb.11.39-Heb.11.40',29,faults=[
 {"field":"boundary_rationale","text":"and χωρὶς ἡμῶν (rp:Heb.11.40) (MEASURED)","kind":"label","why":LAB,"fix":"(EXTRACTED), with the turn to us as INFERRED."},
 {"field":"boundary_evidence_refs","text":"(onset: the summing up, Καὶ οὗτοι πάντες, μαρτυρηθέντες) (MEASURED)","kind":"label","why":LAB,"fix":"(EXTRACTED)"},
 {"field":"boundary_evidence_refs","text":"(close: the turn to 'us', μὴ χωρὶς ἡμῶν τελειωθῶσιν) (MEASURED)","kind":"label","why":LAB,"fix":"(EXTRACTED)"}],
 note="Checked: G3140 at 11:2, 11:4, 11:5, 11:39; G2909 at 11:16, 11:35, 11:40; G2865 and G1860 together at 10:36 and 11:39; SBLGNT ⸀καὶ πάντες without οὗτοι; sign at 11:39; plan: P17 starts at 11:40/12:1 graded C and rival 12:3/12:4 recorded (strategy lines 156, 179-180); no RP pilcrow at 11:39/12:1; WEB paragraphs 11:39, 12:1; inf_toigaroun 12:1. Three label faults.",edges_v='right'),
row(E,'M8-Heb-052','Heb.12.1-Heb.12.3',32,faults=[
 {"field":"boundary_rationale","text":"12:1 begins Τοιγαροῦν καὶ ἡμεῖς (rp:Heb.12.1) (MEASURED)","kind":"label","why":LAB,"fix":"(EXTRACTED)"}],
 note="Checked: G5105 once (12:1) with Abbott-Smith 'an inferential particle'; endurance stem at 12:1, 12:2, 12:3; sin noun at 12:1 and 12:4; faint verb G1590 at 12:3 and 12:5; ἀναλογίσασθε V-ADM-2P; sign at 12:3 (εἰς αὐτὸν / ⸀ἑαυτοὺς); no RP pilcrow 12:1-12:4; WEB paragraphs 12:1, 12:3; hort_subj1pl at 12:1; change 38 matches strategy line 156 (P17 grade C). One label fault.",edges_v='right'),
row(E,'M8-Heb-053','Heb.12.4-Heb.12.11',34,faults=[
 {"field":"boundary_rationale","text":"The discipline stem stands in 7 of the 8 verses, 12:5 to 12:11 (MEASURED)","kind":"wording","why":"12:5 to 12:11 is seven verses, and the stem stands in all seven (recomputed); the count '7 of the 8' only fits 12:4-12:11, where 12:4 has none. The sentence names the wrong range for its own count.","fix":"The discipline stem stands in 7 of the 8 verses of 12:4 to 12:11, all of 12:5 to 12:11 (MEASURED)"},
 {"field":"lxx_vs_mt","text":"book_strategy_Heb.md names the text quoted at 12:5-12:6 as Proverbs 3 (REPORTED)","kind":"false","why":"book_strategy_Heb.md does not name Proverbs for 12:5-12:6; a case-insensitive search for Proverb, Prov and Pr 3 finds nothing, and its only mentions of 12:5 are as a citation-formula example and in the faint-stem tie and the 12:5-12:6 no-seam list. The REPORTED attribution is untrue, and the earlier wording 'taken to be Prov 3:11-12 (ASSUMED)' was the true one.","fix":"The text quoted at 12:5-12:6 is taken to be Prov 3:11-12 (ASSUMED)."}],
 note="Checked: παιδ- stem in 12:5-12:11 (all seven); G1590 at 12:3 and 12:5 only; ὑπομένετε V-PAI-2P in both editions; sign verses 12:7, 12:8, 12:9, 12:11; μέχρι/μέχρις; WEB paragraph 12:7; no pilcrow 12:4-12:12; strategy line 240 lists 12:5-12:6 for quotation extent but names no source. Two faults.",edges_v='right'),
row(E,'M8-Heb-054','Heb.12.12-Heb.12.13',31,faults=[
 {"field":"device_notes","text":"Abbott-Smith marks G3886 at 12:12 as Septuagint wording (REPORTED)","kind":"wording","why":"Abbott-Smith's entry gives 'παρειμένας χεῖρας, He 12:12 (LXX ἀνειμ-)', which says the Septuagint reads a different compound (ἀνειμ-), not that 12:12 is Septuagint wording.","fix":"Abbott-Smith notes that the Septuagint reads ἀνειμ- for this phrase (REPORTED)"}],
 note="Checked: ἀνορθώσατε V-AAM-2P, ποιήσατε V-AAM-2P, SBLGNT ⸀ποιεῖτε present; ἐκτραπῇ with Abbott-Smith 'to turn aside' and 'put out of joint' as the alternative; inf_dio at 12:12; sign at 12:13; RP pilcrow and WEB paragraph at 12:14; εἰρην- stem at 12:11 and 12:14; plan grade B for the 12:13/12:14 parent seam (P18 row). One wording fault.",edges_v='right'),
row(E,'M8-Heb-055','Heb.12.14-Heb.12.17',34,note="Checked: G1377 once (12:14) with Abbott-Smith 'seeking eagerly ... εἰρήνην, He 12:14, I Pe 3:11'; G3341 at 6:1, 6:6, 12:17 with Abbott-Smith 'after-thought, change of mind'; G4205 at 12:16 and 13:4; διώκετε V-PAM-2P, imperatives at 12:12-12:14; RP pilcrows 12:14, 12:18; WEB paragraphs 12:14, 12:18; signs and differences at 12:15, 12:16; strategy line 179 lists 12:16-12:17 among the warnings (change 40 true). True.",edges_v='right'),
]
changes=[
chg(38,'M8-Heb-052','right',"book_strategy_Heb.md line 156 (P17 grade C) and line 180","The strategy grades the 11:40/12:1 seam C; REPORTED through the strategy is right."),
chg(39,'M8-Heb-053','wrong',"case-insensitive search of book_strategy_Heb.md for Proverb, Prov, Pr 3","The after text says the strategy names the text at 12:5-12:6 as Proverbs 3 (REPORTED). The strategy names no source for 12:5-12:6. The after wording is untrue; restore 'taken to be Prov 3:11-12 (ASSUMED)'."),
chg(40,'M8-Heb-055','right',"book_strategy_Heb.md line 179","The strategy lists 6:4-6, 10:26-31 and 12:16-17 as warnings whose reception divides on apostasy and perseverance; the Reformed/Arminian split stays ASSUMED. Right."),
]
save('10',rows,changes)
