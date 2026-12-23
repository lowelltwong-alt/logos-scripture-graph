from mk import *
E=edges('09')
rows=[
row(E,'M8-Heb-041','Heb.10.32-Heb.10.39',31,faults=[
 {"field":"device_notes","text":"The book strategy names Habakkuk 2 as the source (REPORTED).","kind":"wording","why":"book_strategy_Heb.md (lines 51, 155) names 'the Habakkuk quotation at 10:37-38' and gives no chapter. The REPORTED claim carries a chapter number the strategy does not state.","fix":"The book strategy names Habakkuk as the source (REPORTED); the chapter is not given there."}],
 note="Checked: G5278 at 10:32, 12:2, 12:3, 12:7; G5281 at 10:36, 12:1; G3954 with οὖν at 4:16, 10:19, 10:35; G5289 once in the NT with Abbott-Smith 'a shrinking back' from ὑποστέλλω; G3405 at 2:2, 10:35, 11:26; G5461 at 6:4, 10:32; G2865 and G1860 together at 10:36, 11:39; G4102 at 10:38, 10:39, 11:1; Ἀναμιμνῄσκεσθε V-PMM-2P; pilcrow 10:32, none 11:1; sign and difference verses 10:34, 10:35, 10:38 (and 10:37 difference only); WEB paragraphs 10:32, 10:39, 11:1. One wording fault (Habakkuk 2).",edges_v='right'),
row(E,'M8-Heb-042','Heb.11.1-Heb.11.3',33,faults=[
 {"field":"boundary_rationale","text":"ἀλλὰ πίστεως εἰς περιποίησιν ψυχῆς (rp:Heb.10.39) (MEASURED)","kind":"label","why":"The words are copied from the RP file and the reading ('ends a statement about we on faith') is INFERRED; nothing was counted or compared. Under the brief MEASURED is counted or compared, EXTRACTED is copied.","fix":"(EXTRACTED) for the quoted words, with the reading INFERRED."},
 {"field":"boundary_rationale","text":"Ἔστιν δὲ πίστις (rp:Heb.11.1) (MEASURED)","kind":"label","why":"A copied opening phrase of the verse, so EXTRACTED, not MEASURED.","fix":"(EXTRACTED)"}],
 note="Checked: 18 verse-initial Πίστει in 11:3-11:31 (recomputed = 18); G0991 at 11:1, 11:3, 11:7; G5287 at 1:3, 3:14, 11:1 with Abbott-Smith 'assurance, confidence ... perhaps title-deed'; G3140 at 11:2, 11:4, 11:5, 11:39; SBLGNT singular τὸ βλεπόμενον with a sign at 11:3; no RP pilcrow at 11:1; WEB paragraphs 11:1 and 11:4; change 37 matches strategy line 202. Two label faults.",edges_v='right'),
row(E,'M8-Heb-043','Heb.11.4-Heb.11.7',33,faults=[
 {"field":"boundary_rationale","text":"Πίστει πλείονα θυσίαν Ἄβελ (rp:Heb.11.4) (MEASURED)","kind":"label","why":"A copied phrase (and the fact that it names Abel), so EXTRACTED; the first label on the verse-initial Πίστει is already EXTRACTED.","fix":"(EXTRACTED)"}],
 note="Checked: δι' ἧς only at 11:4 and 11:7 in chapter 11 (recomputed); G1342 at 11:4 and G1343 at 11:7, none at 11:5-11:6; G0991 at 11:7; pistei_anaphora inventory at 11:3, 4, 5, 7, 8, 9, 11; λαλεῖται V-PMI-3S vs ⸀λαλεῖ V-PAI; signs at 11:4, 11:5; no RP pilcrow 11:4-11:8; WEB paragraphs 11:4, 11:5, 11:7, 11:8 and footnote 11:7; warn_adynaton_any at 11:6. One label fault.",edges_v='right'),
]
changes=[
chg(37,'M8-Heb-042','right',"book_strategy_Heb.md line 202 ('whether 11:1 is a definition of faith')","The strategy lists it among the divided readings, so REPORTED is right and the seam statement stays INFERRED."),
]
save('09',rows,changes)
