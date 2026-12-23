from mk import *
E=edges('07')
rows=[
row(E,'M8-Heb-028','Heb.8.1-Heb.8.6',28,note="Checked by script: quotes in verse; G3549 at 7:11 and 8:6 only with Abbott-Smith 'to be furnished with laws' / 'to ordain by law, enact'; G2774 8:1 'the chief point'; G3316 at 8:6, 9:15, 12:24 and G1242 in the same three verses; G1242 at 8:6, 8:8-8:10; SBLGNT 8:4 opens εἰ μὲν ⸀οὖν like 7:11; sign sites 8:2, 8:4, 8:6; inventory inf_kephalaion_de 8:1, inf_hothen 8:3, nyni_de 8:6, no citation family at 8:5; no RP pilcrow at 8:1/8:7; WEB paragraphs 8:1, 8:7. Exod 25:40 not named by the strategy, so ASSUMED is right. True.",edges_v='right'),
row(E,'M8-Heb-029','Heb.8.7-Heb.8.13',29,note="Checked: G4413 at 8:7, 8:13, 9:1; G2537 8:8, 8:13, 9:15; G3822 1:11, 8:13 with Abbott-Smith 'abrogate' note; Abbott-Smith μέμφομαι lists αὐτούς / αὐτοῖς at 8:8; shared RP 4-grams with 10:16 = 8 and 10:17 = 9 (recomputed); strategy line 95 names Jeremiah 31; inventory cit_legei 8:8-8:10, cit_legon 8:11; sign sites 8:8, 8:11, 8:12, 9:1; WEB footnotes 8:8, 8:11; WEB paragraphs 8:7, 8:13, 9:1. True.",edges_v='right'),
row(E,'M8-Heb-030','Heb.9.1-Heb.9.5',31,note="Checked: parse of κατεσκευάσθη V-API-3S (9:2) and κατεσκευασμένων V-RPP-GPN (9:6); Εἶχεν imperfect, εἰσίασιν present; G2680 at 9:2 and 9:6; G1345 at 9:1 and 9:10 with Abbott-Smith 'an ordinance' for both; RP lacks no kai vs SBLGNT (RP has καὶ); Εἶχεν/Εἶχε; Χερουβὶμ/Χερουβὶν; sign sites 9:1, 9:3; no RP pilcrow at 9:1/9:6; WEB paragraphs 9:1, 9:6, footnote 9:1. Change 31 (high to medium) fits the confidence_reason, which names the 9:1-9:10 frame as the remaining doubt. True.",edges_v='right'),
row(E,'M8-Heb-031','Heb.9.6-Heb.9.10',33,note="Checked: δηλοῦντος V-PAP-GSN at 9:8; καθ' ὃν R-ASM vs ⸀ἣν RR-ASF; δικαιώμασιν N-DPN vs ⸀δικαιώματα N-NPN; παντός A-GSN (RP) vs A-GSM (SBLGNT); G4633 at 9:8, 9:11; G4893 at 9:9, 9:14; G4561 at 9:10, 9:13; G5048 at 9:9, 10:1, 10:14 with Abbott-Smith 'of persons' listing 9:9, 10:1, 14; RP pilcrow at 9:11, not at 9:6; WEB paragraphs 9:6, 9:11; inventory lex_hapax and lex_archiereus at 9:7; sign sites 9:9, 9:10. True.",edges_v='right'),
]
S="book_strategy_Heb.md lines 94-95 (Psalm 110 and Jeremiah 31 entries)"
changes=[
chg(27,'M8-Heb-028','right',"book_strategy_Heb.md (no Exod 25:40 named; grep Exod)","The strategy names no source for 8:5, so 'taken to be Exod 25:40 (ASSUMED)' is the right tier."),
chg(28,'M8-Heb-028','right',"same","Same relabelling in lxx_vs_mt, consistent with the device_notes; right."),
chg(29,'M8-Heb-029','right',S,"Line 95 names Jeremiah 31 at 8:8-12; the verse range 31-34 is not named, so ASSUMED is right."),
chg(30,'M8-Heb-029','right',S,"Same attribution in lxx_vs_mt, true to line 95."),
chg(31,'M8-Heb-030','right',"row 030 confidence_reason","medium agrees with the stated remaining doubt (9:1-9:10 frame, G1345 at 9:1 and 9:10); right."),
]
save('07',rows,changes)
