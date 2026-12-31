"""Regression test: the later-answer measure must count a file shown whole by the Read tool (with its line numbers) as 1.0, and a half-shown file near 0.5."""
import re, sys
sys.path.insert(0, "."); from read_coverage_rev import pieces, sq
body = "\n".join('  "line %d": "%s"' % (i, ("word%d " % i) * 30) for i in range(40))
def cov(shown_raw):
    S = sq(re.sub(r"(?m)^\s*\d+\t", "", shown_raw))
    P = [p for ln in body.split("\n") for p in pieces(sq(ln)) if len(p) >= 12]
    return sum(len(p) for p in P if p in S) / sum(map(len, P))
whole = "\n".join("%d\t%s" % (i + 1, l) for i, l in enumerate(body.split("\n")))
half = "\n".join("%d\t%s" % (i + 1, l) for i, l in enumerate(body.split("\n")[:20]))
a, b = cov(whole), cov(half); print("whole %.4f half %.4f" % (a, b)); assert a == 1.0 and .45 < b < .55
