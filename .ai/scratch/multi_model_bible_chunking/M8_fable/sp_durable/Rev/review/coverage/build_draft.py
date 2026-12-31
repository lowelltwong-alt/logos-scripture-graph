"""build_draft.py DIR: draft_book.jsonl = the accepted rows with the parts corrected in close/DIR put in their place."""
import hashlib, json, sys
from pathlib import Path
S = Path(__file__).resolve().parents[1]; ACC = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev\review\accepted"); b = b""; ch = []
for k in range(1, 11):
    p = S / ("close/%s/W%d_after.jsonl" % (sys.argv[1], k)); ch += [k] if p.is_file() else []; b += (p if p.is_file() else ACC / ("W%d_rows.jsonl" % k)).read_bytes()
n = len(b.decode("utf-8").splitlines()); assert n == 95; (Path(__file__).resolve().parent / "draft_book.jsonl").write_bytes(b); print(n, "rows; corrected parts", ch, hashlib.sha256(b).hexdigest()[:12])
