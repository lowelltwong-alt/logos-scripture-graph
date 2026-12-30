"""The last reader's confirm file, in the form the index reads. The reader's own file keeps its bytes as reader_record.json (the digest the landing receipt gives for confirm.json). Two things change in confirm.json: "edges" is the one word the index expects, for it took
the reader's two answers for an objection to the boundary; and "text_read" no longer names the WEB, which the packet did not print. usage, from SP: fix_l1_record.py"""
import hashlib, json, os
from pathlib import Path
sha = lambda b: hashlib.sha256(b).hexdigest(); d = Path("Luke/review/r1/confirm_last/L1"); p, q = d / "confirm.json", d / "reader_record.json"; b = p.read_bytes()  # noqa: E731
want = next(r["outputs"]["confirm.json"] for r in map(json.loads, filter(str.strip, Path("Luke/luke_review_attempt_receipts.jsonl").read_text(encoding="utf-8").split("\n"))) if r.get("record_kind") == "completion" and r["attempt_id"] == "luke_confirm_L1_a1"); assert sha(b) == want and not q.exists()
o = json.loads(b); r = o["rows"][0]; e = r["edges"]; assert all(v["holds"] is True for v in e.values()) and r["verdict"] == "pass"; r["edges"], r["edge_answers"] = "right", e
o["text_read"] = "RP and SBLGNT, 3:21-4:13 (the packet did not print the WEB, by the orchestrator's fault)"; o["reader_record"] = {"file": "reader_record.json", "sha256": want}; o["assembled_by"] = "fix_l1_record.py; everything but edges, text_read, reader_record and this line is the reader's file"
os.rename(p, q); p.open("xb").write((json.dumps(o, ensure_ascii=False, indent=1) + "\n").encode("utf-8")); assert sha(q.read_bytes()) == want; print("kept", want[:12], "| now", sha(p.read_bytes())[:12])
