def ed(p,subs):
    t=open(p,encoding="utf-8").read()
    for a,b in subs:
        assert t.count(a)==1,(p,t.count(a),a[:70]); t=t.replace(a,b)
    open(p,"w",encoding="utf-8",newline="\n").write(t)
if __name__=="__main__":
    ed("rows_a.py",[
    ('" to the end of the verse (INFERRED); it re-quotes the text quoted at 5:6 and stands again','" to the close of the verse (INFERRED); it re-quotes the text quoted at 5:6 and stands again'),
    ("names Jesus as surety of a better covenant (INFERRED)","names Jesus as surety of a covenant that is better (INFERRED)"),
    ("stands twice, at Luke.1.45 of a promise fulfilled and at 7:11 (MEASURED);","stands twice, at Luke.1.45 and at 7:11 (MEASURED), in Luke of a promise fulfilled (INFERRED);"),
    ("stands twice, at 7:18 of a commandment and at 9:26 of sin (MEASURED);","stands twice, at 7:18 and 9:26 (MEASURED), first of a commandment and then of sin (INFERRED);"),
    ("A WEB paragraph start at 7:22 falls inside the sentence, is layout and decides nothing (EXTRACTED).","WEB paragraph starts at 7:22, inside the sentence, and at 7:23 are layout and decide nothing (EXTRACTED)."),
    ])
    ed("rows_b.py",[
    ("7:26 sets up a new subject with a demonstrative and a first person plural, \"+r(\"7.26\",0,3)+\" (EXTRACTED), and the noun","7:26 sets up a new subject, \"+r(\"7.26\",0,3)+\" (EXTRACTED), with a demonstrative and a first person plural (REPORTED), and the noun"),
    ("The onset is a stated chief point after a closed inclusio, and it is a seam of the first grade in signals though not in freedom from ties (INFERRED).","The onset is a stated chief point after a closed inclusio, with the high-priest words tying it back to 7:26-7:28 (INFERRED)."),
    ("The words \"+r(\"8.3\",0,3)+\" also open \"+R(\"5.1\",0,3)+\" (rp:Heb.5.1) (MEASURED).","The head of 8:3, \"+r(\"8.3\",0,3)+\", is also the head of 5:1, \"+r(\"5.1\",0,3)+\" (MEASURED)."),
    ("(MEASURED), and the parsed text has the covenant noun beside it in 8:6 (REPORTED).","and the covenant noun G1242 stands in the same three verses (MEASURED)."),
    ("closes an inclusio with the question of 7:11 (INFERRED).","closes a wider inclusio with the question of 7:11, beyond the smaller one that ends at 7:19 (INFERRED)."),
    ('"Evidence against this close: the noun G0749 and the demonstrative G5108 stand on both sides, at 7:26 and 8:1 (MEASURED)."','"Evidence against this close: the noun G0749, the demonstrative G5108 and the stem ouran- stand on both sides, at 7:26 and 8:1 (MEASURED)."'),
    ('"Evidence against: the noun G0749 and the demonstrative G5108 stand on both sides, at 7:26 and 8:1 (MEASURED)."','"Evidence against: the noun G0749, the demonstrative G5108 and the stem ouran- stand on both sides, at 7:26 and 8:1 (MEASURED)."'),
    ("rests on the demonstrative and the high-priest noun that they share and on no other signal, so it is refused (INFERRED).","rests on words the two sides have in common, the demonstrative, the high priest and the heavens, and on no second signal, so it is refused (INFERRED)."),
    ("A WEB paragraph start at 7:23 is layout and decides nothing (EXTRACTED).","WEB paragraph starts at 7:23 and 7:26 are layout and decide nothing (EXTRACTED)."),
    ("A WEB paragraph start at 7:26 is layout and decides nothing (EXTRACTED).","WEB paragraph starts at 7:26 and 8:1 are layout and decide nothing (EXTRACTED)."),
    ("A WEB paragraph start at 8:1 is layout and decides nothing (EXTRACTED).","WEB paragraph starts at 8:1 and 8:7 are layout and decide nothing (EXTRACTED)."),
    ("WEB paragraph starts at 8:7 and 8:13 are layout and decide nothing (EXTRACTED).","WEB paragraph starts at 8:7, 8:13 and 9:1 are layout and decide nothing (EXTRACTED)."),
    ("and 10:15 and 10:18 frame that second use (INFERRED).","and 10:15-10:18 is the passage that uses it a second time (INFERRED)."),
    ])
