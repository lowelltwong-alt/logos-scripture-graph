"""dispose_final1 OPEN rows: state counts, why heads, and whether worklist_final1 has the same rows. usage: open_disp.py SP_MATT"""
import json, sys
from collections import Counter
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); B = Path(sys.argv[1]) / "decision_trail/readers/fixconf"; D = json.load(open(B / "dispose_final1.json", encoding="utf-8")); W = json.load(open(B / "worklist_final1.json", encoding="utf-8"))
O = [x for x in D if x["disposition"] == "OPEN"]; print(len(O), Counter(x["state"] for x in O)); print(Counter(x["why"][:110] for x in O).most_common(4)); print("worklist", len(W), "same as dispose:", W == D)
