"""ledger_add.py ENTRY_FILE EXPECT_SHA [--write]: append to ERROR_PATTERN_LEDGER.v1.md; refuses on another digest, CR bytes or a held pin."""
import hashlib, sys
from pathlib import Path
from pre_guard import require_clear
L = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\ERROR_PATTERN_LEDGER.v1.md"); sha = lambda b: hashlib.sha256(b).hexdigest()
e = Path(sys.argv[1]).read_bytes(); b = L.read_bytes(); assert sha(b) == sys.argv[2], "ledger changed: " + sha(b); assert b"\r" not in e + b and b.endswith(b"\n") and e.startswith(b"\n## E-112 ") and e.endswith(b"\n")
assert b"E-112" not in b, "E-112 taken"; n = b + e; print("entry bytes", len(e), "new digest", sha(n)[:12])
if "--write" in sys.argv:
    require_clear("../../ERROR_PATTERN_LEDGER.v1.md"); assert sha(L.read_bytes()) == sys.argv[2], "changed during the guard"; L.write_bytes(n); r = L.read_bytes(); assert r == n and r.startswith(b); print("written", sha(r))
