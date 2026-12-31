# L1F W3 lane tool runner: runs the pinned RUN tools on the private copy only; outputs under work\.
import os, subprocess, sys, json

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1F_W3\work"
T = SP + r"\Rev\tools"
COPY = WORK + r"\W3_rows.jsonl"
env = dict(os.environ)
env.update({"PYTHONDONTWRITEBYTECODE": "1", "PYTHONUTF8": "1", "PYTHONIOENCODING": "utf-8"})

RUNS = [
    ("run_validator_suite", [T + r"\run_validator_suite.py", COPY]),
    ("check_tiling", [T + r"\check_tiling.py", COPY, "--range", "Rev.4.1-Rev.5.14"]),
    ("citation_sweep", [T + r"\citation_sweep.py", COPY]),
    ("check_marks", [T + r"\check_marks.py", COPY]),
    ("validate_writer_part", [SP + r"\Rev\writer_lanes\_validate_writer_part_rev.py", COPY, "--part", "W3"]),
]
res = []
for name, args in RUNS:
    p = subprocess.run([sys.executable, "-B"] + args, cwd=WORK, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")
    so, se = p.stdout or "", p.stderr or ""
    with open(WORK + "\\tool_%s.out.txt" % name, "w", encoding="utf-8", newline="\n") as f:
        f.write(so.replace("\r\n", "\n"))
        f.write("\n---STDERR---\n")
        f.write(se.replace("\r\n", "\n"))
    print("=== %s rc=%d stdout=%d stderr=%d" % (name, p.returncode, len(so), len(se)))
    if name == "citation_sweep":
        try:
            j = json.loads(so)
            brief = {}
            for k, v in j.items():
                brief[k] = v if isinstance(v, (str, int, float, bool)) or v is None else ("%s(%d)" % (type(v).__name__, len(v)))
            print("   ", json.dumps(brief, ensure_ascii=False)[:1500])
            for k, v in j.items():
                if isinstance(v, (list, dict)) and v and k not in ("rows",):
                    print("    %s: %s" % (k, json.dumps(v, ensure_ascii=False)[:500]))
        except Exception as e:
            print("    (not JSON: %s)" % e)
            for l in so.strip().split("\n")[-12:]:
                print("   ", l[:220])
    else:
        lines = so.strip().split("\n")
        for l in lines[-28:]:
            print("   ", l[:240])
    if se.strip():
        for l in se.strip().split("\n")[-6:]:
            print("    ERR:", l[:240])
    res.append({"tool": name, "args": " ".join(a.replace(SP, "SP").replace(WORK, "OUT\\work") for a in args), "rc": p.returncode})
with open(WORK + "\\tool_runs.json", "w", encoding="utf-8", newline="\n") as f:
    json.dump(res, f, indent=1)
