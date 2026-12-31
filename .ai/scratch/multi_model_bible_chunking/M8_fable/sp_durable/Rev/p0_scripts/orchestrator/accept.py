"""accept.py PART LANE [--ruling FILE] [--install]: a PB/PB2 ruling's result on a private copy, the FULL suite on it (the
acceptance rule: hard GREEN, no dead member), then (only with --install) the installed applier in the guarded process."""
import hashlib, importlib.util, json, os, subprocess, sys
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); S = Path(__file__).resolve().parent
part, lane = sys.argv[1:3]; rf = SP / ("Rev/review/landed/ruling_%s_%s.json" % (lane, part))
if "--ruling" in sys.argv: rf = Path(sys.argv[sys.argv.index("--ruling") + 1])
R = json.loads(rf.read_text(encoding="utf-8")); out = sys.stdout
m = importlib.util.module_from_spec(importlib.util.spec_from_file_location("apr", SP / "Rev/review/apply_part_ruling.py")); m.__spec__.loader.exec_module(m)
env = {**os.environ, "PYTHONUTF8": "1", "PYTHONDONTWRITEBYTECODE": "1"}
assert R["verdict"] in ("ACCEPT", "ACCEPT_WITH_CORRECTIONS"), "REFUSED: verdict " + R["verdict"]
base = (SP / (m.BASE[lane].replace("%s", part))).read_bytes()
assert R["rows_file"]["sha256"] == hashlib.sha256(base).hexdigest(), "REFUSED: base digest"
res, log = (base, []) if R["verdict"] == "ACCEPT" else m.apply(base, R); got = hashlib.sha256(res).hexdigest()
assert got == R["expected_rows_sha256_after"], "REFUSED: result %s is not the ruling's %s" % (got[:12], R["expected_rows_sha256_after"][:12])
D = S / "acc" / ("%s_%s" % (part, lane)); D.mkdir(parents=True, exist_ok=True); ok = True; flags = {}
for name, b in (("before", base), ("after", res)):
    f = D / (name + ".jsonl"); f.write_bytes(b)
    r = subprocess.run([sys.executable, "-B", str(SP / "Rev/tools/run_validator_suite.py"), str(f)], cwd=D, env=env, capture_output=True, text=True, encoding="utf-8")
    d = json.loads(r.stdout); flags[name] = d["triage_flags"]
    print(name, "suite rc", r.returncode, d["hard_status"], "dead", d["dead_members"], "flags", d["triage_flags"], {k: v for k, v in d["per_check"].items() if v not in ("GREEN",)})
    if name == "after" and (r.returncode or d["hard_status"] != "GREEN" or d["dead_members"]): ok = False
v = subprocess.run([sys.executable, "-B", str(SP / "Rev/writer_lanes/_validate_writer_part_rev.py"), str(D / "after.jsonl"), "--part", part], cwd=D, env=env, capture_output=True, text=True, encoding="utf-8")
print("part validator rc", v.returncode, "| corrections", len(log), "| result", got[:12], "| suite", "GREEN" if ok else "RED")
if not ok or v.returncode: raise SystemExit("NOT ACCEPTED: the suite or the part validator is not GREEN; resume the boss for an amended ruling")
if "--install" in sys.argv:
    t = "Rev/review/accepted/%s_rows.jsonl" % part
    (SP / t).parent.mkdir(exist_ok=True)   # an empty folder only: the guard needs it to exist
    r = subprocess.run([sys.executable, "-B", str(S / "gated.py"), str(SP), t, "Rev/review/apply_part_ruling.py", "--part", part, "--ruling", str(rf)], cwd=S, env=env, capture_output=True, text=True, encoding="utf-8")
    print(r.stdout[-600:], r.stderr[-300:]); raise SystemExit(r.returncode)
