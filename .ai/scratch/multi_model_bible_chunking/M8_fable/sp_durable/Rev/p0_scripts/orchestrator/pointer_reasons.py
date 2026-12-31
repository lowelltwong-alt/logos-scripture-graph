"""pointer_reasons.py [--install]: for every boss reason under 8 words in PB W3 and PB W5, put the reason it points to beside it, word for
word, with the lens finding itself. Adds nothing: a ruling whose target is missing or under 15 words is marked THIN."""
import hashlib, json, re, sys
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); R = SP / "Rev/review/landed"
sha = lambda b: hashlib.sha256(b).hexdigest(); out = []; nw = lambda s: len(str(s).split())
def lens_finding(fid):
    lane, part, _ = fid.split("-")
    for p in sorted(R.glob("lens_%s_%s*.json" % (lane, part))):
        d = json.loads(p.read_text(encoding="utf-8")); st = [d]
        while st:
            o = st.pop()
            if isinstance(o, dict):
                if fid in (o.get("id"), o.get("finding_id")): return p.name, o
                st += list(o.values())
            elif isinstance(o, list): st += o
    return None, None
for P in ("W3", "W5"):
    f = R / ("ruling_PB_%s.json" % P); d = json.loads(f.read_text(encoding="utf-8")); by = {r["finding_id"]: r for r in d["rulings"]}
    for r in d["rulings"]:
        if nw(r["reason"]) >= 8: continue
        t = [x for x in re.findall(r"(?:L1F?|L2O?|PB)-W\d+-\d+", r["reason"]) if x != r["finding_id"] and x in by]; full = by[t[0]]["reason"] if t else None
        n, lf = lens_finding(r["finding_id"])
        out.append({"finding_id": r["finding_id"], "disposition": r["disposition"], "reason_as_ruled": r["reason"], "points_to": t[0] if t else None, "reason_pointed_to_verbatim": full, "grade": "THIN" if not full or nw(full) < 15 else "RESOLVED",
            "lens_file": n, "lens_finding_verbatim": lf, "ruling_file": f.name, "ruling_sha256": sha(f.read_bytes()), "note": "Added 2026-12-14 by script (claude-opus-5-5 session). Nothing here is a new reason; the ruling file is unchanged."})
print(len(out), "entries | RESOLVED", sum(o["grade"] == "RESOLVED" for o in out), "| THIN", [o["finding_id"] for o in out if o["grade"] == "THIN"], "| lens finding missing:", [o["finding_id"] for o in out if not o["lens_finding_verbatim"]])
if "--install" in sys.argv:
    from pre_guard import require_clear
    rel = "Rev/decision_trail/pointer_reasons.v1.jsonl"; (SP / rel).parent.mkdir(exist_ok=True); assert not (SP / rel).exists(); require_clear(rel)
    b = "".join(json.dumps(o, ensure_ascii=False) + "\n" for o in out).encode("utf-8"); (SP / rel).write_bytes(b); assert (SP / rel).read_bytes() == b; print("installed", rel, sha(b)[:12])
