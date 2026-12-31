"""story_grades.py DISPUTES ROWS: every grade word in a story or an entry's own sentence, beside the grade of its row. Exact words (high, medium, medium_low, medium low, low) must equal the row's grade; looser words (fairly low, lowest, weak grade) are listed with it."""
import json, re, sys, collections
E = json.load(open(sys.argv[1], encoding="utf-8"))["entries"]; R = {}
for l in open(sys.argv[2], encoding="utf-8"): r = json.loads(l); R[r["decision_id"]] = (r["confidence"], r["span"].replace("Rev.", ""))
G = re.compile(r"(?:\b(?:fairly |very |quite |rather )?(?:low(?:est|er)?|high(?:est|er)?|medium(?:[ _-]low|[ _]high)?|middling|below medium)\b[^.;,]{0,14}\b(?:grade|confidence)\b)|(?:\b(?:grade|graded|confidence)\b[^.;]{0,40}\b(?:medium(?:[ _-]low|[ _]high)?|low(?:est|er)?|high(?:est|er)?)\b)", re.I); n = collections.Counter()
for e in E:
    g = [R[d] for d in e["decision_id"].split()]
    for f in ("story", "before_after", "title", "listed_because"):
        s = e.get(f); s = s if isinstance(s, str) else json.dumps(s, ensure_ascii=False)
        for m in G.finditer(s): n[f] += 1; w = m[0].lower().replace("_", " ").replace("medium-low", "medium low"); key = "low" if re.search(r"\blowest\b", w) else next((k for k in ("medium low", "medium high", "medium", "high", "low") if re.search(r"\b%s\b" % k, w)), "?"); have = {x[0].replace("_", " ") for x in g}; print("same " if key in have else "LOOK ", f, e["decision_id"], [x[0] for x in g], "|", s[max(0, m.start() - 40):m.end() + 40].replace("\n", " ")) if f == "story" or key not in have else None
print(dict(n))
