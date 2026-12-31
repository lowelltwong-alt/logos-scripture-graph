import sys
p = "build_w6.py"; s = open(p, encoding="utf-8").read()
ins = [
 ('f"sbl:Rev.11.19 [DISCLOSURE-note]', "rp:Rev.11.16-Rev.11.18 [QUOTE] the elders' worship and thanksgiving, quoted in the rationale from Rev_rp.txt (EXTRACTED)"),
 ('f"rp:Rev.12.3 [WARRANT-rival:near]', "rp:Rev.12.2-Rev.12.5 [QUOTE] the labor, the dragon set against the woman, the birth and the child's removal, quoted from Rev_rp.txt (EXTRACTED)"),
 ('f"rp:Rev.12.8 [DISCLOSURE-note]', "rp:Rev.12.9-Rev.12.11 [QUOTE] the outcome of the battle and the voice that answers it, quoted or cited from Rev_rp.txt (EXTRACTED)"),
 ('"rp:Rev.12.7-Rev.12.12 [WARRANT-rival:merge]', "rp:Rev.12.14-Rev.12.15 [QUOTE] the flight, the time words and the serpent, quoted or cited from Rev_rp.txt (EXTRACTED)"),
 ('f"rp:Rev.13.4 [WARRANT-close:near]', "rp:Rev.13.2-Rev.13.3 [QUOTE] the dragon's gift quoted in the rival and the sign verse 13:3 listed in the notes, from Rev_rp.txt and pmarks_Rev.json (EXTRACTED)"),
 ('f"rp:Rev.13.8 [DISCLOSURE-note]', "rp:Rev.13.6 [DISCLOSURE-note] the verse before the second grant, cited for the rival seam at 13:6/13:7 (INFERRED)"),
 ('f"rp:Rev.13.14 [DISCLOSURE-note]', "rp:Rev.13.12-Rev.13.17 [QUOTE] the deeds of the second beast and the marking, quoted or cited from Rev_rp.txt (EXTRACTED)"),
]
for a, e in ins:
    if s.count(a) != 1: sys.exit("FAIL %d %s" % (s.count(a), a))
    s = s.replace(a, '"%s",\n     %s' % (e, a))
open(p, "w", encoding="utf-8", newline="\n").write(s); print("inserted", len(ins))
