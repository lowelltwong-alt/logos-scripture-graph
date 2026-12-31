"""Install the cited lane scripts in one new project folder. The folder must not exist yet, so no lane can have pinned a file in it; the guard runs on the parent folder, which exists."""
import hashlib, json, shutil, sys
from pathlib import Path
from pre_guard import require_clear
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); rel = "Rev/decision_trail/lane_scripts"; T = SP / rel; S = Path("lane_scripts_cited")
assert not T.exists(), "exists"
rows = [json.loads(l) for l in (S / "MANIFEST.v1.jsonl").read_text(encoding="utf-8").splitlines()]
for r in rows:
    b = (S / r["file"]).read_bytes(); assert hashlib.sha256(b).hexdigest() == r["sha256"] and b"\r" not in b, r["file"]
assert len({r["file"] for r in rows}) == len(rows) == sum(1 for p in S.rglob("*.py"))
print(require_clear("Rev/decision_trail"))
tmp = T.with_name("lane_scripts.tmp_install"); shutil.copytree(S, tmp); tmp.rename(T)
bad = [r["file"] for r in rows if hashlib.sha256((T / r["file"]).read_bytes()).hexdigest() != r["sha256"]]
print("installed", len(rows), "files; read back wrong:", bad, "; manifest", hashlib.sha256((T / "MANIFEST.v1.jsonl").read_bytes()).hexdigest()[:12]); sys.exit(1 if bad else 0)
