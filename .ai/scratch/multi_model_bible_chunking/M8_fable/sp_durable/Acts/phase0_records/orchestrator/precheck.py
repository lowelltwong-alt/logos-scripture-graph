import hashlib, sys
from pathlib import Path
bad = 0
for l in Path(sys.argv[1]).read_text(encoding="utf-8").splitlines():
    src, rel, h = l.split("="); b = Path(src).read_bytes()
    if b"\r" in b or b.startswith(b"\xef\xbb\xbf") or hashlib.sha256(b).hexdigest() != h or not b: print("BAD", rel); bad += 1
print("checked, bad", bad); sys.exit(bool(bad))
