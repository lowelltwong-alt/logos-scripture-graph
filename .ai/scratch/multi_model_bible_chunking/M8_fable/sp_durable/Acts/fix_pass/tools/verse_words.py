"""Print each witness's words of one verse in file order, from the Acts words file, with the file's sha256 and the record keys.
usage (from sp_durable): verse_words.py REF   e.g. Acts.13.44"""
import hashlib, json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
F = Path("Acts/lexical/acts_words.v1.jsonl"); b = F.read_bytes(); ref = sys.argv[1]; out = {}; keys = None
for ln in b.decode("utf-8").splitlines():
    if not ln.strip(): continue
    r = json.loads(ln); keys = keys or sorted(r)
    if r.get("ref") == ref: out.setdefault(r["witness"], []).append(r)
print("file", F.as_posix(), hashlib.sha256(b).hexdigest()[:12], "| keys", keys)
for w, rs in out.items():
    tk = next((k for k in ("edition_word", "token", "text", "word") if k in rs[0]), None)
    print(w, len(rs), "words:", " ".join(str(r.get(tk)) for r in rs)); print("  ", w, "first two strongs and parse:", [(r.get("strongs"), r.get("parse_code")) for r in rs[:2]])
