"""eol_add.py CURRENT.jsonl NEW_ROWS.jsonl OUT.jsonl : the current corrections file, byte for byte, with the new rows after it; refuses a pair already there."""
import json, sys
from pathlib import Path
cur, new, out = (Path(x) for x in sys.argv[1:4]); b = cur.read_bytes(); assert b.endswith(b"\n") and b"\r" not in b
key = lambda r: (r["path"], r["digest_key"], r["recorded_sha256"]); old = [json.loads(x) for x in b.decode("utf-8").splitlines()]; have = set(map(key, old)); add = [json.loads(x) for x in new.read_text(encoding="utf-8").splitlines()]
for r in add:
    assert key(r) not in have and list(r) == list(old[-1]), (key(r), list(r)); r["recorded_in_row"] = 1      # the file's own convention for a report that is one JSON document
out.write_bytes(b + "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in add).encode("utf-8")); print("rows", len(old), "->", len(old) + len(add), "| first part unchanged", out.read_bytes()[:len(b)] == b)
