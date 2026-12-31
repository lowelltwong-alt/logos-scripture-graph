import hashlib, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent)); import pre_guard
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); D = SP / "Rev/phase0_lanes"; sha = lambda b: hashlib.sha256(b).hexdigest()
for name, old in (("build_launch.py", "d3b0e4a8efdf"), ("append_launch_row.py", "c92d9cc77c4d")):
    p = D / name; b = p.read_bytes(); assert sha(b).startswith(old); n = b
    for f in (b"makeup_W4B", b"makeup_W2"): assert n.count(b'"' + f + b'"') == 1, (name, f); n = n.replace(b'"' + f + b'"', b'"coverage/' + f + b'"')
    pre_guard.require_clear(p.relative_to(SP).as_posix()); k = D / ("%s.pre_%s" % (name, old)); k.exists() or k.write_bytes(b); p.write_bytes(n); assert p.read_bytes() == n; print(name, sha(n)[:12])
