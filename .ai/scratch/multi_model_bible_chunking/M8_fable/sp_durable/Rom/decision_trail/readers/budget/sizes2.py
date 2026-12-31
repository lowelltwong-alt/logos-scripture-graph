"""Material for a whole reading of Romans' hard decisions: for each, the viewer's whole view (--unit ID --trail --full), in characters. Hard decisions as check_minimum_trail.hard() picks them. usage: sizes.py OUT.json"""
import hashlib, importlib.util, json, os, subprocess, sys, statistics
from pathlib import Path
M8 = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable"); SP = M8 / "sp_durable"; IDX = SP / "Rom/decision_trail/index/decision_index_Rom.v1.jsonl"
sp = importlib.util.spec_from_file_location("cmt", SP / "campaign/decision_index/check_minimum_trail.py"); C = importlib.util.module_from_spec(sp); sys.argv_saved = sys.argv; sp.loader.exec_module(C)
rows = [json.loads(l) for l in IDX.read_text(encoding="utf-8").splitlines() if l.strip()]; want = C.hard(rows, False, None)
ids = [r["decision_id"] for r in rows if r["decision_id"] in want]; env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUTF8="1"); out = []
for u in ids:
    r = subprocess.run([sys.executable, "-B", str(SP / "campaign/decision_index/show_decision.py"), "--index", str(IDX), "--m8", str(M8), "--unit", u, "--trail", "--full"], capture_output=True, text=True, encoding="utf-8", env=env)
    out.append({"decision_id": u, "chars": len(r.stdout), "rc": r.returncode, "why_hard": want[u]})
v = [x["chars"] for x in out]; tot = sum(v)
json.dump({"index_sha256": hashlib.sha256(IDX.read_bytes()).hexdigest(), "viewer_sha256": hashlib.sha256((SP / "campaign/decision_index/show_decision.py").read_bytes()).hexdigest(), "viewer": "show_decision.py --trail --full", "hard": len(out), "total_chars": tot, "median": statistics.median(v), "min": min(v), "max": max(v), "per_decision": out}, open(sys.argv[1], "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
print("hard", len(out), "rc!=0", sum(x["rc"] != 0 for x in out), "total", tot, "median", statistics.median(v), "min", min(v), "max", max(v))
