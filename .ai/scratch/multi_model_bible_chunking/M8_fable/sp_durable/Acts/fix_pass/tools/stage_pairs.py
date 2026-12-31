"""Write --pair SRC=DST=SHA lines (one per line) for guarded_install_acts.py, the digest computed here from the file's bytes, so no digest is typed.
usage: stage_pairs.py OUT.txt SRC=DST [SRC=DST ...]"""
import hashlib, sys
from pathlib import Path
out = []
for p in sys.argv[2:]:
    s, d = p.split("=", 1); b = Path(s).read_bytes()
    out += ["--pair", "%s=%s=%s" % (s, d, hashlib.sha256(b).hexdigest())]
    if b"\r" in b: print("CR in", s)
Path(sys.argv[1]).write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n"); print(len(out) // 2, "pairs")
