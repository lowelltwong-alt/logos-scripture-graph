"""corrections.v11: the two story corrections after K5 (049 still_open: one sentence appended from N; 014 still_open: the second sentence names the Fable reader's question too).
Refused unless each old sentence stands in the current stories and each cited fact code exists for that decision in the facts. usage: mk_corr_v11.py STORIES.json FACTS.json OUT.json (create-only)"""
import json, sys
T = json.load(open(sys.argv[1], encoding="utf-8")); F = json.load(open(sys.argv[2], encoding="utf-8")); g = lambda d: T.get("M8-Matt-" + d) or T[d]  # noqa: E731
FD = {x["decision_id"][-3:]: x for x in F}; fx = lambda d: FD[d]  # noqa: E731
o14 = "The Sonnet reader sent on whether the three tests are three passages or one episode, 4:1-4:11, and our side sent on the same question and whether the breaks at 4:4/4:5 and 4:7/4:8 are supported by the text alone, since neither reader drew them in its own first division or listed them as doubtful."
n14 = "Both readers sent on whether the three tests are three passages or one episode, 4:1-4:11, the Fable reader adding that the three passages stand or fall together, and our side sent on the same question and whether the breaks at 4:4/4:5 and 4:7/4:8 are supported by the text alone, since neither reader drew them in its own first division or listed them as doubtful."
n49 = "Our division as it now stands notes that the Byzantine edition marks a paragraph at 9:10 but the English translation used here does not: its paragraphs begin at 9:9, 9:12 and 9:14."
C = [{"decision": "014", "field": "still_open", "old": o14, "new": n14, "sources": sys.argv[4].split(",")},
     {"decision": "049", "field": "still_open", "after_last": True, "new": n49, "sources": ["N"]}]
assert o14 in g("014")["still_open"], "014 old not found"
for c in C:
    f = fx(c["decision"]); keys = set(f.get("facts", f)) if isinstance(f, dict) else set()
    miss = [s for s in c["sources"] if s not in keys]; assert not miss, (c["decision"], miss, sorted(keys))
json.dump({"schema": "m8_story_corrections.v1", "why": "K5, the one blind confirm lane after the third writing: 049's still_open passed on the Sonnet reader's claim that the WEB marks 9:10 without saying the WEB does not (story false); 014's still_open named only the Sonnet reader's question though the Fable reader sent the same one on (story incomplete). Both by hand, from the facts named.", "corrections": C},
          open(sys.argv[3], "x", encoding="utf-8", newline="\n"), indent=1); print("ok", [c["sources"] for c in C])
