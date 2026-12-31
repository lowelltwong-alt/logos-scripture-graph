"""Adversarial pmarks copies for check_r181_marks.v2: m1 drops WEB 26:39; m2 adds WEB 26:41 (inside the first round); m3 adds an RP pilcrow at 26:44. usage: mut_r181.py PMARKS OUTDIR"""
import json, sys
from pathlib import Path
P = json.load(open(sys.argv[1], encoding="utf-8")); O = Path(sys.argv[2])
def mk(n, f):
    X = json.loads(json.dumps(P)); f(X); (O / ("%s.json" % n)).open("x", encoding="utf-8").write(json.dumps(X, ensure_ascii=False)); print(n, "made")
mk("m1", lambda X: X["web_paragraph_starts"].remove("Matt.26.39")); mk("m2", lambda X: X["web_paragraph_starts"].append("Matt.26.41")); mk("m3", lambda X: X["rp_paragraph_starts"].append("Matt.26.44"))
