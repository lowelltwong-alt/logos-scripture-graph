"""corrections.v4.json: v3 plus the index session's point on 172 and 173: their still_open says how the judge's division settled the two readers' questions sent on there (the Sonnet reader's at 25:46, the Fable reader's at 26:1) and what it left open.
usage: mkc4.py V3.json STORIES.json OUT.json (create-only; each old sentence copied from the stories file)"""
import json, re, sys
d = json.load(open(sys.argv[1], encoding="utf-8")); S = json.load(open(sys.argv[2], encoding="utf-8")); SPL = lambda t: [x for x in re.split(r"(?<=[.?!])\s+", t.strip()) if x]  # noqa: E731
new = {"172": ("The Sonnet reader sent on to the end review",
               "The Sonnet reader sent on to the end review where the scene ends and the closing begins, and the judge's division settled that at 25:46/26:1; the Fable reader sent on whether 26:1-2 closes the speech or opens the passion, and the division made those two verses a passage of their own but left open to which larger part they belong; our side sent on a note on 25:46, whose reading is disputed and on which no edge rests."),
       "173": ("The Fable reader sent on to the end review",
               "The Fable reader sent on to the end review whether these verses close the speech or open the passion, and whether they may stand as a passage of their own, and the Sonnet reader where the scene before them ends; the judge's division settled the second and third questions, with a passage of its own at 26:1-26:2 and the hinge at 25:46/26:1, and left open to which larger part the two verses belong, and our side sent on whether our plan was read rightly for this place.")}
for k, (start, n) in new.items():
    old = [x for x in SPL(S[k]["still_open"]) if x.startswith(start)]; assert len(old) == 1, (k, old)
    d["corrections"].append({"decision": k, "field": "still_open", "old": old[0], "new": n, "sources": ["S3", "F3", "J1", "Q"], "reason": "The index session (2026-12-21): the entry must say how the judge settled the questions both readers had sent on here, or the index counts them as open and cannot match them with the settlement."})
d["why"] += " v4 adds the settlement of the readers' questions to the still_open of 172 and 173."
open(sys.argv[3], "x", encoding="utf-8", newline="\n").write(json.dumps(d, ensure_ascii=False, indent=1) + "\n"); print(len(d["corrections"]))
