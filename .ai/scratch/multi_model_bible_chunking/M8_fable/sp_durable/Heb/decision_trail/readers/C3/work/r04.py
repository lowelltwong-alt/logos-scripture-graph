from mk import *
E=edges('04')
LB="The layer's own tier legend: MEASURED is computed here, REPORTED is copied from the named source; its own occurrence counts are MEASURED although the numbers they count are REPORTED. A script count of zero over the parse labels is computed, so MEASURED; only the labels themselves are REPORTED."
rows=[
row(E,'M8-Heb-014','Heb.5.1-Heb.5.4',26,note="Checked: finite verbs of 5:1-5:4 all third person singular; G2983 at 5:1 and 5:4; G4374 at 5:1 and 5:3 (also 5:7, outside); G2525 at 5:1, 7:28, 8:3; πᾶς γὰρ ἀρχιερεύς also opens 8:3; three SBLGNT differences at 5:3 and the 5:2 letter; G0749 at 5:1, 5:5, 5:10; sign sites 5:3, 5:4; no pilcrow at 5:1/5:5; WEB paragraph at 5:1; Abbott-Smith G2525 'appoint, constitute'. True. Medium_low fits a close back edge (Οὕτως καί binds 5:5 to 5:4), and the writer states the 5:1-5:10 rival.",edges_v='right'),
row(E,'M8-Heb-015','Heb.5.5-Heb.5.10',30,note="Checked: eight-word run of 5:5 equals 1:5; the four-word phrase at 5:6, 5:10, 6:20, 7:11, 7:17, 7:21 (SBLGNT lacks 7:21); G5207 at 5:5 and 5:8; G4316 once, Abbott-Smith 'call by name, style'; G2124 Abbott-Smith caution/reverence; pilcrow at 5:11; WEB paragraphs 5:6, 5:7, 5:11; SBLGNT sign 5:9; Ὃς relative at 5:7; γεγόνατε 2P. All true. Strategy gives Psalm 2:7 and Psalm 110:4 (lines 23, 91). Medium fits.",edges_v='right'),
row(E,'M8-Heb-016','Heb.5.11-Heb.5.14',27,faults=[
 {"field":"boundary_rationale","text":"a sweep of RP's parsing finds 0 first or second person forms in 5:1-5:10 (REPORTED)","kind":"label","why":"My sweep agrees (only 5:5 and 5:6 quoted words carry 1st or 2nd person). "+LB,"fix":"a sweep of RP's parsing finds 0 first or second person forms in 5:1-5:10 (MEASURED)"},
 {"field":"device_notes","text":"RP's parsing shows 0 instances of a hortatory subjunctive or an imperative in it (REPORTED)","kind":"label","why":"My sweep agrees (no subjunctive or imperative in 5:11-5:14). "+LB,"fix":"RP's parsing shows 0 instances ... (MEASURED)"}],
 note="Checked: G4731 at 5:12 and 5:14 only; G0746 at 5:12 and 6:1; G3825 at 5:12, 6:1, 6:6; G3576 at 5:11 and 6:12; ἡμῖν ὁ λόγος ends 4:13 and stands in 5:11; τίνα/τινὰ parse (nominative plural vs accusative plural); Abbott-Smith G3576; sign verse 5:12; WEB paragraphs 5:11, 6:1; pilcrow 5:11. Two label faults only. Medium_low fits.",edges_v='right'),
row(E,'M8-Heb-017','Heb.6.1-Heb.6.3',27,note="Checked: inventory hort_subj1pl at 6:1 in both witnesses, 6:3 RP only; inf_dio 6:1; warn_adynaton_gar 6:4; G3341 at 6:1, 6:6, 12:17; G3825 at 6:1 and 6:6; Abbott-Smith G5047 perfection at 6:1; διδαχῆς genitive vs διδαχὴν accusative; ποιήσωμεν subjunctive vs ποιήσομεν future indicative; signs 6:2, 6:3; strategy lists 6:2 among baptismal readings. True. Medium_low fits.",edges_v='right'),
row(E,'M8-Heb-018','Heb.6.4-Heb.6.8',24,faults=[
 {"field":"boundary_rationale","text":"A sweep of RP's parsing finds 0 first or second person forms in 6:4-6:8, between the first person plural verbs of 6:3 and 6:9 (REPORTED)","kind":"label","why":"My sweep agrees (no 1st/2nd person verb or pronoun in 6:4-6:8). The two plural verbs at 6:3 and 6:9 are REPORTED labels, but the count of zero is computed. "+LB,"fix":"A sweep of RP's parsing finds 0 first or second person forms in 6:4-6:8 (MEASURED), between the first person plural verbs of 6:3 and 6:9 (REPORTED)"}],
 note="Checked: G0102 at 6:4, 6:18, 10:4, 11:6, Abbott-Smith 'impossible'; G3895 once, Abbott-Smith 'fall away'; G3341/G3825 at 6:1 and 6:6; voc_agapetoi at 6:9, warn_adynaton_gar at 6:4; pilcrow 6:9; sign 6:7; strategy lists 6:4-6:6 on apostasy and perseverance. One label fault.",edges_v='right'),
]
S="book_strategy_Heb.md lines 23, 91 (Ps 2:7 at 1:5 and 5:5; Ps 110:4 from 5:6) and §8 rule 9"
changes=[
chg(12,'M8-Heb-015','right',S,"Strategy line 23 gives Ps 2:7 at 1:5 and 5:5 and Ps 110:4 from 5:6, so naming the two texts and tiering REPORTED is right; the eight-word re-quotation of 1:5 stays MEASURED (checked by script against RP)."),
chg(13,'M8-Heb-015','right',"RP 5:5-5:6","The new wording is true: the text quoted at 5:5 ends with the verse and 5:6 introduces another; neutral wording leaves no unsourced claim."),
chg(14,'M8-Heb-015','right',"RP 5:6","CITATION at 5:6 is in the inventory (cit_legei, cit_kathos_legei); 'the second quoted text' is true."),
chg(15,'M8-Heb-015','right',"RP 1:5 and 5:5 compared by script","The words quoted at 5:5 stand at 1:5, so MEASURED is right."),
chg(16,'M8-Heb-015','right',"RP 5:6-5:7","The quotation of 5:6 ends at the verse end and 5:7 opens with Ὃς; true."),
chg(17,'M8-Heb-015','right',S,"Strategy gives Ps 2:7 for 5:5 and Ps 110:4 for 5:6; no OT text is held, so the comparison stays UNAVAILABLE as the row says."),
chg(18,'M8-Heb-017','right',"book_strategy_Heb.md §8 rule 9","Rule 9 names 6:2 and 10:22 as baptismal debates; the new text attributes to the strategy and does not state the divided reading as a free-standing fact. Right."),
chg(19,'M8-Heb-018','right',"book_strategy_Heb.md §8 rule 9","Rule 9 names 6:4-6 among the apostasy and perseverance readings; true."),
]
save('04',rows,changes)
