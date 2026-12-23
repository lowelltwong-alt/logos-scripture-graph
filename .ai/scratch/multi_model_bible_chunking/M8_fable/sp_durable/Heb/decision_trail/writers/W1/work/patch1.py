W=r"C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_w\lane_W1_e2\work\gen_rows.py"
s=open(W,encoding="utf-8").read()
P=[('''"; RP sets the word for sins "
     "after the participle, not before it, and prints a pronoun after the words for power and for sins where SBLGNT "
     "has none (MEASURED).",''','''" (MEASURED).",
     "In the same verse the words for sins and for making stand in opposite orders, and RP prints a pronoun after the "
     "words for power and for sins where SBLGNT has none (MEASURED).",'''),
('''where P02 begins; 1:4 shows no listed closure, and it ends "
     "the opening period on the inherited name (INFERRED).",''','''where P02 begins (EXTRACTED).",
     "The near side, 1:4, shows no listed closure: it ends the opening period on the inherited name (INFERRED).",'''),
('"An RP pilcrow stands at 2:5, the verse after the seam; it informs and does not decide (EXTRACTED).",','"An RP pilcrow stands at 2:5, the verse after the seam, and it informs and does not decide (EXTRACTED).",'),
('it is 1:5-1:14; what comes next is more exposition, "\n     "2:5-2:18, which','it is 1:5-1:14 (INFERRED).",\n     "What comes next is more exposition, 2:5-2:18, which'),
('"A cut at 2:1/2:2 was also weighed; it would part the duty from its ground, which gar supplies (INFERRED)."','"A cut at 2:1/2:2 was also weighed, and it would part the duty from its ground, which gar supplies (INFERRED)."'),
('(the pronoun and the infinitive stand in the other order)','(the words for us and for heeding stand in the other order)'),
('(no first person plural verb) (MEASURED)','(no first person plural verb in the parsed RP text) (REPORTED)'),
('"In 2:8 RP prints a pronoun after the infinitive that SBLGNT lacks (MEASURED).",','"In 2:8 RP prints a pronoun after the verb that starts the comment, and SBLGNT lacks it (MEASURED).",'),
('" (INFERRED); SBLGNT reads " + S("2.8", 6, 10) + " there (MEASURED).",','" (INFERRED), where SBLGNT, after the same preposition, reads "\n     + S("2.8", 7, 10) + " (MEASURED).",'),
]
for a,b in P:
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
open(W,"w",encoding="utf-8",newline="\n").write(s); print("ok",len(P))
