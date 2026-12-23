from mk import *
E=edges('06')
rows=[
row(E,'M8-Heb-024','Heb.7.15-Heb.7.19',30,note="Checked: G0450 at 7:11 and 7:15 only; perfection stem at 7:11 (G5050), 7:19, 7:28; G3728 at 7:20 (twice), 7:21, 7:28; G1785 at 7:5, 7:16, 7:18, 9:19; G0115 at 7:18, 9:26 with Abbott-Smith 'a disannulling, setting aside'; περισσότερον RP nominative (A-NSN-C), SBLGNT accusative; μαρτυρεῖ active vs μαρτυρεῖται passive; signs 7:16, 7:17; no pilcrow at 7:15/7:20; WEB paragraph 7:18; strategy chain Ps 110:4 5:6 to 7:21. True. Medium_low fits: both edges are close, and the writer states the rivals.",edges_v='right'),
row(E,'M8-Heb-025','Heb.7.20-Heb.7.22',27,note="Checked: Abbott-Smith G3745 'correlat. of τοσοῦτος' with He 7:20; G3745/G5118 also at 1:4; G1450 once in the NT (7:22) with Abbott-Smith 'a surety'; G1242 first at 7:22; SBLGNT ends 7:21 at αἰῶνα (without the order phrase); τοσοῦτον/τοσοῦτο; signs at 7:21, 7:22; WEB paragraphs 7:22, 7:23; order ἱερεῖς γεγονότες reversed at 7:23. True.",edges_v='right'),
row(E,'M8-Heb-026','Heb.7.23-Heb.7.25',25,note="Checked: G3887 at 7:23 and G3306 at 7:24 as infinitives; G0749 absent between 6:20 and 7:26; G0531 once, LSJ 'permanent, perpetual', Abbott-Smith 'inviolable ... unchangeable'; G4334 at the seven verses listed; inventory inf_hothen at 7:25; no sign or difference verse in 7:23-7:25; pilcrow 7:26; WEB paragraphs 7:23, 7:26. True.",edges_v='right'),
row(E,'M8-Heb-027','Heb.7.26-Heb.7.28',27,note="Checked: G0749 returns at 7:26; G2178 at 7:27, 9:12, 10:10; G2525 at 5:1, 7:28, 8:3; G4241 at 2:10, 7:26; G5108 and οὐραν- at 7:26 and 8:1; inventory inf_kephalaion_de at 8:1; sign at 7:26 (καὶ); pilcrow 7:26; WEB paragraphs 7:26, 8:1; the strategy's type list. True. Medium fits.",edges_v='right'),
]
S="book_strategy_Heb.md lines 23, 147, 148, §8 rule 4 (Ps 110:4 chain 5:6 to 7:21; 5:6 for 7:17 and 7:21)"
changes=[
chg(23,'M8-Heb-024','right',S,"The strategy names Ps 110:4 as the text re-quoted at 7:17 (§8 rule 4 and the chain at line 23), so REPORTED through the strategy is right; the UNAVAILABLE comparison stays."),
chg(24,'M8-Heb-024','right',"RP 7:17","The cut leaves a plain statement of where the quotation runs (INFERRED) without an unsourced identification; true."),
chg(25,'M8-Heb-025','right',S,"Strategy chain runs to 7:21; naming it from the strategy is right."),
chg(26,'M8-Heb-025','right',"RP 7:21","The shortened sentence is true and drops the unsourced identification."),
]
save('06',rows,changes)
