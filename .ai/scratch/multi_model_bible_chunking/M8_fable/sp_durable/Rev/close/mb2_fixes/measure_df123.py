"""Measure a scholar record against DF-1..DF-3 must_show_after (boss ruling rev_merged_close_boss_mb2_a1). usage: RECORD"""
import re, sys, json, collections
t = open(sys.argv[1], encoding="utf-8").read()
s3 = t[t.index("\n## 3. "):t.index("\n## 4. ")]
cnt = {}
for blk in re.split(r"(?m)^(?=### )", s3)[1:]:
    m = re.search(r"Recorded changes to this entry in the revision logs: (\d+)\.", blk)
    if m: cnt[blk.split("\n", 1)[0][4:].split(" — ")[0]] = int(m.group(1))
nz = {k: v for k, v in cnt.items() if v}
out = {"count_lines": {"total": len(cnt), "printing_0": sum(1 for v in cnt.values() if not v), "printing_more": len(nz), "sum": sum(cnt.values())}, "nonzero": nz,
       "print_0_check": {k: cnt.get(k) for k in ("Revelation 8:8–9", "Revelation 8:12", "Revelation 10:1–7")},
       "section_4": re.findall(r"- The revision of drafting part ([^\n]*?changes on \d+ passages)", t)}
subs = list(re.finditer(r"landed ids?", t)); P = r"Revelation \d+:\d+(?:–\d+(?::\d+)?)?"
after = []
for m in subs:
    mm = re.match(r"\s+(%s(?:(?:,\s*(?:and\s+)?|\s+and\s+)%s)*)" % (P, P), t[m.end():m.end() + 200])
    after += re.findall(P, mm.group(1)) if mm else []
out["landed_id_substrings"] = len(subs); out["passages_after"] = len(after)
out["passages_after_counts"] = dict(sorted(collections.Counter(a.replace("Revelation ", "") for a in after).items()))
pair = re.findall(r"Revelation (\d+:\d+(?:–\d+(?::\d+)?)?) \((?:[^()]*?, )?landed id Revelation (\d+:\d+(?:–\d+(?::\d+)?)?)\)", t)
out["paired"] = len(pair); out["paired_unequal"] = sorted({p for p in pair if p[0] != p[1]})
out["no_ruling_in_s3"] = s3.count("No ruling on this finding stands in the reports this record reads.")
out["ruled_in_note_lines"] = s3.count("in its answer to a question, ruled on this finding in this note:")
print(json.dumps(out, ensure_ascii=False, indent=0))
