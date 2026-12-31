"""Batch 6 of Matthew's fix pass: one factual correction found by record reader K3 (OW-40: correction plus one blind reader). Row M8-Matt-126, device_notes: 19:28 is said to them,
the disciples, in answer to Peter, not to Peter. usage: b6.py ROWS_B5 OUTDIR   (writes rows_fixed.jsonl, FIX_LIST.json, FIX_LOG.json; create-only)"""
import hashlib, json, sys
from pathlib import Path
raw = Path(sys.argv[1]).read_bytes(); O = Path(sys.argv[2]); O.mkdir(exist_ok=True); R = [json.loads(l) for l in raw.decode("utf-8").split("\n") if l.strip()]
OLD = "one spoken to the disciples about the rich and one to Peter about reward"; NEW = "one spoken to the disciples about the rich and the other spoken to them, in answer to Peter's question, about reward"
n = 0
for r in R:
    if r["decision_id"] == "M8-Matt-126": assert r["device_notes"].count(OLD) == 1; r["device_notes"] = r["device_notes"].replace(OLD, NEW); n += 1
assert n == 1
(O / "rows_fixed.jsonl").open("x", encoding="utf-8", newline="\n").write("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in R))
item = {"n": 1, "rows": ["M8-Matt-126"], "kind": "fact", "finding": "claims", "fields": ["device_notes"],
        "wrong": "The row says the amen saying at 19:28 is spoken to Peter. Record reader K3 found that 19:28 is spoken to the disciples, in answer to Peter's question.",
        "evidence": "rp:Matt.19.28 \"Ὁ δὲ Ἰησοῦς εἶπεν αὐτοῖς, Ἀμὴν λέγω ὑμῖν ὅτι ὑμεῖς\"; web:Matt.19.28 \"Jesus said to them, “Most certainly I tell you that you who have followed me\"; decision_trail/readers/K3/record_check_K3.json (row statement 126).",
        "should_stand": "Say that the saying at 19:28 is spoken to them, the disciples, in answer to Peter's question.", "source": "orchestrator"}
json.dump({"schema": "m8_fix_list.v1", "book": "Matt", "batch": 6, "sources": ["the record check (record reader K3)"], "rows_sha256": hashlib.sha256(raw).hexdigest(), "items": [item]}, (O / "FIX_LIST.json").open("x", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
json.dump({"items": [{"n": 1, "status": "done", "rows": {"M8-Matt-126": ["device_notes"]}, "note": ""}]}, (O / "FIX_LOG.json").open("x", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
print("ok", hashlib.sha256((O / "rows_fixed.jsonl").read_bytes()).hexdigest()[:12])
