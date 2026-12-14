W=r"C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_w\lane_W1_e2\work\gen_rows.py"
s=open(W,encoding="utf-8").read()
P=[('(the earlier denial about angels, echoed at 2:16)','(a denial about angels that 2:16 echoes)'),
('and the adverb "\n     "G4218 stands','and the particle "\n     "G4218 stands'),
('and the parsed text gives the verb of "\n     "speaking in 1:1 as an aorist indicative (REPORTED).",','and the parsed text gives the main "\n     "verb of speaking, in RP\'s 1:1, as an aorist indicative (REPORTED).",'),
('where SBLGNT has none (MEASURED)','where SBLGNT lacks it (MEASURED)'),
('The back edge has a signal on each face, the period','The back edge has a signal on both faces, the period'),
('That 1:1-1:4 is a single sentence is a reading','That 1:1-1:4 is one sentence is a reading'),
('has a topic for each piece, the Son','gives the pieces their own topics, the Son'),
('"No RP pilcrow stands at 1:5 or at 2:1 (EXTRACTED)."],','"The warning of 2:1-2:4 beyond this edge has 1:5-1:14 for its ground, and the next exhortation after it is 3:1-3:6 "\n     "(INFERRED).",\n     "No RP pilcrow stands at 1:5 or at 2:1 (EXTRACTED)."],'),
('"rp:Heb.2.1 (INFERENTIAL at the head of the verse after the seam) (EXTRACTED)",','"rp:Heb.2.1 (INFERENTIAL at the head of the verse after the seam) (EXTRACTED)",\n     "web:Heb.2.1-Heb.2.4 (the warning beyond the close) (INFERRED)",\n     "web:Heb.3.1-Heb.3.6 (the next exhortation) (INFERRED)",'),
('"Evidence against: gar and the angel word look back to 2:2 across the seam (INFERRED).",','"Evidence against: gar and the angel word look back to 2:2 across the seam (INFERRED).",\n     "The warning on the near side has 1:5-1:14 for its ground, and the exhortation that follows comes at 3:1-3:6, after "\n     "this exposition (INFERRED).",'),
('"web:Heb.2.1-Heb.2.4 (the warning on the near side) (INFERRED)",','"web:Heb.2.1-Heb.2.4 (the warning on the near side) (INFERRED)",\n     "web:Heb.1.5-Heb.1.14 (the ground of that warning) (INFERRED)",\n     "web:Heb.3.1-Heb.3.6 (the next exhortation) (INFERRED)",'),
('SBLGNT marks a variant site at the end of the verse (EXTRACTED).",','SBLGNT marks a variant site at the end of the verse (EXTRACTED).",\n     "Both print the short form of 2:7, which ends on the crowning; a longer form is reported elsewhere and stands in "\n     "neither of them (REPORTED).",'),
('"The unity of 2:1-2:4 is the firmest part, since 2:2, 2:3 and 2:4 each lean on the verse before (INFERRED)."','"The unity of 2:1-2:4 is firmer than either edge, since 2:2, 2:3 and 2:4 lean in turn on the verse before "\n     "(INFERRED)."'),
('so each rests on a change of subject','so they rest on a change of subject'),
]
for a,b in P:
    n=s.count(a)
    if a.startswith("where SBLGNT has none"):
        a='for power and for sins where SBLGNT has none (MEASURED)'; b='for power and for sins where SBLGNT lacks it (MEASURED)'; 
        if s.count(a)!=1: print("skip none"); continue
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
open(W,"w",encoding="utf-8",newline="\n").write(s); print("ok")
