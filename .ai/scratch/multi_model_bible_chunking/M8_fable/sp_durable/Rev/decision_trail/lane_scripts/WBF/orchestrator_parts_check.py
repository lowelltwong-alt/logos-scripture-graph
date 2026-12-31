"""parts_check.py BOOK WORK PART...: the part validator on index-reset copies of parts of the joined book"""
import json, os, subprocess, sys
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); W = Path(sys.argv[2]); W.mkdir(parents=True, exist_ok=True); R = [json.loads(l) for l in Path(sys.argv[1]).read_text(encoding="utf-8").splitlines()]
V = next(p for p in (SP / "Rev").rglob("_validate_writer_part_rev.py") if "landed" not in str(p) and "freeze" not in str(p))
for k in sys.argv[3:]:
    q = [dict(r, chunk_index_in_book=i) for i, r in enumerate([r for r in R if r["writer_part"] == k or r["decision_id"].startswith(k + "-")], 1)]; f = W / ("%s.jsonl" % k); f.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in q), encoding="utf-8", newline="\n")
    r = subprocess.run([sys.executable, "-B", str(V), "--part", k, str(f)], capture_output=True, text=True, encoding="utf-8", env={**os.environ, "PYTHONUTF8": "1", "PYTHONDONTWRITEBYTECODE": "1"}); print(k, len(q), "rows rc", r.returncode, " ".join((r.stdout + r.stderr).split())[-260:])
