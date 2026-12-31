"""Print every tested sentence of the given entries with each reader's my_reading_first and closeness, and the coverage result.
usage: pattern_u_entries.py PATTERN_U.json NNN ..."""
import json, sys
sys.stdout.reconfigure(encoding="utf-8")
J = json.load(open(sys.argv[1], encoding="utf-8")); want = {"M8-Acts-" + x for x in sys.argv[2:]}
for x in J["rows"]:
    if x["entry"] in want:
        print(x["entry"][-3:], x["field"], "".join(x["who"]), "|", x["sentence"][:300])
        for t in x["tests"]: print("    ", t["reader"], t["my_reading_first"], t["closeness"], t["covered"])
