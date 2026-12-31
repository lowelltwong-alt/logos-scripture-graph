"""Create-only install of lane outputs into SP/Acts, guard and write in ONE Python process (the parent's 2026-12-09
order after the `set -e` finding: never sequence a guard and a write in the shell).

For each SRC=DST pair (DST relative to SP/Acts, must stay inside it):
  1. the in-flight pin guard answers CLEAR for EVERY live book on DST (verdict parsed as JSON; anything else refuses);
  2. SRC has the --sha given for it (copied from tool output), no CR byte, no BOM, valid UTF-8; a .zip is binary and is tested
     member by member instead (2026-12-21);
  3. DST does not exist (create-only); its parent exists;
then writes via a temp file + os.replace and reads back. All pairs are checked before any write; a refusal writes nothing.
usage: guarded_install_acts.py --pair SRC=DST=SHA [--pair ...] [--dry]
"""
import argparse
import hashlib
import io
import json
import os
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

SP = Path(__file__).resolve().parents[2]
ACTS = SP / "Acts"
BOOKS = ["Rev", "Rom", "Heb", "Matt", "Acts", "Mark", "Luke"]
ap = argparse.ArgumentParser()
ap.add_argument("--pair", action="append", required=True)
ap.add_argument("--dry", action="store_true")
a = ap.parse_args()
env = dict(os.environ, PYTHONUTF8="1")
plan = []
for p in a.pair:
    src, dst, want = p.rsplit("=", 2)
    s, d = Path(src), (ACTS / dst).resolve()
    if ACTS.resolve() not in d.parents:
        raise SystemExit("REFUSED: %s is outside SP/Acts" % dst)
    b = s.read_bytes()
    if hashlib.sha256(b).hexdigest() != want:
        raise SystemExit("REFUSED: %s is not at %s" % (src, want))
    if dst.endswith(".zip"):                  # binary: the text rules below cannot hold; every member's checksum must (as in Heb's v4)
        try:
            broken = zipfile.ZipFile(io.BytesIO(b)).testzip()
        except zipfile.BadZipFile as e:
            broken = str(e)
        if broken or not src.endswith(".zip"):
            raise SystemExit("REFUSED: %s is no sound zip (%s)" % (src, broken))
    elif b"\r" in b or b.startswith(b"\xef\xbb\xbf"):
        raise SystemExit("REFUSED: %s has CR or BOM" % src)
    else:
        b.decode("utf-8")
    if d.exists():
        raise SystemExit("REFUSED: %s exists (create-only)" % dst)
    if not d.parent.is_dir():
        raise SystemExit("REFUSED: no parent folder for %s" % dst)
    rel = os.path.relpath(d, SP).replace("\\", "/")
    for book in BOOKS:
        r = subprocess.run([sys.executable, "-B", "campaign/_inflight_pin_guard.py", "--book", book, "--target", rel],
                           cwd=str(SP), capture_output=True, text=True, encoding="utf-8", env=env)
        try:
            v = json.loads(r.stdout).get("verdict")
        except ValueError:
            v = None
        if v != "CLEAR":
            raise SystemExit("REFUSED: guard %s on %s reads %r" % (book, rel, v))
    plan.append((d, b, want, rel))
out = {"mode": "dry" if a.dry else "install", "guard": "CLEAR x%d" % (len(plan) * len(BOOKS)), "files": []}
for d, b, want, rel in plan:
    if not a.dry:
        fd, tmp = tempfile.mkstemp(dir=str(d.parent), prefix=".inst_")
        with os.fdopen(fd, "wb") as f:
            f.write(b)
        if d.exists():
            os.unlink(tmp)
            raise SystemExit("REFUSED: %s appeared during the install" % rel)
        os.replace(tmp, d)
        if hashlib.sha256(d.read_bytes()).hexdigest() != want:
            raise SystemExit("FAILED: read-back mismatch on %s" % rel)
    out["files"].append({"target": rel, "sha256": want})
print(json.dumps(out, ensure_ascii=False))
