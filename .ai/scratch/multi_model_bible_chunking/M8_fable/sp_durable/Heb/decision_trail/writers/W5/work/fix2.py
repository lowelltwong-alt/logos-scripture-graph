import sys
W = sys.argv[1]
f = W + "/gen_b.py"
t = open(f, encoding="utf-8", newline="").read()
for a, b in (("with the same sacrifices often, against", "with repeated sacrifices, against"),
             ("SBLGNT reads another participle at 9:11, so the link is RP's (MEASURED).", "SBLGNT reads another word at 9:11, so the link is RP's (MEASURED).")):
    assert t.count(a) == 1, a
    t = t.replace(a, b)
open(f, "w", encoding="utf-8", newline="").write(t)
