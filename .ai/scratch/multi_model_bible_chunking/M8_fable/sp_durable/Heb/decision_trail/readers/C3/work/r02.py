from mk import *
E=edges('02')
rows=[
row(E,'M8-Heb-005','Heb.2.10-Heb.2.13',22,note="Checked by script/layer: Ἔπρεπεν V-IAI-3S; λέγων V-PAP-NSM at 2:12; G4241 at 2:10 and 7:26 only, Abbott-Smith 'fitting'; G0747 Abbott-Smith both founder and leader; G3804 at 2:9/2:10; two Καὶ πάλιν in 2:13; no sign/difference verse in 2:10-2:13, sign at 2:14; no pilcrow; inventory lists only cit_legon at 2:12. True. Medium_low fits a close back edge.",edges_v='right'),
row(E,'M8-Heb-006','Heb.2.14-Heb.2.18',26,note="Checked: G1949 twice at 2:16 and once at 8:9; G0032 after 2:16 next at 12:22; G0749 first at 2:17; G4103 at 2:17, 3:2, 3:5; Abbott-Smith G3606 groups 2:17 and 3:1 under cause; Abbott-Smith G2433 gives expiate/propitiation at 2:17; inventory: inf_hothen 2:17, lex_archiereus 2:17 and 3:1; imperative κατανοήσατε V-AAM-2P. True. Medium_low fits the weak front edge.",edges_v='right'),
row(E,'M8-Heb-007','Heb.3.1-Heb.3.6',34,note="Checked: G3624 at 3:2-3:6 then next at 8:8; Moses at 3:2, 3:3, 3:5; sign and difference verses 3:1-3:4 and 3:6 exactly; μέτοχοι RP nominative, SBLGNT vocative (ASSUMED); G2324 once; G2657 at 3:1 and 10:24; Abbott-Smith G3353 lists 3:1 and 3:14; four shared words 3:6/3:14 in RP, SBLGNT 3:6 lacks three; inventory inf_hothen and voc_adelphoi_hagioi at 3:1, cit/inf at 3:7. True.",edges_v='right'),
row(E,'M8-Heb-008','Heb.3.7-Heb.3.11',30,note="Checked: ὤμοσα V-AAI-1S; Βλέπετε V-PAM-2P; allocation at 3:9/3:10 (RP forty years ends 3:9, SBLGNT opens 3:10); signs and differences at 3:9, 3:10; G4360 at 3:10 and 3:17 (Abbott-Smith 'angry with'); G2663 eight places at the verses listed; strategy names Psalm 95 with the 3:15/4:3/4:5/4:7 chain and the hardness entry names 3:7-3:11; inventory inf_dio at 3:10 inside the quotation; WEB paragraph at 3:12. True.",edges_v='right'),
]
S="book_strategy_Heb.md (grep for Psalm 22, Isaiah 8, Num 12, Ps 95:7; §8 rule 4)"
changes=[
chg(8,'M8-Heb-005','right',S,"The strategy does not name Psalm 22 or Isaiah 8 for 2:12-2:13, and no Old Testament text is here, so ASSUMED is the right label (it was INFERRED before, which overstated what the files give)."),
chg(9,'M8-Heb-007','right',S,"Strategy does not mention Num 12:7; 'usually traced to Num 12:7' is outside knowledge and is correctly ASSUMED; 'no introducing formula' stays INFERRED (the inventory lists no formula at 3:2 or 3:5; it is a reading of absence, acceptable)."),
chg(10,'M8-Heb-008','right',S+"; strategy lines 23, 163, 176, 87","The strategy names Psalm 95 and the chain 3:7-11 to 3:15, 4:3, 4:5, 4:7 (§8 rule 4), so REPORTED is right; Ps 95:7-11 as the verses is not in the strategy, so ASSUMED is right."),
]
save('02',rows,changes)
