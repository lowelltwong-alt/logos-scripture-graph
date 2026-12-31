p="gen_rows.py"; s=open(p,encoding="utf-8").read()
subs=[("carries divided reception; it is reported","carries divided reception (INFERRED); it is reported"),
("ends the list of gifts, RP '%s' (rp:Rom.12.8);","ends the list of gifts, RP '%s' (rp:Rom.12.8) (EXTRACTED);"),
("Also rejected: one row 12:1-12:8 (see W7-002);","Also rejected: one row 12:1-12:8 (see W7-002) (INFERRED);"),
("(word order; MEASURED by slicing)","(MEASURED) [word order, by slicing]"),
("Both readings are close;","Both readings are close (INFERRED);"),
("'%s' at 13:5;","'%s' at 13:5 (EXTRACTED);"),
("(spelling; MEASURED by slicing)","(MEASURED) [spelling, by slicing]"),
("hortatory '%s' (rp:Rom.13.12);","hortatory '%s' (rp:Rom.13.12) (EXTRACTED);"),
("one row for 13:8-13:14 (see W7-008);","one row for 13:8-13:14 (see W7-008) (INFERRED);")]
for a,b in subs:
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
open(p,"w",encoding="utf-8",newline="\n").write(s); print("ok")
