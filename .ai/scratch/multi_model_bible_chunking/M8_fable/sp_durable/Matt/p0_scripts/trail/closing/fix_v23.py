"""verify_23.v2.py from the first draft: the blind readers' first divisions keep their breaks under 'seams', not 'starts' (the first draft read a key that isn't there, so it never
checked them; the adversarial copy m1 showed it). v2 reads 'seams' and refuses a blind file that has neither key. usage: fix_v23.py IN OUT; mut_23 likewise (fix_m23)."""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
def rep(old, new):
    global t; assert t.count(old) == 1, old[:60]; t = t.replace(old, new)
rep("""        if b in (d.get("starts") or []): rec["blind_starts"].append(r)""", """        assert "seams" in d and "unsure" in d, r
        if b in d["seams"]: rec["blind_starts"].append(r)""")
rep(""" - blind readers (decision_trail/readers/RS|RF/*/S*.json): is it among 'starts' (then the list is wrong) or among 'unsure';""", """ - blind readers (decision_trail/readers/RS|RF/*/S*.json): is it among 'seams' (their breaks; then the list is wrong) or among 'unsure' (v2: the first draft read 'starts', a key these files lack);""")
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t); print("ok")
