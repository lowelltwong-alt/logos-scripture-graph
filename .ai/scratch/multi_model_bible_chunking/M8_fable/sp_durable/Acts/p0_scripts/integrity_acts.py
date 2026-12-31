"""Are the filed writer runs whole? Every COPIED file in each manifest is read again and compared with its digest; the landed rows are
compared with the landing row's digest; the receipts and the log must parse. Reads only. usage: integrity_acts.py SP"""
import hashlib, json, sys
from pathlib import Path
A = Path(sys.argv[1]) / "Acts"; sha = lambda b: hashlib.sha256(b).hexdigest(); bad, n = [], 0
for m in sorted((A / "writer_measures").glob("*/MANIFEST.v1.jsonl")):
    for x in map(json.loads, m.read_text(encoding="utf-8").splitlines()):
        if x.get("status") != "COPIED": continue
        f = m.parent / x["file"]; n += 1
        if not f.is_file() or sha(f.read_bytes()) != x["sha256"]: bad.append("%s/%s" % (m.parent.name, x["file"]))
rec = [json.loads(x) for x in (A / "acts_writer_attempt_receipts.jsonl").read_text(encoding="utf-8").splitlines()]
txt = "".join(json.dumps(r) for r in rec); rows = {}
for f in sorted((A / "writer_landed").glob("*/*_rows.jsonl")):
    b = f.read_bytes(); rows[f.name[:3]] = (len([json.loads(l) for l in b.decode("utf-8").splitlines()]), sha(b)[:12], sha(b) in txt)
zero = [str(p.relative_to(A)) for p in A.rglob("*") if p.is_file() and p.stat().st_size == 0 and "writer_" in str(p) and "lex" not in p.parts]
log = (A / "freeze/CYCLE_STATE.md").read_bytes()
print(json.dumps({"files_checked": n, "bad": bad, "rows": rows, "receipt_rows": len(rec), "log_ends": log[-60:].decode("utf-8", "replace"), "nul_bytes_in_log": log.count(b"\0"), "empty_files": zero[:6]}, ensure_ascii=False, indent=1))
