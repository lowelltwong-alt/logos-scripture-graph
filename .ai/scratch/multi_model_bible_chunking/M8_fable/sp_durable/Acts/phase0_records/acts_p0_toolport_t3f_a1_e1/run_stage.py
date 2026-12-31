"""Run the mirror adapter in --stage mode (never --install), capture its JSON, write it LF-only, print a summary.
usage: run_stage.py STAGE_DIRNAME REPORT_NAME   (both relative to OUT)"""
import hashlib, json, os, subprocess, sys
OUT = os.path.dirname(os.path.abspath(__file__))
stage, rep = sys.argv[1], sys.argv[2]
env = dict(os.environ, PYTHONUTF8="1", TMP=os.path.join(OUT, "tmp"), TEMP=os.path.join(OUT, "tmp"),
           TMPDIR=os.path.join(OUT, "tmp"))
cmd = [sys.executable, "-B", os.path.join(OUT, "mirror", "M8", "sp_durable", "Acts", "tools", "_adapt_tools_acts.py"),
       "--stage", os.path.join(OUT, stage), "--extra-spec", os.path.join(OUT, "spec_t3.py")]
p = subprocess.run(cmd, capture_output=True, env=env)
so, se = p.stdout.decode("utf-8"), p.stderr.decode("utf-8")
summary = {"exit": p.returncode, "stderr_tail": se[-600:]}
try:
    d = json.loads(so)
except Exception:
    print(json.dumps(summary, ensure_ascii=False)); sys.exit(1)
d["_command"] = "python -B OUT\\mirror\\M8\\sp_durable\\Acts\\tools\\_adapt_tools_acts.py --stage OUT\\%s --extra-spec OUT\\spec_t3.py" % stage
with open(os.path.join(OUT, rep), "w", encoding="utf-8", newline="\n") as f:
    json.dump(d, f, ensure_ascii=False, indent=1); f.write("\n")
full = {}
for n in d["tools"]:
    with open(os.path.join(OUT, stage, n), "rb") as f:
        b = f.read()
    full[n] = {"sha256": hashlib.sha256(b).hexdigest(), "lines": b.count(b"\n"), "crlf": b.count(b"\r\n")}
summary.update(residual_count=d["residual_count"], residual=d["residual"][:12], files=full)
print(json.dumps(summary, ensure_ascii=False, indent=0))
