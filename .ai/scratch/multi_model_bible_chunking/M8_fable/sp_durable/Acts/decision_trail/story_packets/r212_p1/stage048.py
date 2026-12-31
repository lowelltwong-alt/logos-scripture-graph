"""Stage the entry for M8-Acts-048 (R212 point 1, R243 point 5): facts from gen_disputes_acts.py's own output, words from words.json, writer claude-opus-5-6.
usage (from SP): stage048.py FACTS.json WORDS.json DAY.txt DISPUTES_IN OUTDIR"""
import hashlib, json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
fp, wp, day, dp, od = sys.argv[1:6]; ME = "claude-opus-5-6"; ID = "M8-Acts-048"; day = Path(day).read_text().strip(); J = lambda p: json.loads(Path(p).read_text(encoding="utf-8")); F, W = J(fp), J(wp)  # noqa: E731
db = Path(dp).read_bytes(); D = json.loads(db); sha = lambda b: hashlib.sha256(b).hexdigest()[:12]  # noqa: E731
assert F["rows_sha256"] == D["rows_sha256"]; [f] = F["entries"]; assert f["decision_id"] == ID and ID not in {e["decision_id"] for e in D["entries"]}
rows = [json.loads(l)["decision_id"] for l in Path(D["rows_file"].replace("sp_durable/", "")).read_text(encoding="utf-8").splitlines() if l.strip()]
like = next(e for e in D["entries"] if e["decision_id"] == "M8-Acts-047"); e = json.loads(json.dumps(f))
e["ruling"].update(reason=W["reason"], reason_written_by="the story writer (%s), in plain words, from the records on file" % ME)
for k in ("still_open", "would_change_it", "story"): e[k] = W[k]
e["story_by"], e["story_date"] = ME, day
want = [k for k in like if k != "end_review_items"]; assert set(e) == set(want), (set(e) ^ set(want)); e = {k: e[k] for k in want}; assert list(e["ruling"]) == list(like["ruling"]), e["ruling"].keys()
old = [x["decision_id"] for x in D["entries"]]; D["entries"].append(e); D["entries"].sort(key=lambda x: rows.index(x["decision_id"])); assert [x["decision_id"] for x in D["entries"] if x["decision_id"] != ID] == old, "order"
assert (json.dumps(json.loads(db), ensure_ascii=False, indent=1) + "\n").encode("utf-8") == db
o = Path(od); out = (json.dumps(D, ensure_ascii=False, indent=1) + "\n").encode("utf-8"); (o / "disputes_step1.json").write_bytes(out)
S = {x["decision_id"]: {"reason": x["ruling"].get("reason"), "still_open": x["still_open"], "would_change_it": x["would_change_it"], "story": x["story"], "by": x["story_by"], "date": x["story_date"]} for x in D["entries"]}
(o / "stories_all.json").write_bytes((json.dumps(S, ensure_ascii=False, indent=1) + "\n").encode("utf-8")); (o / "ids_all.json").write_bytes((json.dumps(sorted(S), indent=1) + "\n").encode("utf-8"))
print(json.dumps({"entries": len(D["entries"]), "in": sha(db), "out": sha(out), "story_dates_seen": sorted({x["story_date"] for x in D["entries"]}), "top": {k: v for k, v in D.items() if k != "entries"}}, ensure_ascii=False)[:2500])
