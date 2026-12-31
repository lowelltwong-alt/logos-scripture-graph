"""Compact survey of Revelation's close inputs (read-only; prints counts and short slices)."""
import json, re, collections, sys
from pathlib import Path

SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
R = SP / "Rev"


def jl(p):
    return [json.loads(x) for x in p.read_bytes().decode("utf-8").split("\n") if x.strip()]


def walk(x, path=""):
    if isinstance(x, dict):
        for k, v in x.items():
            yield from walk(v, path + "/" + str(k))
    elif isinstance(x, list):
        for i, v in enumerate(x):
            yield from walk(v, path + "/" + str(i))
    else:
        yield path, x


boss = json.loads((R / "review/rev_boss_audit.v1.json").read_bytes().decode("utf-8"))
print("BOSS keys", list(boss))
print("BOSS verdict", boss.get("verdict"), "overall", str(boss.get("overall"))[:200])
for c in boss.get("conditions") or []:
    paths = sorted({m for _, v in walk(c) if isinstance(v, str) for m in re.findall(r"(?:sp_durable/)?Rev/[A-Za-z0-9_./-]+\.(?:json|jsonl|md|py)", v)})
    print("COND", c.get("id"), c.get("verdict"), "|", "; ".join(paths)[:600])
rx = re.compile(r"Rev/(review/landed/lens_L1F?_W\d+\.json|writer_landed/W\d+/W\d+_rows\.jsonl|review/byte_fix/[^\"]+|[^\"]*confirm[^\"]*\.json|[^\"]*fix[^\"]*\.json)")
inst = collections.OrderedDict()
for f in ("rev_phase0_attempt_receipts.jsonl", "rev_writer_attempt_receipts.jsonl", "review/rev_review_attempt_receipts.jsonl"):
    for r in jl(R / f):
        ip = r.get("installed_path")
        if ip and rx.search(ip):
            inst[ip] = r.get("output_sha256")
print("INSTALLED matches", len(inst))
for k, v in inst.items():
    print(" ", k, v[:12])
spec = json.loads((R / "close/close_spec.v1.json").read_bytes().decode("utf-8"))
for p, v in walk(spec):
    if isinstance(v, str) and ("one voice" in v or "one model family" in v):
        print("SPEC_ONE_VOICE", p, "::", v)
print("SPEC facts keys", list(spec.get("facts") or {})[:80])
print("SPEC pending", spec.get("pending_facts"))
print("SPEC assumed_edit_points", json.dumps(spec.get("assumed_edit_points"))[:600])
print("SPEC measure keys", list((spec.get("measure") or {}))[:40])
rows = jl(R / "rows_v1_final.jsonl")
print("ROWS", len(rows), collections.Counter(r["confidence"] for r in rows), rows[0]["decision_id"], rows[-1]["decision_id"], "wid", rows[0].get("writer_decision_id"))
print("ROW keys", sorted(rows[0]))
ri = jl(R / "fable_end_review/routed_items.v1.jsonl")
print("ROUTED", len(ri), sorted(ri[0])[:30], collections.Counter(str(x.get("item_id") or x.get("id"))[:9] for x in ri).most_common(8))
