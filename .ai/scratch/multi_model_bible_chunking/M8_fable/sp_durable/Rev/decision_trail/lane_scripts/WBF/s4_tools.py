import sys, re, json, os, subprocess
sys.path.insert(0, r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBF\work")
from wlib import *
env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1", PYTHONIOENCODING="utf-8")
ln = [l for l in STRAT.split("\n") if l.startswith("Reception (rule 7)")][0]
print("strat reception line has 22:14:", "22:14" in ln, "| canon:", "canon" in ln, "| 22:18-22:19:", "22:18-22:19" in ln)
for m in re.finditer(r"[^;.]*(22:14|canon)[^;.]*", ln): print("   ", m.group(0).strip()[:260])
R = rows("after.jsonl")
suite = os.path.join(SP, "Rev", "tools", "run_validator_suite.py")
pv = os.path.join(SP, "Rev", "writer_lanes", "_validate_writer_part_rev.py")
r = subprocess.run([sys.executable, "-B", suite, os.path.join(WORK, "after.jsonl")], cwd=WORK, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")
open(os.path.join(WORK, "suite_out.txt"), "w", encoding="utf-8", newline="\n").write(r.stdout + "\n---STDERR---\n" + r.stderr)
print("SUITE rc", r.returncode, "stdout chars", len(r.stdout), "stderr chars", len(r.stderr))
res = {"suite_rc": r.returncode, "parts": {}}
for n in range(1, 11):
    part = "W%d" % n
    pr = [dict(x) for x in R if x["writer_part"] == part]
    for i, x in enumerate(pr, 1): x["chunk_index_in_book"] = i
    fp = os.path.join(WORK, "part_%s.jsonl" % part)
    with open(fp, "w", encoding="utf-8", newline="\n") as f:
        for x in pr: f.write(json.dumps(x, ensure_ascii=False) + "\n")
    q = subprocess.run([sys.executable, "-B", pv, fp, "--part", part], cwd=WORK, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")
    open(os.path.join(WORK, "part_%s_out.txt" % part), "w", encoding="utf-8", newline="\n").write(q.stdout + "\n---STDERR---\n" + q.stderr)
    summ = ""
    try:
        j = json.loads(q.stdout)
        summ = {k: (v if not isinstance(v, (list, dict)) else len(v)) for k, v in j.items()}
    except Exception as e:
        summ = "non-json: " + q.stdout[:200].replace("\n", " ") + " | err: " + q.stderr[-200:].replace("\n", " ")
    res["parts"][part] = {"rc": q.returncode, "rows": len(pr), "summary": summ}
    print(part, "rc", q.returncode, "rows", len(pr), str(summ)[:420])
json.dump(res, open(os.path.join(WORK, "tools_res.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False)
