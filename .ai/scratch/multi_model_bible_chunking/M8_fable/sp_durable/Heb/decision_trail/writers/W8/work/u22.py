from build_common import *
rows=[]
rows.append(row(9,"13:22-13:25","P22","postscript","letter postscript: appeal, news, greetings, grace","high",
["G3870","G0430","G3874","G0782","G2233","G5032","G5485","G0281"],True,True,
"""Onset: the plan sets a parent seam here, at the start of P22 (EXTRACTED). The benediction with its doxology and amen
closes at 13:21 in both witnesses (EXTRACTED). {rp 13.22 0:4} is the APPEAL formula with a VOCATIVE, which the parsed text
of RP gives as a vocative plural (REPORTED). Far side: the author speaks in the first person singular about the writing
itself, {rp 13.22 5:9}, and about its length (INFERRED). An RP pilcrow stands at 13:22 and informs (EXTRACTED).
Within the span the appeal, the news of Timothy and the hoped-for visit, the greetings and the grace are the short closing
acts of a letter, and they keep one speaker and one audience (INFERRED).
Close: 13:25 carries the GRACE_BENEDICTION (EXTRACTED). The book ends there in both witnesses (MEASURED).""",
["rp:Heb.13.22 (APPEAL with VOCATIVE at the head, onset) (EXTRACTED)",
 "rp:Heb.13.21 (doxology and amen, near side of the onset) (EXTRACTED)",
 "rp:Heb.13.23 (TRAVEL notice about Timothy) (EXTRACTED)",
 "rp:Heb.13.24 (GREETING) (EXTRACTED)",
 "rp:Heb.13.25 (GRACE_BENEDICTION, close of the book) (EXTRACTED)",
 "rp:Heb.13.22 (RP pilcrow at 13:22, informs) (EXTRACTED)"],
"""The main rival cuts at 13:23/13:24 and sets the greetings and the grace apart from the appeal and the news (INFERRED).
For it stand the GREETING formula that heads 13:24 (EXTRACTED) and an RP pilcrow at 13:24, which informs (EXTRACTED).
Against it, a greeting inside a postscript is texture of the closing, with the same speaker and the same hearers as 13:22
(INFERRED). A further rival rows the grace of 13:25 apart, where RP also has a pilcrow that informs (EXTRACTED). The grace
closes the postscript it ends, and the sides of that cut would share one closing movement (INFERRED).""",
["APPEAL 13:22 (EXTRACTED)","VOCATIVE 13:22 (EXTRACTED)","TRAVEL 13:23 (EXTRACTED)","GREETING 13:24 (EXTRACTED)","GRACE_BENEDICTION 13:25 (EXTRACTED)",
 "DOXOLOGY_AMEN 13:21, near side, and 13:25, RP alone (EXTRACTED)","RP pilcrow 13:22 (EXTRACTED)","RP pilcrow 13:24 (EXTRACTED)","RP pilcrow 13:25 (EXTRACTED)",
 "WEB paragraph starts 13:22, 13:24 and 13:25, disclosed and given no weight (EXTRACTED)","SBLGNT sign sites 13:23 and 13:25 (EXTRACTED)"],
"""RP pilcrows inside the span stand at 13:24 and 13:25, and they inform and do not decide (EXTRACTED). Sign verses of the
span: 13:23 and 13:25 (EXTRACTED). The same two are its difference verses (EXTRACTED). At 13:23 RP has {rp 13.23 2:4} and
SBLGNT reads {sbl 13.23 2:5} (EXTRACTED). At 13:25 RP adds {rp 13.25 5:6} after the grace, and SBLGNT ends with
{sbl 13.25 0:5} (EXTRACTED). The close rests on the grace, which both print (INFERRED). At 13:22 the parsed texts disagree
on one word, the adjective in the phrase about brevity, which is neuter in RP and masculine in SBLGNT (REPORTED). This
unit chooses neither (INFERRED). Abbott-Smith gives the noun of 13:22 the sense of exhortation and sets the same phrase beside Acts.13.15 (REPORTED). The phrase there asks for a spoken address, which fits a writing that has exhorted at length, and it moves no seam (INFERRED). The verb that heads 13:23 is an indicative in the parsed texts of both witnesses
(REPORTED). Its form could also be read as a command, as the WEB takes it (INFERRED). The verb of greeting stands at 11:13
and twice at 13:24 in RP (MEASURED). Where those from Italy were, and so where the letter went, is a question of
background that moves no seam (INFERRED).""",
"",
"""High because the near side closes with a doxology and an amen, the far side opens with an appeal and a vocative, and the
span ends with the book, in both witnesses (EXTRACTED). The rivals inside the span weigh less, since they would divide one
short closing movement of four verses (INFERRED)."""))
save("P22",rows,"none: W8 complete at 13:25"); print("ok")
