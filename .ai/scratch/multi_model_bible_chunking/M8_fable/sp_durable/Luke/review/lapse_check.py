"""Fable sittings 1 and 2 did not re-read their brief after a compaction. Which verdict files were written after it, and does every verdict in them have every field the brief asks for?
usage: lapse_check.py OUT.json LANE=RECORD.jsonl=FILED_DIR=OUT_DIR ...  (written_at is the file time in the lane's own OUT)"""
import datetime as dt, json, re, sys
from pathlib import Path
o = {}
for a in sys.argv[2:]:
    lane, rec, d, out = a.split("="); cut, brief_reads, writes = [], [], {}
    for l in open(rec, encoding="utf-8"):
        try: r = json.loads(l)
        except ValueError: continue
        ts = str(r.get("timestamp") or ""); c = (r.get("message") or {}).get("content")
        if r.get("subtype") == "compact_boundary" or r.get("isCompactSummary"): cut.append(ts)
        for b in c if isinstance(c, list) else []:
            if isinstance(b, dict) and b.get("type") == "tool_use":
                s = json.dumps(b.get("input"))
                if "BRIEF_READER_" in s and ts: brief_reads.append(ts)
    res = {"compactions": sorted(set(cut)), "brief_opened_at": sorted(set(brief_reads)), "files": {}}
    for f in sorted(Path(d).glob("R[0-9][0-9].json")):
        j = json.loads(f.read_text(encoding="utf-8")); L = j if isinstance(j, list) else j.get("verdicts") or j["rows"]; bad = []
        for x in L:
            need = [k for k in ("decision_id", "verdict", "closeness", "strongest_rival", "checked") if not x.get(k)] + (["note"] if "note" not in x else []) + (["kind", "note"] if x["verdict"] != "keep" and not (x.get("kind") and x.get("note")) else [])
            if x.get("closeness") not in ("clear", "close", "very close"): need.append("closeness value")
            if not re.search(r"\d+:\d+", str(x.get("strongest_rival"))): need.append("a verse in strongest_rival")
            need += ["checked field"] * sum(1 for c in x.get("checked") or [] if not (c.get("claim") and c.get("ref") and c.get("words")))
            if need: bad.append([x["decision_id"], need])
        w = dt.datetime.fromtimestamp((Path(out) / f.name).stat().st_mtime, dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"); after = any(cut) and w > min(x for x in cut if x); n = [len(x.get("checked") or []) for x in L]
        res["files"][f.name] = {"written_at": w, "after_the_compaction": after, "rows": len(L), "fewest_checked_claims": min(n), "mean_checked_claims": round(sum(n) / len(n), 1), "verdicts_with_a_field_missing": bad}
    o[lane] = res; print(lane, json.dumps(res, ensure_ascii=False))
with open(sys.argv[1], "xb") as f: f.write((json.dumps({"schema": "luke_lapse_check.v1", "lapse": "the brief orders: after a compaction, first re-read this brief whole. Sittings F1 and F2 did not, and said so.", "lanes": o}, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
