"""The nine joins between Revelation's ten parts, both sides: do the two rows meet, do their parents change there, and does each side name the verse across the join and the same rival?"""
import json, re
from pathlib import Path
R = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev"); rows = lambda p: [json.loads(l) for l in (R / ("review/accepted/%s_rows.jsonl" % p)).read_text(encoding="utf-8").splitlines()]
cv = lambda s: re.findall(r"Rev\.(\d+)\.(\d+)", s); out = []
for i in range(1, 10):
    a, b = rows("W%d" % i)[-1], rows("W%d" % (i + 1))[0]; e, s = ":".join(cv(a["span"])[-1]), ":".join(cv(b["span"])[0]); has = lambda r, v: [k for k in ("boundary_rationale", "strongest_rejected_alternative", "device_notes") if re.search(r"(?<!\d)%s(?!\d)|Rev\.%s(?!\d)" % (re.escape(v), re.escape(v.replace(":", "."))), r[k])]
    span = lambda x: "%s-%s" % tuple(":".join(z) for z in cv(x["span"])[:2]); riv = lambda r: re.findall(r"\d+:\d+-\d+:\d+", r["strongest_rejected_alternative"])[:4]
    d = {"join": "%s/%s" % (e, s), "before": {"part": "W%d" % i, "id": a["decision_id"], "span": span(a), "conf": a["confidence"], "names_next": has(a, s), "rivals": riv(a)}, "after": {"part": "W%d" % (i + 1), "id": b["decision_id"], "span": span(b), "conf": b["confidence"], "names_prev": has(b, e), "rivals": riv(b)}, "parents": [a["parent_collection"][:3], b["parent_collection"][:3]]}
    out.append(d); print(d["join"], "|", d["before"]["span"], d["before"]["conf"], "names next in", len(d["before"]["names_next"]), "rivals", d["before"]["rivals"], "||", d["after"]["span"], d["after"]["conf"], "names prev in", len(d["after"]["names_prev"]), "rivals", d["after"]["rivals"], "| parents", *d["parents"])
Path("seam_check.v1.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
