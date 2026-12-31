"""Freeze the three entries the record reader K70 (and the second reader after it) read in their current form: M8-Matt-034, 070, 164 (the coordinating session's 1718Z answer, point 1:
"Freeze the three entries first: if any of them changes afterwards, the read no longer counts"). Records the disputes record's digest, each entry's digest by the closing check's own
entry_digest(), and the digest of each entry as canonical JSON (sorted keys, no spaces). usage (from SP/..): freeze3.py OUT.json (create-only)"""
import hashlib, json, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.path.insert(0, "sp_durable/campaign/decision_index")
import check_minimum_trail as C  # noqa: E402
P = Path("sp_durable/Matt/disputes.json"); raw = P.read_bytes(); D = json.loads(raw.decode("utf-8")); ids = ["M8-Matt-034", "M8-Matt-070", "M8-Matt-164"]
E = {e["decision_id"]: e for e in D["entries"] if e.get("decision_id") in ids}; assert sorted(E) == ids, sorted(E)
canon = lambda e: hashlib.sha256(json.dumps(e, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()  # noqa: E731
rep = {"schema": "m8_matt_entry_freeze.v1", "why": "the coordinating session's answer of 2026-12-22T17:19:07Z (R206, clarified), point 1: freeze the three entries before the reader reads them; a later change voids the read",
       "disputes": {"path": "Matt/disputes.json", "sha256": hashlib.sha256(raw).hexdigest()}, "entries": [{"decision_id": u, "entry_digest": C.entry_digest(E[u]), "canonical_json_sha256": canon(E[u]), "spans": E[u].get("spans")} for u in ids]}
Path(sys.argv[1]).open("x", encoding="utf-8", newline="\n").write(json.dumps(rep, ensure_ascii=False, indent=1) + "\n"); print(json.dumps(rep, ensure_ascii=False)[:600])
