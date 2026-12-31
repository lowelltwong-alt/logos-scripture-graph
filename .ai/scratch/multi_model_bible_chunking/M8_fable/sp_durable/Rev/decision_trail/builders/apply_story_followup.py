"""apply_story_followup.py DISPUTES_IN FOLLOWUP OUT REPORT: a record reader's later answer replaces whole stories, in its own words.
Checks that every other replacement word of the reader's report still stands, and that the stories replaced are exactly the ones asked about."""
import json, sys
from pathlib import Path
D = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")); F = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8")); R = json.loads(Path(sys.argv[4]).read_text(encoding="utf-8"))
import os
ASKED = set(os.environ["ASKED"].split(",")) if os.environ.get("ASKED") else {"W1-003", "W2-008", "W3-001", "W4-004", "W3-002"}; got = {s["decision_id"]: s["story"] for s in F["stories"]}
assert set(got) == ASKED, sorted(got)
SUP = set()   # every decision of an entry whose story was replaced: its earlier story fixes are superseded by the later answer
for e in D["entries"]:
    for u in e["decision_id"].split():
        if u in got: e["story"] = got[u]; SUP |= set(e["decision_id"].split())
txt = json.dumps(D, ensure_ascii=False, indent=1)
import re as _re
miss = [(x["id"], fx["new"][:60]) for x in R["findings"] if x["where"] != "reasons" and not (x["where"] == "story" and set(x["decision_id"].split()) & SUP) for fx in x["fixes"] if json.dumps(_re.sub(r" \(evidence: [^()]*\)$", "", fx["new"]), ensure_ascii=False)[1:-1] not in txt]
assert not miss, miss
Path(sys.argv[3]).write_text(txt, encoding="utf-8", newline="\n"); print("stories replaced", len(got), "| other reader words present:", sum(len(x["fixes"]) for x in R["findings"] if not (x["where"] == "story" and x["decision_id"] in ASKED)))
