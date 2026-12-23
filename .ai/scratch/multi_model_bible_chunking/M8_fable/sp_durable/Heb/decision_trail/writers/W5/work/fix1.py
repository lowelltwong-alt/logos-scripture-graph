import sys
W = sys.argv[1]
E = {"gen_a.py": [
 ('"RP pilcrow: none at 9:1 or 9:6 (EXTRACTED)"', '"no RP pilcrow at 9:1 or 9:6 (EXTRACTED)"'),
 ('"citation formula: none in 9:1-9:5 (EXTRACTED)"', '"no citation formula in 9:1-9:5 (EXTRACTED)"'),
 ('"citation formula: none in 9:6-9:10 (EXTRACTED)"', '"no citation formula in 9:6-9:10 (EXTRACTED)"'),
 ('     "rp:Heb.9.8 (the Spirit\'s showing, a participle clause) (REPORTED)",\n', '     "rp:Heb.9.8 (the Spirit\'s showing, a participle clause) (REPORTED)",\n     "rp:Heb.9.9 (the conscience noun and the perfecting verb) (MEASURED)",\n'),
 ("and SBLGNT has no such link because of its reading at 9:11 (INFERRED)", "and SBLGNT lacks that link because of its reading at 9:11 (INFERRED)"),
 ("The adjective of 9:18 has no noun of its own and takes the covenant from 9:15-9:17 (INFERRED).", "The adjective of 9:18 stands without a noun and takes the covenant from 9:15-9:17 (INFERRED)."),
 ('"citation participle at 9:20 (EXTRACTED)"', '"citation formula at 9:20 (EXTRACTED)"'),
], "gen_b.py": [
 ('"RP pilcrow: none at 10:1 or 10:5 (EXTRACTED)"', '"no RP pilcrow at 10:1 or 10:5 (EXTRACTED)"'),
 ('"RP pilcrow: none at 10:5 or 10:11 (EXTRACTED)"', '"no RP pilcrow at 10:5 or 10:11 (EXTRACTED)"'),
 ('"RP pilcrow: none at 10:11 or 10:15 (EXTRACTED)"', '"no RP pilcrow at 10:11 or 10:15 (EXTRACTED)"'),
 ("changes to one who speaks as he comes into the world (INFERRED)", "changes to one who speaks at his coming into the world (INFERRED)"),
 ("they differ in the form of the cleansing participle:", "they differ in the form of the word for cleansed:"),
 ("The contrast is one of posture and of number:", "The contrast sets standing against sitting and many against one:"),
 ("with many sacrifices, against {R('10.12',10,15)} with one (INFERRED)", "with the same sacrifices often, against {R('10.12',10,15)} after one (INFERRED)"),
 ("(the earliest place of the phrase for perpetuity)", "(an earlier place of the phrase for perpetuity)"),
 ("The second half of 10:15 has no stated main clause, and one can be found", "The second half of 10:15 leaves its main clause unstated, and one can be found"),
]}
for f, L in E.items():
    t = open(f"{W}/{f}", encoding="utf-8", newline="").read()
    for a, b in L:
        assert t.count(a) == 1, (f, t.count(a), a)
        t = t.replace(a, b)
    open(f"{W}/{f}", "w", encoding="utf-8", newline="").write(t)
print("ok")
