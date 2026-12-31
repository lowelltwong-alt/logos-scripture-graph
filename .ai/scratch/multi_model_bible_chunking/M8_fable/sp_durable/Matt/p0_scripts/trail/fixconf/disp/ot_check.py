"""For decisions given: the OPEN findings of dispose_final1 (index in the OPEN list, lane, text head) and the open tests whose decision matches (n, fields, regex, meaning), each run on the installed entries. usage: ot_check.py SP_MATT DEC..."""
import json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); B = Path(sys.argv[1]); X = B / "decision_trail/readers/fixconf"; DS = json.load(open(X / "dispose_final1.json", encoding="utf-8")); OT = json.load(open(X / "open_tests_all.json", encoding="utf-8"))
E = {e["decision_id"][-3:]: e for e in json.load(open(B / "disputes.json", encoding="utf-8"))["entries"]}; O = [x for x in DS if x["disposition"] == "OPEN"]
print("open findings", len(O), "tests", len(OT), "test ns", [t[0] for t in OT][:40])
for d in sys.argv[2:]:
    for i, x in enumerate(O):
        if x["decision"] == d: print("OPEN#%d" % i, d, x["lane"], "|", x["text"][:120])
    for n, dd, f, rx, why in OT:
        if dd == d:
            t = " ".join(json.dumps(E[d].get(z), ensure_ascii=False) for z in f.split("|")); m = re.search(rx, t, re.S); print("  test", n, f, "|", rx[:80], "|", why[:70], "|", "PASS" if m else "FAIL")
