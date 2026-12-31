"""Give corrections 12 and 13 (decision 088) the writer's own source lists for the sentences they replace. usage: fixc2.py STORIES.json CORR_IN.json CORR_OUT.json (create-only)"""
import json, re, sys
v = json.load(open(sys.argv[1], encoding="utf-8"))["088"]; st = v["story"] if isinstance(v["story"], str) else " ".join(v["story"]); sent = [x for x in re.split(r"(?<=[.?!])\s+", st.strip()) if x]; src = v["sources"]["story"]; assert len(sent) == len(src), (len(sent), len(src))
d = json.load(open(sys.argv[2], encoding="utf-8"))
for c in d["corrections"][-2:]:
    i = sent.index(c["old"]); c["sources"] = src[i]; print(i, src[i], c["new"][:90])
open(sys.argv[3], "x", encoding="utf-8", newline="\n").write(json.dumps(d, ensure_ascii=False, indent=1) + "\n")
