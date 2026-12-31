"""file_many.py SP_FOLDER FILE...: create-only copies of scratch files into one project folder; one guard run on the nearest existing folder; each read back."""
import hashlib, sys
from pathlib import Path
from pre_guard import require_clear
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); D = SP / sys.argv[1]; F = [Path(x) for x in sys.argv[2:]]
bad = [x.name for x in F if not x.is_file() or (D / x.name).exists()]
if bad: sys.exit("REFUSED: missing here or already filed: %s" % bad)
f = D
while not f.exists(): f = f.parent
require_clear(f.relative_to(SP).as_posix()); D.mkdir(parents=True, exist_ok=True)
for x in F:
    b = x.read_bytes().replace(b"\r\n", b"\n")
    with open(D / x.name, "xb") as h: h.write(b)
    assert (D / x.name).read_bytes() == b; print(hashlib.sha256(b).hexdigest()[:12], x.name)
