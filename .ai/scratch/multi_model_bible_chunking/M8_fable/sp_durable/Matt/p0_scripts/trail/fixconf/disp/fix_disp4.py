"""gen_dispositions.v4.py from v3: sitting 4 has run. Its verdicts (decision_trail/readers/FC/s4/fc_verdicts_FC_s4.json) replace the 'waits on sitting 4' note: true -> confirmed in sitting 4;
R010 cannot_tell -> plus the marks check decision_trail/readers/FC/s4/r010_marks_check.v1.json (PASS); other verdicts are followed to the end-review items of addendum_5 and addendum_6.
usage: fix_disp4.py IN OUT"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
def rep(old, new):
    global t; assert t.count(old) == 1, old[:60]; t = t.replace(old, new)
rep('''"provenance": "decision_trail/readers/FC/provenance_check_13.v1.json",''', '''"provenance": "decision_trail/readers/FC/provenance_check_13.v1.json", "fc_s4": "decision_trail/readers/FC/s4/fc_verdicts_FC_s4.json", "addendum_6": "fable_end_review/routed_items.addendum_6.jsonl", "r010_marks": "decision_trail/readers/FC/s4/r010_marks_check.v1.json",''')
rep('''INV = J(F["inventory"])["items"]; A4 = JL(F["addendum_4"]); A5 = JL(F["addendum_5"]);''', '''INV = J(F["inventory"])["items"]; A4 = JL(F["addendum_4"]); A5 = JL(F["addendum_5"]) + JL(F["addendum_6"]); D4 = J(F["fc_s4"]); V4 = {v["id"]: v["verdict"] for v in (D4.get("verdicts") or D4.get("items") or D4)}; RM = J(F["r010_marks"])["verdict"];''')
rep('''    if i in S4: out.append("shown again in sitting 4 (course C; waits on Lowell's decision)")''', '''    if i in S4:
        v4 = V4[i]; out.append("sitting 4 (matt_fixconf_FC_a1#e4): %s" % v4)
        if i == "R010" and v4 == "cannot_tell": out.append("its marks claims checked by script: r010_marks_check %s" % RM)
        if v4 == "false": out += ["end review: %s" % x["id"] for x in A5 if x["id"].startswith("FCPOS") and "M8-Matt-" + IT[i]["decision"] in x["decision_ids"]]''')
rep('''"waits": any("sitting 4" in z for z in f),''', '''"waits": False,''')
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t); print("ok")
