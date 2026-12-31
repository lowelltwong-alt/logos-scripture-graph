B = chr(92)
p = "gen_w7.py"; s = open(p, encoding="utf-8").read()
q1, q2 = B + "u201c", B + "u201d"
for a, b in [('return "' + q1 + '%s' + q2 + ' (rp:', 'return "%s (rp:'), ('return "' + q1 + '%s' + q2 + ' (sbl:', 'return "%s (sbl:'), ('return "' + q1 + '%s' + q2 + '" % t', 'return t')]:
    assert s.count(a) == 1, a
    s = s.replace(a, b)
open(p, "w", encoding="utf-8", newline="\n").write(s)
print("ok")
