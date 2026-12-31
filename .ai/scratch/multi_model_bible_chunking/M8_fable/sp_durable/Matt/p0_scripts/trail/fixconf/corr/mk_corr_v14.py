"""corrections.v14.json from the confirm lane FC's story findings: one correction per delta row, applied on the filed third-writing b-files (which already carry corrections.v13).
Each delta's 'was' must be exactly one v13 correction's 'new' for that decision and field (the sentence now standing); old = was, new = the delta's new; sources are that v13 correction's; reason = the delta's why; finding = the FC item.
v2: a delta whose sentence is in no v13 correction gives its own sources, and its "was" must stand exactly once in that field of the third-writing b-files beside CORR_V13.
usage: mk_corr_v14.v2.py CORR_V13 OUT DELTA... (OUT create-only)"""
import json, sys
C = json.load(open(sys.argv[1], encoding="utf-8"))["corrections"]; out = []; TWB = sorted(__import__("pathlib").Path(sys.argv[1]).parent.joinpath("third_writing").glob("b[0-9][0-9].json"))
for f in sys.argv[3:]:
    for d in json.load(open(f, encoding="utf-8")):
        m = [c for c in C if c["decision"] == d["decision"] and c["field"] == d["field"] and c["new"] == d["was"]]; assert len(m) == 1 or (not m and "sources" in d and sum(json.load(open(b, encoding="utf-8")).get(d["decision"], {}).get(d["field"], "").count(d["was"]) for b in TWB) == 1), (d["item"], len(m))
        out.append({"decision": d["decision"], "field": d["field"], "old": d["was"], "new": d["new"], "sources": d.get("sources") or m[0]["sources"], "reason": d["why"], "finding": "confirm lane FC, item %s (decision_trail/readers/FC/)" % d["item"]})
assert len({(x["decision"], x["field"], x["old"]) for x in out}) == len(out)
rec = {"schema": "m8_story_corrections.v1", "why": "Story sentences the confirm lane FC (one blind Sonnet lane in successive sittings, the orchestrating session's ruling 2 of 2026-12-22) found false or incomplete; each new wording is taken from the record's own words. Applied on the filed third-writing b-files, which already carry corrections.v13.", "corrections": out}
open(sys.argv[2], "x", encoding="utf-8", newline="\n").write(json.dumps(rec, ensure_ascii=False, indent=1) + "\n"); print("ok", len(out))
