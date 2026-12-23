p = "newrows.py"; s = open(p, encoding="utf-8").read()
for a, b in [
 ("another posture, Jesus seated, and another company, four named disciples who ask him in private (INFERRED).", "with Jesus now seated, and another company, four named disciples who ask him in private (INFERRED)."),
 ("before the place, the posture and the company all change in 13:3 (INFERRED).", "before 13:3 brings a new place, a seat and a new company (INFERRED)."),
 ("speak on the way out: place, posture and company change in one verse (INFERRED).", "speak on the way out, so a new place, a seat and a new company stand in one verse (INFERRED)."),
 ('"change of place, posture and company at 13:3 (INFERRED)"', '"new place, seat and company at 13:3 (INFERRED)"'),
 ("points back over it to the saying of 13:2, and the confidence is held at medium_low for that (INFERRED).", "points back over it to the saying of 13:2, and the confidence is held low for that (INFERRED).")]:
    assert s.count(a) == 1, a; s = s.replace(a, b)
open(p, "w", encoding="utf-8", newline="\n").write(s)
