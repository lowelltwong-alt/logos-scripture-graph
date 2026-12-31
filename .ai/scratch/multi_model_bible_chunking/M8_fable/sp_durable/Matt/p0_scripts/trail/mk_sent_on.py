"""corrections.v3.json: v2 plus one script-written sentence in "still open" for each story whose passage was sent on to the end review only after its story was written (the lists built on the final rows). The sentence names only the items that were not in the facts the writer had.
usage: mk_sent_on.py CORR_V2.json FACTS_WRITERS_HAD.json [FACTS_WRITERS_HAD.json ...] -- FACTS_NOW.json STORIES.json OUT.json   (create-only; only stories with no S3, F3 or Q source in still_open get a sentence)"""
import json, re, sys
i = sys.argv.index("--"); d = json.load(open(sys.argv[1], encoding="utf-8")); had = {}
for p in sys.argv[2:i]:
    for e in json.load(open(p, encoding="utf-8")): had.setdefault(e["decision_id"][-3:], set()).update(x.strip() for x in (e["facts"].get("Q") or {}).get("at", "").split(",") if x.strip())
NOW = {e["decision_id"][-3:]: e for e in json.load(open(sys.argv[i + 1], encoding="utf-8"))}; S = json.load(open(sys.argv[i + 2], encoding="utf-8"))
LAB = {"JUDGE": "a doubt named in the ruling on where the readers disagreed", "ROWQ": "a question the passage's own record names", "CAPITALS": "whether our breaks hold at verses SBLGNT opens without a capital",
       "CONFIRM-NOTES": "a checking reader's note that a seam here is close", "SHOWN": "a break drawn first only by readers who had been shown it", "CLOSE": "the ruling's rule for the closing sentences"}
LAB2 = {**LAB, "JUDGE": "doubts named in the ruling on where the readers disagreed", "ROWQ": "questions the passage's own record names"}
n = 0
for k, v in S.items():
    if {"S3", "F3", "Q"} & {x for q in v["sources"]["still_open"] for x in q}: continue
    q = NOW[k]["facts"].get("Q")
    if not q: continue
    new = [x.strip() for x in q["at"].split(",") if x.strip() and x.strip() not in had.get(k, set())]; assert new, k
    G = {}
    for x in new: G.setdefault(re.sub(r"-\d+$", "", x), []).append(x)
    two = lambda xs: xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]  # noqa: E731
    parts = ["%s (%s)" % (two(xs), LAB2[g] if len(xs) > 1 else LAB[g]) for g, xs in G.items()]; lst = parts[0] if len(parts) == 1 else ", ".join(parts[:-1]) + " and " + parts[-1]
    d["corrections"].append({"decision": k, "field": "still_open", "after_last": True, "new": "After this story was written, the end-review list made once the passages were final named this passage in %s." % lst, "sources": ["Q"],
                             "reason": "Script-written by p0_scripts/trail/mk_sent_on.py: the passage was sent on to the end review only after its story was written, so the writer had no fact Q for it."}); n += 1
d["why"] += " v3 adds one script-written sentence to the still_open of %d stories whose passage was sent on to the end review after the story was written." % n
open(sys.argv[i + 3], "x", encoding="utf-8", newline="\n").write(json.dumps(d, ensure_ascii=False, indent=1) + "\n"); print(n, "sentences"); [print(c["decision"], c["new"][:230]) for c in d["corrections"][-n:]]
