"""One new entry from the generator's own facts plus the story writer's words, in entry 048's form.
usage (SP): stage_entry.py FACTS.json WORDS.json DAY.txt OUT_ENTRY.json"""
import json, sys
from pathlib import Path
import hashlib as _h, os as _o  # the record all findings are applied to is version 547a80cc4373: its saved copy once the corrected record is in force
BASE = next(p for p in ("Acts/disputes.json.pre_547a80cc4373", "Acts/disputes.json") if _o.path.exists(p)); assert _h.sha256(open(BASE, "rb").read()).hexdigest()[:12] == "547a80cc4373", BASE
fp, wp, dp, op = sys.argv[1:5]; ME = "claude-opus-5-6"; J = lambda p: json.loads(Path(p).read_text(encoding="utf-8")); F, W, D = J(fp), J(wp), J(BASE)  # noqa: E731
assert F["rows_sha256"] == D["rows_sha256"]; [e] = F["entries"]; u = e["decision_id"]; assert u not in {x["decision_id"] for x in D["entries"]}
named = [i for f in Path("Acts/fable_end_review").glob("routed_items*.jsonl") for i in map(json.loads, f.read_text(encoding="utf-8").splitlines()) if u in i["decision_ids"]]; assert bool(named) == bool(e.get("end_review_items")), named
like = next(x for x in D["entries"] if x["decision_id"] == "M8-Acts-048")
e["ruling"].update(reason=W["reason"], reason_written_by="the story writer (%s), in plain words, from the records on file" % ME)
for k in ("still_open", "would_change_it", "story"): e[k] = W[k]
e["story_by"], e["story_date"] = ME, Path(dp).read_text().strip()
want = [k for k in like if k != "end_review_items"] + (["end_review_items"] if named else []); assert set(e) == set(want), set(e) ^ set(want); assert list(e["ruling"]) == list(like["ruling"])
Path(op).write_text(json.dumps({k: e[k] for k in want}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n"); print(u, "routed items naming it:", len(named), "| top level:", {k: str(v)[:60] for k, v in D.items() if k != "entries"})
