from mk import *
E=edges('08')
rows=[
row(E,'M8-Heb-036','Heb.10.5-Heb.10.10',30,note="Checked: G2307 at 10:7, 10:9, 10:10; G4983 at 10:5, 10:10; G4376 at 10:5, 10:8, 10:10, 10:14, 10:18; G2178 at 7:27, 9:12, 10:10 with Abbott-Smith; participle λέγων (10:8) and finite εἴρηκεν (10:9); inventory inf_dio 10:5, cit_legei 10:5, cit_legon 10:8, cit_eireken 10:9, lex_hapax 10:10; sign sites 10:8, 10:9, 10:10; no RP pilcrow at 10:5/10:11; WEB paragraphs 10:8, 10:11; strategy line 100 REPORTS the 10:5 divergence from the Hebrew of the psalm, as the lxx_vs_mt says. True.",edges_v='right'),
row(E,'M8-Heb-037','Heb.10.11-Heb.10.14',28,note="Checked: G1336 at 7:3, 10:1, 10:12, 10:14 with Abbott-Smith 'continually'; G5048 at 10:1 and 10:14; skeleton runs 10:13~1:13 = 3 and 10:12~8:1 = 4 (recomputed); no citation family in 10:11-10:14; ὑποπόδιον N-ASN (RP) vs nominative (SBLGNT); sign site 10:12; strategy line 94 names Psalm 110:1 at 1:13 (changes 32-34 true and correctly labelled); no RP pilcrow at 10:11 or 10:15; WEB paragraph 10:11. True.",edges_v='right'),
row(E,'M8-Heb-038','Heb.10.15-Heb.10.18',30,note="Checked: G0859 at 9:22 and 10:18; G4376 list; longest skeleton runs 10:16~8:10 = 9 (RP and SBLGNT), 10:17~8:12 = 12 (RP) and 4 (SBLGNT) (recomputed; change 36 true); heart/mind order reversed vs 8:10 in both; WEB gives a linking clause before 10:17 that neither Greek has; ἀδελφοί N-VPM; προειρηκέναι V-RAN vs εἰρηκέναι; sign sites 10:15-10:17; RP pilcrow at 10:19; WEB paragraphs 10:18, 10:19 and mid-verse 10:16; strategy names Jeremiah 31. True.",edges_v='right'),
row(E,'M8-Heb-039','Heb.10.19-Heb.10.25',38,note="Checked: G3954 at 3:6, 4:16, 10:19, 10:35 with Abbott-Smith; G4334 seven verses and Abbott-Smith 'of approaching God' at 10:1, 22; G3671 at 3:1, 4:14, 10:23; G2722 at 3:6, 3:14, 10:23; G1457 at 9:18, 10:20; G1997 at 10:25 and 2Th 2:1 (the layer's NT set A count is MEASURED, so the label is right); hortatory 10:22-10:24 and next at 12:1; warn_blepete 10:25; echontes_oun 4:14/10:19; strategy line 202 names 10:22 in baptismal debates; pilcrows 10:19, 10:26; WEB paragraphs 10:19, 10:24, 10:26; 10:22 a difference verse with no sign; present subjunctive 1P forms. True.",edges_v='right'),
]
S="book_strategy_Heb.md line 94 (Psalm 110: 110:1 at 1:13), line 95 (Jeremiah 31)"
changes=[
chg(32,'M8-Heb-037','right',S,"The substrate-signal line now says 'allusion to the words quoted at 1:13' (INFERRED) without naming the psalm; right."),
chg(33,'M8-Heb-037','right',S,"Strategy line 94 names Psalm 110:1 at 1:13, so '(REPORTED)' is true and the echo itself stays INFERRED."),
chg(34,'M8-Heb-037','right',"RP 10:12-10:13 and 1:13","'Earlier quotation that 10:12-10:13 echo' is INFERRED, not MEASURED, since the echo is a reading; the relabel is right."),
chg(35,'M8-Heb-038','right',S,"Strategy line 95 names Jeremiah 31 for 8:8-12 and 10:16-17; REPORTED is the right tier."),
chg(36,'M8-Heb-038','right',"skeleton-run recomputation on RP and SBLGNT","9, 9, 12 and 4 recomputed and match; the new wording is MEASURED and true."),
]
save('08',rows,changes)
