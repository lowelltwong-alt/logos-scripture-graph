"""file_one.py SCRATCH_FILE SP_RELATIVE_TARGET: create-only copy, guarded on the target's nearest existing folder, read back."""
import hashlib, sys
from pathlib import Path
from pre_guard import require_clear
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); a, t = Path(sys.argv[1]), sys.argv[2]; q = SP / t; f = q.parent
while not f.exists(): f = f.parent
print(require_clear(f.relative_to(SP).as_posix())); b = a.read_bytes().replace(b"\r\n", b"\n"); q.parent.mkdir(parents=True, exist_ok=True)
with open(q, "xb") as h: h.write(b)
assert q.read_bytes() == b; print("filed", t, hashlib.sha256(b).hexdigest()[:12])
