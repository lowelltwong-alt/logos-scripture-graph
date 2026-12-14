import re,os
W=os.path.dirname(os.path.abspath(__file__)); p=os.path.join(W,"rows_src.py"); t=open(p,encoding="utf-8").read()
print("writer:",t.count("the writer")); t=t.replace("the writer","the author")
t,n=re.subn(r"RP pilcrow: none (at|from) ",r"no RP pilcrow \1 ",t); print("pil",n)
t,n=re.subn(r"SBLGNT sign sites: none (from) ",r"no SBLGNT sign \1 ",t); print("sign",n)
S=[("The words on Enoch in 11:5 have no introducing formula (EXTRACTED), and whether they follow","The words on Enoch in 11:5 are outside the CITATION list (EXTRACTED) and come without an introduction (INFERRED), and whether they follow"),
("The stars and sand of 11:12 have no introducing formula (EXTRACTED), and the wording of their source cannot be compared here (UNAVAILABLE).","The stars and sand of 11:12 are outside the CITATION list (EXTRACTED) and come without an introduction (INFERRED), and the wording of their source cannot be compared here (UNAVAILABLE)."),
("at 11:21 (MEASURED), with no introducing formula (EXTRACTED).","at 11:21 (MEASURED), in words that are outside the CITATION list (EXTRACTED) and come without an introduction (INFERRED)."),
("12:12-12:13 have no introducing formula (EXTRACTED).","12:12-12:13 are outside the CITATION list (EXTRACTED) and come without an introduction (INFERRED)."),
("Each edge has a new figure and a verse-initial pistei on its far side (INFERRED).","Both edges have a new figure and a verse-initial pistei beyond them (INFERRED)."),
("where the entries had told single deeds (INFERRED)","where the entries had told one deed at a time (INFERRED)"),
("so no verse edge matches it, and","so no verse edge fits it, and"),
("could be read as its last sentence (INFERRED)","could be read as its closing sentence (INFERRED)"),
("and the subject changes at each edge (INFERRED).","and the subject changes at both edges (INFERRED)."),
("and 'we' become the subject in place of the witnesses (INFERRED)","and 'we' become the subject in place of the witnesses (INFERRED)"),
]
for a,b in S:
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
open(p,"w",encoding="utf-8",newline="\n").write(t)
