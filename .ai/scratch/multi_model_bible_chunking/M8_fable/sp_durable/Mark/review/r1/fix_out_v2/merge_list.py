"""FIX_LIST.v2.json: the list the fix pass was given, with addendum 1 and orchestrator edit 1 written into items 2 and 1. usage: merge_list.py LIST ADDENDUM OUT"""
import hashlib, json, sys
b = open(sys.argv[1], "rb").read(); a = open(sys.argv[2], "rb").read(); L = json.loads(b); A = json.loads(a); h = lambda x: hashlib.sha256(x).hexdigest(); assert A["list_sha256"] == h(b)
I = {x["n"]: x for x in L["items"]}; p, q = "id W9-007, confidence medium; and", "id W9-007, confidence medium_low; and"; assert I[2]["should_stand"].count(p) == 1; I[2]["should_stand"] = I[2]["should_stand"].replace(p, q)
s = "One row, 11:1-11:11, id W8-001, confidence high."; assert I[1]["should_stand"].count(s) == 1; I[1]["should_stand"] = I[1]["should_stand"].replace(s, s + " It carries no question for the end review, so its flag for that review is false.")
L["merged_from"] = {"list_sha256": h(b), "addendum_1_sha256": h(a), "orchestrator_edit_1": "Mark/review/r1/fix_out_v2/orch_edit_1.py"}
open(sys.argv[3], "w", encoding="utf-8", newline="\n").write(json.dumps(L, ensure_ascii=False, indent=1) + "\n")
