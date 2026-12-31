"""Check a story writer's file against the STANDARD's rules (campaign/decision_index/STANDARD_DRAFT.v1.md, the disputes entry form) and its share's ids.
STORIES.json maps each decision id of IDS.json to {reason, still_open, would_change_it, story, by, date}; for M8-Acts-120 and M8-Acts-121 only story, by and date
(the judge's own words are used for the rest). Refuses, naming each fault: an id missing or extra; a field missing or empty; reason under 12 words, naming no verse
(C:V), or the same as another entry's; story under 4 or over 8 sentences (words quoted inside a sentence do not end it); a unit id, lane name or tier word in the
story; by not 'claude-opus-5-5' ('claude-opus-5-6' for M8-Acts-048, R243 point 5). Prints one line per fault and a summary. Exit 0 = no fault.
usage: check_stories_acts.py STORIES.json IDS.json"""
import json, re, sys
sys.stdout.reconfigure(encoding="utf-8")
st, ids = json.load(open(sys.argv[1], encoding="utf-8")), json.load(open(sys.argv[2], encoding="utf-8")); bad = []
JUDGED = {"M8-Acts-120", "M8-Acts-121"}; VERSE = re.compile(r"\b\d{1,2}:\d{1,2}\b")
BANNED = re.compile(r"\bM8-Acts-\d+|\b(?:FX[1-3]|CR[1-4]|RF|RS|SW[1-5])\b|\b(?:EXTRACTED|MEASURED|INFERRED|REPORTED|ASSUMED|TRANSCRIBED|UNAVAILABLE)\b")


def nsent(s):
    s = re.sub(r"«[^»]*»|“[^”]*”|\"[^\"]*\"|'[^']*'", "Q", s)
    return len([x for x in re.split(r"(?<=[.!?])\s+", s.strip()) if x.strip()])


for k in sorted(set(ids) ^ set(st)): bad.append("%s: %s" % (k, "missing" if k in ids else "not in this share"))
reasons = {}
for k in [k for k in ids if k in st]:
    e = st[k]; need = ("story", "by", "date") if k in JUDGED else ("reason", "still_open", "would_change_it", "story", "by", "date")
    for f in need:
        if not isinstance(e.get(f), str) or not e[f].strip(): bad.append("%s: field %s missing or empty" % (k, f))
    if e.get("by") != ("claude-opus-5-6" if k == "M8-Acts-048" else "claude-opus-5-5"): bad.append("%s: by is not the model as recorded" % k)
    if k not in JUDGED and isinstance(e.get("reason"), str):
        r = e["reason"]
        if len(r.split()) < 12: bad.append("%s: reason has %d words, under 12" % (k, len(r.split())))
        if not VERSE.search(r): bad.append("%s: reason names no verse (C:V)" % k)
        if r in reasons: bad.append("%s: reason is the same as %s's" % (k, reasons[r]))
        reasons[r] = k
    if isinstance(e.get("story"), str):
        n = nsent(e["story"])
        if not 4 <= n <= 8: bad.append("%s: story has %d sentences, not 4 to 8" % (k, n))
        m = BANNED.search(e["story"])
        if m: bad.append("%s: story holds %r (no unit ids, lane names or tier words)" % (k, m.group(0)))
for b in bad: print("FAULT " + b)
print(json.dumps({"entries": len(st), "ids": len(ids), "faults": len(bad)})); sys.exit(1 if bad else 0)
