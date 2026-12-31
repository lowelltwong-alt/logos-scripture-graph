"""Run Matthew's part validator over the book's reviewed or final rows, part by part. The rows go back to the writers' form in private copies (ids, position, status; the two assembly fields left out); nothing else is changed.
usage: check_final_rows.py --rows ROWS --work NEW_DIR [--ruled FILE] [--owner-exception FILE] [--validator FILE] [--out REPORT.json]   (exit 0 = every part GREEN)"""
import argparse, hashlib, json, os, re, subprocess, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8"); HERE = Path(__file__).resolve().parent
ap = argparse.ArgumentParser()
for f in ("rows", "work"): ap.add_argument("--" + f, required=True)
for f in ("ruled", "owner-exception", "validator", "out", "book-dir"): ap.add_argument("--" + f)
a = ap.parse_args(); BK = Path(a.book_dir).resolve() if a.book_dir else HERE.parent; V = Path(a.validator or BK / "writer_lanes/_validate_writer_part_matt.py").resolve(); W = Path(a.work).resolve(); W.mkdir(parents=True)
raw = Path(a.rows).read_bytes(); R = [json.loads(x) for x in raw.decode("utf-8").split("\n") if x.strip()]; parts = {}; rep = {}
for r in R: parts.setdefault(r["writer_part"], []).append(r)
for p in sorted(parts):
    ids = {}; out = []
    for n, r in enumerate(parts[p], 1):
        q = {k: v for k, v in r.items() if k not in ("continuation", "writer_model")}; q.update(decision_id="%s-%03d" % (p, n), chunk_index_in_book=n, review_status="pending"); ids[q["decision_id"]] = r["decision_id"]; out.append(q)
    f = W / ("rows_%s.jsonl" % p); f.write_bytes("".join(json.dumps(q, ensure_ascii=False) + "\n" for q in out).encode("utf-8"))
    g = subprocess.run([sys.executable, "-B", str(V), str(f), "--part", p, "--book-dir", str(BK)] + (["--ruled", str(Path(a.ruled).resolve())] if a.ruled else []) + (["--owner-exception", str(Path(a.owner_exception).resolve())] if a.owner_exception else []), capture_output=True, text=True, encoding="utf-8", env=dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1"), stdin=subprocess.DEVNULL)
    if "{" not in g.stdout: raise SystemExit("%s: the validator did not run: %s" % (p, (g.stderr or g.stdout)[-600:]))
    j = json.loads(g.stdout[g.stdout.index("{"):]); back = lambda s: re.sub(r"\bW\d\d-\d{3}\b", lambda m: ids.get(m.group(0), m.group(0)), s)
    rep[p] = {"rows": len(out), "verdict": j.get("verdict"), "problems": [back(str(x)) for x in j.get("problems", [])], "warnings": [back(str(x)) for x in j.get("warnings", [])]}
bad = [p for p in rep if rep[p]["verdict"] != "GREEN"]; res = {"schema": "m8_matt_final_rows_check.v1", "rows_sha256": hashlib.sha256(raw).hexdigest(), "rows": len(R), "ruled_sha256": hashlib.sha256(Path(a.ruled).read_bytes()).hexdigest() if a.ruled else None, "owner_exception_sha256": hashlib.sha256(Path(a.owner_exception).read_bytes()).hexdigest() if a.owner_exception else None, "validator_sha256": hashlib.sha256(V.read_bytes()).hexdigest(), "verdict": "RED" if bad else "GREEN", "parts": rep}
if a.out: Path(a.out).write_bytes((json.dumps(res, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
print(res["verdict"], len(R), "rows;", {p: (v["verdict"], len(v["problems"]), len(v["warnings"])) for p, v in rep.items()}); [print("  PROBLEM", x[:300]) for p in bad for x in rep[p]["problems"][:6]]; sys.exit(1 if bad else 0)
