import re
def P(f,pairs):
    s=open(f,encoding="utf-8").read()
    for a,b,*n in pairs:
        n=n[0] if n else 1
        pat=re.compile(r"\s+".join(re.escape(w) for w in a.split()))
        k=len(pat.findall(s)); assert k==n,(f,a,k)
        s=pat.sub(lambda m:b,s)
    open(f,"w",encoding="utf-8",newline="\n").write(s)
P("u18.py",[
("The closest rival","The main rival",3),
("rests on a change of object and image, with no closing formula on its near side (INFERRED)","rests on a change of object and image, while its near side lacks a closing formula (INFERRED)"),
("and this unit has no boundary there (INFERRED)","and this unit sets its boundaries elsewhere (INFERRED)"),
("{rp 12.18 11:12} against {sbl 12.18 10:11}","{rp 12.18 11:12} in RP where SBLGNT reads {sbl 12.18 10:11}"),
("{rp 12.25 10:14} against {sbl 12.25 10:14}","{rp 12.25 10:14} in RP, while the reading of SBLGNT is {sbl 12.25 10:14}"),
("{rp 12.28 12:16} against {sbl 12.28 12:16}","{rp 12.28 12:16} in RP, while the reading of SBLGNT is {sbl 12.28 12:16}"),
("the quotations of 12:20 and 12:21 carry no comparison here, because no Septuagint or Hebrew text of their sources stands beside the two Greek witnesses (UNAVAILABLE)","the quotations of 12:20 and 12:21 cannot be compared with their sources here, because the Septuagint and Hebrew texts of those sources are not at hand beside the two Greek witnesses (UNAVAILABLE)"),
("the quotation of 12:26, taken up again at 12:27, carries no comparison here, because no Septuagint or Hebrew text of its source stands beside the two Greek witnesses (UNAVAILABLE)","the quotation of 12:26, taken up again at 12:27, cannot be compared with its source here, because the Septuagint and Hebrew texts of that source are not at hand beside the two Greek witnesses (UNAVAILABLE)"),
])
P("u19.py",[
("The closest rival","The main rival"),
("the quotations of 13:5 and 13:6 carry no comparison here, because no Septuagint or Hebrew text of their sources stands beside the two Greek witnesses (UNAVAILABLE)","the quotations of 13:5 and 13:6 cannot be compared with their sources here, because the Septuagint and Hebrew texts of those sources are not at hand beside the two Greek witnesses (UNAVAILABLE)"),
])
P("u20.py",[
("The closest rival","The main rival",2),
("in the regulations of the first tent, suggests","in the regulations of the earlier tent, suggests"),
("brings in a new subject, the leaders, with a command, and it lacks a connective among its three opening words (INFERRED).","brings in a new subject, the leaders, with a command (INFERRED). It lacks a connective among its three opening words, in both witnesses (MEASURED)."),
("the one for all and the one for confessing, which","one in the phrase for continually and one for confessing, which"),
("and a one-verse unit is kept in this letter for the closing grace or a benediction (INFERRED)","and this division of the letter sets a single verse apart just for the closing grace or a benediction (EXTRACTED)"),
])
P("u21.py",[
("The closest rival","The main rival",2),
("SBLGNT reads {sbl 13.21 12:14}, so God works in the hearers in RP and in author and hearers together in SBLGNT (EXTRACTED)","SBLGNT reads {sbl 13.21 12:14} (EXTRACTED). So God is said to work in the hearers in RP, and in author and hearers together in SBLGNT (INFERRED)"),
])
P("u22.py",[
("The closest rival","The main rival"),
("and sets the same phrase beside Acts.13.15, where it names a synagogue address (REPORTED). That use fits a writing that has carried exhortation all through, and it moves no seam (INFERRED)","and sets the same phrase beside Acts.13.15 (REPORTED). The phrase there asks for a spoken address, which fits a writing that has exhorted at length, and it moves no seam (INFERRED)"),
])
