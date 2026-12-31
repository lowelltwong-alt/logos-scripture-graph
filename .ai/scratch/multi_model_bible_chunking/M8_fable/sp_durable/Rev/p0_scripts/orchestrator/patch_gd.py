from pathlib import Path
p = Path("gen_disputes_rev.py"); t = p.read_text(encoding="utf-8")
def sub(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a[:60]); t = t.replace(a, b)
# one decision about one seam is one entry, even when both passages beside it are hard
sub('''rs = collections.Counter(e["ruling"]["reason"] for e in entries)''', '''merged, by_reason = [], {}
for e in entries:
    k = e["ruling"]["reason"]
    if k in by_reason:
        m = by_reason[k]; m["spans"] += e["spans"]; m["decision_id"] += " " + e["decision_id"]; m["title"] += " and " + e["title"].replace("Revelation ", "")
        m["listed_because"] = list(dict.fromkeys(m["listed_because"] + e["listed_because"])); m["before_after"] += " " + e["before_after"]; m["outcome"] += " " + e["outcome"]
        for a_, b_ in zip(m["positions"], e["positions"]): a_["view"] = (a_["view"] if a_["view"].startswith("On ") else "On %s: " % name(m["spans"][0]) + a_["view"]) + " On %s: " % name(e["spans"][0]) + b_["view"]
        for f in ("rival", "escalation", "still_open", "would_change_it"):
            if e[f] not in m[f]: m[f] = e[f] if m[f] in ("UNAVAILABLE", "Nothing is recorded as open on it.") or m[f].startswith("Not sent up") else m[f] if e[f] in ("UNAVAILABLE", "Nothing is recorded as open on it.") or e[f].startswith("Not sent up") else m[f] + " " + e[f]
        if m["story"] == "PENDING": m.update({f: e[f] for f in ("story", "story_by", "story_date")})
    else: by_reason[k] = e; merged.append(e)
entries = merged
# double quotes are kept for Scripture: a record's own quoted words go in single quotes
sq = lambda t: re.sub(r'[“"]([^“”"]*)[”"]', "\\u2018\\\\1\\u2019", t)
for e in entries:
    for f in ("rival", "escalation", "before_after", "outcome", "still_open", "would_change_it"): e[f] = sq(e[f])
    for q in e["positions"]: q["view"] = sq(q["view"])
    for f in ("decision", "reason"): e["ruling"][f] = sq(e["ruling"][f])
rs = collections.Counter(e["ruling"]["reason"] for e in entries)''')
sub('''dec = "At %s: %s" % (at, cut(d["decision"], 300))''', '''reason = reason if re.search(r"\\d+:\\d+", reason) else "At %s. %s" % (at, reason); dec = "At %s: %s" % (at, cut(d["decision"], 300))''')
p.write_text(t, encoding="utf-8", newline="\n"); compile(t, "g", "exec")
