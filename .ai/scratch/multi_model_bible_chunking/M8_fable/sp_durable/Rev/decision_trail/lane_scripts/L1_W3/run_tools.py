"""Run the pinned RUN tools on the private rows copy; capture output into OUT\\work; print a short summary."""
import json, os, subprocess, sys

T = "C:\\wt\\logos-t423-m8-fable\\.ai\\scratch\\multi_model_bible_chunking\\M8_fable\\sp_durable\\Rev\\tools\\"
VW = "C:\\wt\\logos-t423-m8-fable\\.ai\\scratch\\multi_model_bible_chunking\\M8_fable\\sp_durable\\Rev\\writer_lanes\\_validate_writer_part_rev.py"
W = "C:\\Users\\lowel\\AppData\\Local\\Temp\\claude\\s\\436798171448\\scratchpad\\rev_r\\lane_L1_W3\\work\\"
ROWS = W + "W3_rows.jsonl"
env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1", PYTHONIOENCODING="utf-8")
runs = [
    ("run_validator_suite.py", [sys.executable, "-B", T + "run_validator_suite.py", ROWS]),
    ("check_tiling.py", [sys.executable, "-B", T + "check_tiling.py", ROWS, "--range", "Rev.4.1-Rev.5.14"]),
    ("citation_sweep.py", [sys.executable, "-B", T + "citation_sweep.py", ROWS]),
    ("check_marks.py", [sys.executable, "-B", T + "check_marks.py", ROWS]),
    ("_validate_writer_part_rev.py", [sys.executable, "-B", VW, ROWS, "--part", "W3"]),
]
res = []
for name, cmd in runs:
    p = subprocess.run(cmd, cwd=W, env=env, capture_output=True, text=True, encoding="utf-8")
    with open(W + "out_" + name + ".txt", "w", encoding="utf-8", newline="\n") as f:
        f.write("RC %d\n--- STDOUT\n%s\n--- STDERR\n%s\n" % (p.returncode, p.stdout, p.stderr))
    tail = (p.stdout.strip()[-600:] + " || ERR: " + p.stderr.strip()[-300:]) if p.stderr.strip() else p.stdout.strip()[-600:]
    res.append({"tool": name, "rc": p.returncode, "tail": tail})
    print("=====", name, "rc", p.returncode)
    print(tail.replace("\n", " | ")[:900])
rep = W + "W3_rows.jsonl.validator_report.json"
if os.path.exists(rep):
    d = json.load(open(rep, encoding="utf-8"))
    print("===== validator_report summary")
    print(json.dumps(d.get("summary"), ensure_ascii=False)[:1500])
    mem = d.get("members") or d.get("results") or {}
    if isinstance(mem, dict):
        for k, v in mem.items():
            st = v.get("status") if isinstance(v, dict) else v
            print(" member", k, st)
    elif isinstance(mem, list):
        for v in mem:
            print(" member", v.get("name"), v.get("status"))
json.dump(res, open(W + "tool_runs.json", "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
