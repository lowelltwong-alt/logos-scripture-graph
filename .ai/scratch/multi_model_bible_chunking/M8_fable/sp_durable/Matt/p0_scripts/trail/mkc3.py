"""corrections.v3.json: v2b plus C6's own division at 19:3 in the stories of 210 and 122 (facts C1 and C2). usage: mkc3.py V2B.json STORIES.json OUT.json (create-only; each old sentence copied from the stories file)"""
import json, re, sys
d = json.load(open(sys.argv[1], encoding="utf-8")); S = json.load(open(sys.argv[2], encoding="utf-8")); SPL = lambda t: [x for x in re.split(r"(?<=[.?!])\s+", t.strip()) if x]
why = "The writer had fact C1, the confirm reader's own division, and did not use it; the end review's question on 19:2/19:3 rests on it."
new = {"210": "The confirm reader had begun a new passage at 19:3 in its own division and called it clear, and it then passed this passage without a note.",
       "122": "The confirm reader had begun a new passage at 19:3 in its own division and called it clear, and a start at 19:10 close; it then passed this passage and wrote no note."}
for k, n in new.items():
    st = S[k]["story"]; old = [x for x in SPL(st if isinstance(st, str) else " ".join(st)) if x.startswith("The confirm reader") and "pass" in x]; assert len(old) == 1, (k, old)
    d["corrections"].append({"decision": k, "field": "story", "old": old[0], "new": n, "sources": ["C1", "C2"], "reason": why}); print(k, "|", old[0], "->", n)
d["why"] += " v3 adds C6's own division at 19:3 to the stories of 210 and 122."
open(sys.argv[3], "x", encoding="utf-8", newline="\n").write(json.dumps(d, ensure_ascii=False, indent=1) + "\n")
