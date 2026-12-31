"""Replace files under SP/Acts, guard and write in one process (E-100): for every pair the in-flight pin guard must answer
CLEAR for all seven live books, the target must be at its expected digest and the source LF-only UTF-8 at its own; all pairs
are checked before the first write; campaign/_replace_inplace.py then writes each and keeps the pre-image.
usage: gated_replace_acts.py --pair SOURCE=REL_TARGET=EXPECT_BEFORE=SOURCE_SHA [--pair ...] [--dry]"""
import hashlib, json, os, subprocess, sys
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
BOOKS = ["Rev", "Rom", "Heb", "Matt", "Acts", "Mark", "Luke"]
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
run = lambda *a: subprocess.run([sys.executable, "-B", *a], cwd=str(SP), capture_output=True, text=True, encoding="utf-8", env=dict(os.environ, PYTHONUTF8="1"))  # noqa: E731
pairs = [sys.argv[i + 1].rsplit("=", 3) for i, x in enumerate(sys.argv) if x == "--pair"]
if not pairs: raise SystemExit("REFUSED: no pair")
for src, rel, before, want in pairs:
    t = (SP / "Acts" / rel).resolve(); b = Path(src).read_bytes()
    if (SP / "Acts").resolve() not in t.parents: raise SystemExit("REFUSED: %s is outside SP/Acts" % rel)
    if sha(t.read_bytes()) != before: raise SystemExit("REFUSED: %s is not at %s" % (rel, before[:12]))
    if sha(b) != want or b"\r" in b or b.startswith(b"\xef\xbb\xbf"): raise SystemExit("REFUSED: source of %s" % rel)
    b.decode("utf-8")
    for k in BOOKS:
        r = run("campaign/_inflight_pin_guard.py", "--book", k, "--target", "Acts/" + rel)
        try: v = json.loads(r.stdout).get("verdict")
        except ValueError: v = None
        if v != "CLEAR": raise SystemExit("REFUSED: guard %s on %s reads %r" % (k, rel, v))
print("guard CLEAR x%d" % (len(pairs) * len(BOOKS)))
if "--dry" in sys.argv: raise SystemExit(0)
for src, rel, before, want in pairs:
    r = run("campaign/_replace_inplace.py", "--book", "Acts", "--target", "Acts/" + rel, "--source", src, "--expect-before", before)
    now = sha((SP / "Acts" / rel).read_bytes())
    if r.returncode or now != want: raise SystemExit("FAILED at %s: %s" % (rel, (r.stdout + r.stderr)[-300:]))
    print(rel, before[:12], "->", now[:12])
