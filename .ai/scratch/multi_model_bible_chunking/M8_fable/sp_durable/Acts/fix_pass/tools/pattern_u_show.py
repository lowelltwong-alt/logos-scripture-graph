"""Print selected sentences from pattern_u.json: the FALSE ones, or the NOSPAN ones whose words claim a whole run ('as one', 'undivided', 'whole', 'one long').
usage: pattern_u_show.py PATTERN_U.json false|nospan_runs"""
import json, re, sys
sys.stdout.reconfigure(encoding="utf-8")
J = json.load(open(sys.argv[1], encoding="utf-8")); mode = sys.argv[2]
for x in J["rows"]:
    bad = any(not ok for t in x["tests"] for ok in t["covered"].values())
    if mode == "false" and bad: print(x["entry"][-3:], x["field"], "|", x["sentence"])
    if mode == "nospan_runs" and not x["spans"] and re.search(r"as one|undivided|whole|one long|one scene|one visit|one unit|one piece", x["sentence"]):
        print(x["entry"][-3:], x["field"], "".join(x["who"]), "|", x["sentence"][:260], "|", [(t["reader"], t["my_reading_first"]) for t in x["tests"]])
