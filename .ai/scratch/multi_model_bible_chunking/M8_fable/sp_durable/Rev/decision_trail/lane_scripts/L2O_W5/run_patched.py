"""Runs the five permitted tools by their pinned paths on the corrected private copy and records the outcome."""
import json, os, subprocess, sys
T = "C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Rev"
W = "C:/Users/lowel/AppData/Local/Temp/claude/s/436798171448/scratchpad/rev_r/lane_L2O_W5/work"
F = W + "/W5_rows_patched.jsonl"
env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1", PYTHONIOENCODING="utf-8")
def go(*a):
    r = subprocess.run([sys.executable, "-B", *a], capture_output=True, text=True, encoding="utf-8", env=env, cwd=W)
    return r.returncode, json.loads(r.stdout)
a = go(T + "/tools/run_validator_suite.py", F)
b = go(T + "/tools/check_tiling.py", F, "--range", "Rev.8.6-Rev.11.14")
c = go(T + "/tools/citation_sweep.py", F)
d = go(T + "/tools/check_marks.py", F)
e = go(T + "/writer_lanes/_validate_writer_part_rev.py", F, "--part", "W5")
res = "rc %s; suite hard_status %s (%s), tiling %s, citation_sweep %s, check_marks %s, part validator %s; %s" % (
    "/".join(str(x[0]) for x in (a, b, c, d, e)), a[1]["hard_status"], a[1]["per_check"]["greek_normalize_dryrun"], b[1]["status"], c[1]["status"], d[1]["status"], e[1]["verdict"],
    "refs_mirror %s, role_tokens %s, ngram7 %s" % tuple(a[1]["per_check"][k] for k in ("refs_mirror", "role_tokens", "ngram7")))
open(W + "/rerun.json", "w", encoding="utf-8", newline="\n").write(json.dumps({"result": res}))
print(res, e[1]["problems"])
