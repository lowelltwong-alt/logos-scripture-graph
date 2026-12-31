"""Write the new stories as b04.json in a stories folder (create-only file), each field one or more sentences with its sources; 'by' names the orchestrating session; 'date' from the clock.
usage: add_new_stories.py ITEMS.json STORIES_DIR"""
import datetime, json, re, sys
from pathlib import Path
I = json.load(open(sys.argv[1], encoding="utf-8")); out = {}; SPL = lambda x: [y for y in re.split(r"(?<=[.?!])\s+", x.strip()) if y]
for d, s in I["stories"].items():
    e = {f: s[f][0] for f in ("reason", "story", "would_change_it", "still_open")}
    for f in e: assert len(SPL(e[f])) == 1, (d, f)
    e["sources"] = {f: [s[f][1]] for f in ("reason", "story", "would_change_it", "still_open")}
    e["by"] = "the orchestrating session (claude-opus-5-5), from the record's own words, after routed_items.addendum_4 (WEBHEAD-01) named the passage; items in Matt/p0_scripts/trail/story_items_c13/new_stories.items.json"
    e["date"] = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d"); out[d] = e
p = Path(sys.argv[2]) / "b04.json"; p.open("x", encoding="utf-8", newline="\n").write(json.dumps(out, ensure_ascii=False, indent=1) + "\n"); print("wrote", p.name, len(out))
