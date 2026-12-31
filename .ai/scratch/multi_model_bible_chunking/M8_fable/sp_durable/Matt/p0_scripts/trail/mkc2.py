"""corrections.v2.json: v1 plus the hand corrections to the second part of T3. usage: mkc2.py V1.json STORIES.json OUT.json (create-only; each old sentence is copied from the stories file)"""
import json, re, sys
d = json.load(open(sys.argv[1], encoding="utf-8")); S = json.load(open(sys.argv[2], encoding="utf-8")); st = S["088"]["story"]; st = st if isinstance(st, str) else " ".join(st)
sent = [x for x in re.split(r"(?<=[.?!])\s+", st.strip()) if x]; a = [x for x in sent if x.endswith("and it waited for his answer.")]; b = [x for x in sent if x.startswith("He chose to start a new passage at 13:53")]; assert len(a) == len(b) == 1
why = "Lowell's pronouns are not recorded; the record names the owner instead of guessing them."
d["corrections"] += [{"decision": "088", "field": "story", "old": a[0], "new": a[0].replace("waited for his answer.", "waited for the owner's answer."), "sources": ["K"], "reason": why},
                     {"decision": "088", "field": "story", "old": b[0], "new": "The owner" + b[0][2:], "sources": ["K", "N"], "reason": why}]
d["why"] += " v2 (2026-12-21) adds two corrections to the second part of T3 (decision 088)."
open(sys.argv[3], "x", encoding="utf-8", newline="\n").write(json.dumps(d, ensure_ascii=False, indent=1) + "\n"); print(len(d["corrections"])); [print(c["new"][:200]) for c in d["corrections"][-2:]]
