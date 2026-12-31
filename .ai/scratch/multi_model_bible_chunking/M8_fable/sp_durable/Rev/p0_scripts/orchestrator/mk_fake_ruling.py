import hashlib, json, sys
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); S = Path(__file__).resolve().parent
b = (SP / "Rev/writer_landed/W1/W1_rows.jsonl").read_bytes(); L = b.decode().split("\n"); r = json.loads(L[0]); dn = r["device_notes"]
for nm, old, new in (("good", dn[:40], dn[:40] + " "), ("bad", r["boundary_evidence_refs"], ["rp:Rev.1.1 [WARRANT-nonsense:near] x (EXTRACTED)"])):
    q = dict(r); f = "device_notes" if nm == "good" else "boundary_evidence_refs"
    q[f] = dn.replace(old, new, 1) if nm == "good" else new
    res = "\n".join([json.dumps(q, ensure_ascii=False)] + L[1:]).encode()
    (S / ("acc/fake_%s.json" % nm)).write_text(json.dumps({"book": "Rev", "part": "W1", "lane": "PB", "verdict": "ACCEPT_WITH_CORRECTIONS", "rows_file": {"sha256": hashlib.sha256(b).hexdigest()}, "expected_rows_sha256_after": hashlib.sha256(res).hexdigest(), "corrections_in_order": [{"row_id": "W1-001", "field": f, "old": old, "new": new}]}, ensure_ascii=False), encoding="utf-8", newline="\n")
