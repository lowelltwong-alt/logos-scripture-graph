from mk import *
E=edges('05')
LB="The layer's own tier legend: MEASURED is computed here, REPORTED is copied from the named source; its own occurrence counts are MEASURED although the numbers they count are REPORTED. A script count of zero over the parse labels is computed, so MEASURED."
rows=[
row(E,'M8-Heb-019','Heb.6.9-Heb.6.12',27,faults=[
 {"field":"boundary_rationale","text":"a sweep of RP's parsing finds 0 first or second person forms in 6:13-6:17 (REPORTED)","kind":"label","why":"My sweep agrees: in 6:13-6:17 only the quoted words of 6:14 carry 1st or 2nd person (εὐλογήσω, πληθυνῶ, σε). "+LB,"fix":"a sweep of RP's parsing finds 0 first or second person forms in 6:13-6:17 outside the quotation (MEASURED)"},
 {"field":"boundary_evidence_refs","text":"rp:Heb.6.14-Heb.6.17 (third person account of the oath after the quotation) (REPORTED)","kind":"wording","why":"The span cited includes 6:14, the quotation itself, which has first and second person forms; the 'account after the quotation' is 6:15-6:17.","fix":"rp:Heb.6.15-Heb.6.17 (third person account of the oath after the quotation) (REPORTED)"}],
 note="Checked: G3576 at 5:11 and 6:12 only (NT: both in this letter); G0027 once, vocative A-VPM; G1860 at 6:12, 6:15, 6:17; G3115 6:12 and G3114 6:15; pilcrows 6:9, 6:13; sign 6:10 and the 6:10 wording difference; WEB paragraphs 6:9, 6:13; 2P forms at 6:9-6:12. One label and one wording fault. Medium fits the close at 6:12/6:13.",edges_v='right'),
row(E,'M8-Heb-020','Heb.6.13-Heb.6.20',30,note="Checked: G3660 at 6:13, 6:16; G3727 at 6:16, 6:17; G3173 at 6:13 and 6:16; G0276 at 6:17, 6:18 and Abbott-Smith 'immutable'; G2127 at 6:14 then 7:1, 7:6, 7:7; relative at 6:17 masculine in RP, neuter in SBLGNT; signs 6:14, 6:16, 6:18, 6:19, and 6:18/6:19 same words in both; inventory cit_legon at 6:14; no pilcrow at 7:1; strategy does not name Gen 22:17, so ASSUMED is right. True. Medium_low fits.",edges_v='right'),
row(E,'M8-Heb-021','Heb.7.1-Heb.7.3',26,note="Checked: G4876 at 7:1 and 7:10; G1336 at 7:3, 10:1, 10:12, 10:14 and Abbott-Smith 'continually'; Θεωρεῖτε V-PAM-2P in RP and imperative in SBLGNT; pilcrow 7:4; WEB paragraphs 7:1, 7:4; sign at 7:1 on identical words; inventory shows no CITATION between 6:14 and 7:17; Οὗτος nominative. True.",edges_v='right'),
row(E,'M8-Heb-022','Heb.7.4-Heb.7.10',28,note="Checked: G2334 once at 7:4, Abbott-Smith 'see, perceive, discern' with πηλίκος at 7:4; tithe words G1181/G1183/G0586 at 7:4-7:9; G2127 at 7:6, 7:7; G4876 at 7:1, 7:10; G3140 at 7:8 and 7:17; signs at 7:4, 7:6, 7:10 and the three wording differences; pilcrows 7:4, 7:11; WEB paragraphs 7:4, 7:11. True.",edges_v='right'),
row(E,'M8-Heb-023','Heb.7.11-Heb.7.14',27,note="Checked: G0450 at 7:11 and 7:15 only; G2420 at 7:11, 7:12, 7:14, 7:24; G5050 at Luke 1:45 and 7:11 (layer NT count 2) with Abbott-Smith 'fulfilment, completion, perfection'; G5048 at 7:19; signs at 7:11, 7:14, with the 7:10 article difference; pilcrow 7:11; the order phrase named Psalm 110:4 by the strategy. True. Medium fits, and the 7:11-7:19 rival is stated.",edges_v='right'),
]
S="book_strategy_Heb.md (no Gen 14 or Gen 22:17 named; Ps 110:4 phrase named lines 23, 147)"
changes=[
chg(20,'M8-Heb-020','right',S,"The strategy does not name Gen 22:17 for 6:14, so ASSUMED is the right tier for the identification (it stood unlabelled in the row before); the statement that no OT text is at hand stays UNAVAILABLE."),
chg(21,'M8-Heb-021','right',S,"No Gen 14 in the strategy; the identification of the retold story is rightly ASSUMED, and 'not quoted with a formula' is EXTRACTED from the inventory (no CITATION verse between 6:14 and 7:17)."),
chg(22,'M8-Heb-023','right',S,"The strategy names the Ps 110:4 phrase (5:10 line 147, 6:20 line 148, chain 5:6 to 7:21); attribution to the strategy as REPORTED is right, and treating 7:11 as an allusion stays INFERRED."),
]
save('05',rows,changes)
