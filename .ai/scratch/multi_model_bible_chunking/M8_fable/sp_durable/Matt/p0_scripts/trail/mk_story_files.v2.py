"""The stories as the disputes record reads them, after the second writing: b01-b05 hold the first-writing stories that were kept (the hand corrections applied), b06-b08 the second writing
(T1 e2, T2 e2, T3 e4); each entry says who wrote it and when. usage: mk_story_files.v2.py STORIES_DIR CORRECTED.json RECEIPTS.jsonl CORRECTIONS.json OUTDIR   (OUTDIR files are create-only)"""
import json, re, sys
from pathlib import Path
D, M, C = Path(sys.argv[1]), json.load(open(sys.argv[2], encoding="utf-8")), json.load(open(sys.argv[4], encoding="utf-8"))["corrections"]; O = Path(sys.argv[5])
R = [json.loads(l) for l in open(sys.argv[3], encoding="utf-8")]
new = [("b06", "T1", "TRAIL_T1_e2", D / "T1" / "e2", " (second writing, after the record check)"), ("b07", "T2", "TRAIL_T2_e2", D / "T2" / "e2", " (second writing, after the record check)"), ("b08", "T3", "TRAIL_T3_e4", D / "T3" / "e4", " (second writing, after the record check)")]
old = [("b01", "T1", "TRAIL_T1", D / "T1", ""), ("b02", "T2", "TRAIL_T2", D / "T2", ""), ("b03", "T3", "TRAIL_T3", D / "T3", ""), ("b04", "T3", "TRAIL_T3_e2", D / "T3" / "e2", " (second part)"), ("b05", "T3", "TRAIL_T3_e3", D / "T3" / "e3", " (third part)")]
def raw(folder): r = {}; [r.update(json.load(open(p, encoding="utf-8"))) for p in sorted(folder.glob("s*.json"), key=lambda p: int(re.sub(r"\D", "", p.stem) or 0))]; return r
NEW = set().union(*(raw(f) for _, _, _, f, _ in new)); seen = set()
for b, t, lane, folder, label in new + old:
    L = [r for r in R if r.get("lane") == lane]; la = [r for r in L if r["record_kind"] == "launch"]; co = [r for r in L if r["record_kind"] == "completion"]; assert len(la) == len(co) == 1, lane
    out = {}
    for k in raw(folder):
        if label in ("", " (second part)", " (third part)") and k in NEW: continue
        assert k not in seen, k; seen.add(k); n = sum(c["decision"] == k for c in C)
        by = "story writer %s%s on %s, agent %s, execution %s" % (t, label, la[0]["model"], la[0]["agent_id"], la[0]["execution_id"])
        if n: by += "; %d sentence%s corrected or added in decision_trail/stories/%s (by the orchestrating session, claude-opus-5-5, or by its script mk_sent_on.py where the correction says so)" % (n, "s" if n > 1 else "", Path(sys.argv[4]).name)
        out[k] = {**M[k], "by": by, "date": co[0]["recorded_at"][:10]}
    (O / (b + ".json")).open("x", encoding="utf-8", newline="\n").write(json.dumps(out, ensure_ascii=False, indent=1) + "\n"); print(b, lane, len(out), "corrected", sum("corrected" in v["by"] for v in out.values()))
print("all", len(seen), "missing from corrected", sorted(set(M) - seen))
