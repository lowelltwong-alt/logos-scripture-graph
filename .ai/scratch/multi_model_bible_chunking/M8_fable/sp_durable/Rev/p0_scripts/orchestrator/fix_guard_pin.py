"""One-line pin change in the review harness: the pin guard's digest, old to new, both measured here. Guarded in-process."""
import ast, hashlib, sys
from pathlib import Path
from pre_guard import require_clear
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); rel = "Rev/review/_test_review_tooling_rev.py"; p = SP / rel
sha = lambda b: hashlib.sha256(b).hexdigest()
new = sha((SP / "campaign/_inflight_pin_guard.py").read_bytes()); old = sha((SP / "campaign/_inflight_pin_guard.py.pre_b22b8b71caad").read_bytes())
b = p.read_bytes(); assert sha(b).startswith("bf0cad0040a4") and b"\r" not in b, "base moved"
a = ('"campaign/_inflight_pin_guard.py": "%s"' % old).encode(); assert b.count(a) == 1 and b.count(old.encode()) == 1, (b.count(a), b.count(old.encode()))
c = b.replace(a, a.replace(old.encode(), new.encode())); ast.parse(c.decode("utf-8")); assert len(c) == len(b)
require_clear(rel)
q = p.with_name(p.name + ".tmp_pin"); q.write_bytes(c); q.replace(p); assert sha(p.read_bytes()) == sha(c)
print("guard pin", old[:12], "->", new[:12], "| harness", sha(b)[:12], "->", sha(c)[:12])
t = ast.parse(c.decode("utf-8")); bad = n = 0
for d in ast.walk(t):
    if isinstance(d, ast.Dict):
        for k, v in zip(d.keys, d.values):
            if isinstance(k, ast.Constant) and isinstance(v, ast.Constant) and isinstance(v.value, str) and len(v.value) == 64 and (SP / str(k.value)).is_file():
                n += 1; m = sha((SP / k.value).read_bytes()) == v.value; bad += not m
                if not m: print("PIN DIFFERS", k.value)
print("file pins in the harness", n, "differing", bad)
