"""late_corr.py: apply the book-level list of late corrections (book_corrections.json) to private copies of the accepted rows, part by part, and run the full suite and the writer-part validator before and after. Writes nothing under SP."""
import collections, hashlib, json, os, subprocess, sys
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); H = Path(__file__).resolve().parent; W = H / (sys.argv[2] if len(sys.argv) > 2 else "late"); W.mkdir(exist_ok=True); env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1"); sha = lambda b: hashlib.sha256(b).hexdigest()
L = json.loads((H / (sys.argv[1] if len(sys.argv) > 1 else "book_corrections.json")).read_text(encoding="utf-8"))["corrections"]; by = collections.OrderedDict()
for c in L: by.setdefault(c["row_id"].split("-")[0], []).append(c)
def suite(f):
    r = subprocess.run([sys.executable, "-B", str(SP / "Rev/tools/run_validator_suite.py"), str(f)], cwd=W, env=env, capture_output=True, text=True, encoding="utf-8"); d = json.loads(r.stdout)
    return r.returncode, d["hard_status"], "dead", d["dead_members"], "flags", d["triage_flags"], {k: v for k, v in d["per_check"].items() if v != "GREEN"}
for P, cs in by.items():
    b = (SP / ("Rev/review/accepted/%s_rows.jsonl" % P)).read_bytes(); lines = b.decode("utf-8").split("\n"); rows = [json.loads(x) for x in lines if x]; idx = {r["decision_id"]: i for i, r in enumerate(rows)}; redo = "\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n"; assert redo.encode("utf-8") == b, "the file's own form is not reproduced: " + P
    for c in cs:
        r = rows[idx[c["row_id"]]]; v = r[c["field"]]
        if isinstance(v, str): assert v.count(c["old"]) == 1, (c["row_id"], c["field"], v.count(c["old"])); r[c["field"]] = v.replace(c["old"], c["new"])
        else: assert v == c["old"], c["row_id"]; r[c["field"]] = c["new"]
    a = W / ("%s_after.jsonl" % P); a.write_bytes(("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n").encode("utf-8")); q = W / ("%s_before.jsonl" % P); q.write_bytes(b)
    print(P, len(cs), "corrections; before", suite(q), "after", suite(a), "sha", sha(a.read_bytes())[:16])
    v = subprocess.run([sys.executable, "-B", str(SP / "Rev/writer_lanes/_validate_writer_part_rev.py"), str(a), "--part", P], cwd=W, env=env, capture_output=True, text=True, encoding="utf-8"); print("   writer-part validator rc", v.returncode, v.stdout[-200:].replace("\n", " "))
