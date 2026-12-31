"""gd_judged v2: two word reasons corrected after the record readers (K1 word 14, K2 word 30). usage: gj2.py V1 OUT (create-only)"""
import json, sys
J = json.load(open(sys.argv[1], encoding="utf-8"))
new = {"Matt.10.26 1": ("the opening at 10:26", "NO: 10:26 stands inside the passage 10:24-10:31, so no edge rests on it; the row reads 10:26 as the conclusion drawn from 10:24-10:25, with therefore and with the pronoun that looks back to 10:25, and the ban on fear is a prohibition whether the form is called imperative or subjunctive"),
       "Matt.19.13 1": ("in either gender", "NO: the opening at 19:13 rests on the hands phrase, which 19:15 answers; the row leaves open whom the pronoun after the rebuke means (masculine in RP, neuter in SBLGNT) and picks neither parse")}
for k, (must, v) in new.items(): assert must in J[k], k; J[k] = v
json.dump(J, open(sys.argv[2], "x", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1); print("ok", len(J))
