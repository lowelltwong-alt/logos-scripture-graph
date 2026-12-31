"""The stories as the disputes record reads them, after the third writing (the row whole): b01-b03 from T1 e3, T2 e3, T3 e5, which wrote every decision.
Each entry says who wrote it, which fields that writer changed, and that the rest was kept from the earlier writings and their corrections.
v5 (from v3 by mk_msf5.py): CORRECTIONS may be several files joined by commas, each named in v3's own clause.
usage: mk_story_files.v5.py STORIES_DIR CORRECTED.json RECEIPTS.jsonl CORRECTIONS.json[,MORE.json] OUTDIR   (CORRECTED: the third writing merged with any later corrections; OUTDIR create-only)"""
import json, re, sys
from pathlib import Path
D, M = Path(sys.argv[1]), json.load(open(sys.argv[2], encoding="utf-8")); CF = [(Path(p).name, json.load(open(p, encoding="utf-8"))["corrections"]) for p in sys.argv[4].split(",")]; O = Path(sys.argv[5]); O.mkdir()
R = [json.loads(l) for l in open(sys.argv[3], encoding="utf-8")]
runs = [("b01", "T1", "TRAIL_T1_e3", D / "T1" / "e3"), ("b02", "T2", "TRAIL_T2_e3", D / "T2" / "e3"), ("b03", "T3", "TRAIL_T3_e5", D / "T3" / "e5")]
def raw(folder): r = {}; [r.update(json.load(open(p, encoding="utf-8"))) for p in sorted(folder.glob("s*.json"), key=lambda p: int(re.sub(r"\D", "", p.stem) or 0))]; return r
seen = set()
for b, t, lane, folder in runs:
    L = [r for r in R if r.get("lane") == lane]; la = [r for r in L if r["record_kind"] == "launch"]; co = [r for r in L if r["record_kind"] == "completion"]; assert len(la) == len(co) == 1, lane
    ch = json.load(open(folder / "changed.json", encoding="utf-8")); ch = {k[-3:]: v for k, v in ch.items()}; out = {}
    for k in raw(folder):
        assert k not in seen, k; seen.add(k); c = ch.get(k[-3:]); ns = [(nm, sum(x["decision"] == k[-3:] for x in C)) for nm, C in CF]
        by = "story writer %s (third writing, with the row whole) on %s, agent %s, execution %s; " % (t, la[0]["model"], la[0]["agent_id"], la[0]["execution_id"])
        by += ("it changed %s; " % ", ".join(c["fields"]) if c else "it changed no field; ") + "the rest it kept from the earlier writings (decision_trail/stories/T1, T2, T3 and their e folders) and the orchestrating session's corrections v1-v8"
        for nm, n in ns:
            if n: by += "; %d sentence%s corrected afterwards in decision_trail/stories/%s" % (n, "s" if n > 1 else "", nm)
        out[k] = {**M[k], "by": by, "date": co[0]["recorded_at"][:10]}
    (O / (b + ".json")).open("x", encoding="utf-8", newline="\n").write(json.dumps(out, ensure_ascii=False, indent=1) + "\n"); print(b, lane, len(out), "changed", sum(k[-3:] in ch for k in out))
print("all", len(seen), "missing", sorted(set(M) - seen))
