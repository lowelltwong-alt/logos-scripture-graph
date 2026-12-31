"""Lane T3: run the mirror adapter exactly as the brief's command line, save its printed JSON (LF, no BOM) and print a
short residual summary. Usage: python -B run_stage.py STAGE_DIR REPORT_NAME [MAXLINES]"""
import collections, json, os, subprocess, sys
OUT = os.path.dirname(os.path.abspath(__file__))
stage, rep = sys.argv[1], sys.argv[2]
maxl = int(sys.argv[3]) if len(sys.argv) > 3 else 400
env = dict(os.environ, PYTHONUTF8="1", TMP=os.path.join(OUT, "tmp"), TEMP=os.path.join(OUT, "tmp"),
           TMPDIR=os.path.join(OUT, "tmp"))
cmd = [sys.executable, "-B", os.path.join(OUT, "mirror", "M8", "sp_durable", "Acts", "tools", "_adapt_tools_acts.py"),
       "--stage", os.path.join(OUT, stage), "--extra-spec", os.path.join(OUT, "spec_t3.py")]
p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", env=env)
if p.returncode != 0:
    print("ADAPTER EXIT", p.returncode, p.stderr[-3000:])
    sys.exit(p.returncode)
with open(os.path.join(OUT, rep), "w", encoding="utf-8", newline="\n") as f:
    f.write(p.stdout)
r = json.loads(p.stdout)
print("residual_count", r["residual_count"], collections.Counter(x.split(":")[0] for x in r["residual"]))
print(json.dumps(r["tools"]))
for x in r["residual"][:maxl]:
    print(x[:170])
