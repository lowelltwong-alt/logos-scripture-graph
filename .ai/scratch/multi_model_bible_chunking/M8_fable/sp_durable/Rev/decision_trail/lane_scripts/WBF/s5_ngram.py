import sys, re, json, os, subprocess
sys.path.insert(0, r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBF\work")
from wlib import *
env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1", PYTHONIOENCODING="utf-8")
suite = os.path.join(SP, "Rev", "tools", "run_validator_suite.py")
r = subprocess.run([sys.executable, "-B", suite, os.path.join(WORK, "before.jsonl")], cwd=WORK, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")
open(os.path.join(WORK, "suite_before_out.txt"), "w", encoding="utf-8", newline="\n").write(r.stdout + "\n---STDERR---\n" + r.stderr)
try: jb = json.loads(r.stdout); print("BEFORE suite rc", r.returncode, jb["hard_status"], jb["triage_flags"], jb["per_check"])
except Exception as e: print("before parse fail", r.stdout[:300])
def rep(name): return json.load(open(os.path.join(WORK, name + ".validator_report.json"), encoding="utf-8"))
ra = rep("after.jsonl"); rb = rep("before.jsonl")
print("report keys", list(ra.keys())[:30])
def find(o, key, path=""):
    if isinstance(o, dict):
        for k, v in o.items():
            if key in k.lower(): yield path + "/" + k, v
            yield from find(v, key, path + "/" + k)
for p, v in find(ra, "ngram"):
    print("AFTER", p, type(v).__name__, (len(v) if hasattr(v, "__len__") else v), json.dumps(v, ensure_ascii=False)[:700])
def strings(rp):
    out = {}
    for p, v in find(rp, "ngram"):
        def walk(o):
            if isinstance(o, dict):
                s = o.get("ngram") or o.get("gram") or o.get("string") or o.get("text")
                if isinstance(s, (str, list)):
                    out[" ".join(s) if isinstance(s, list) else s] = o
                for x in o.values(): walk(x)
            elif isinstance(o, list):
                for x in o: walk(x)
        walk(v)
    return out
sa = strings(ra); sb = strings(rb)
print("ngram strings after", len(sa), "before", len(sb), "new in after", len(set(sa) - set(sb)), "gone", len(set(sb) - set(sa)))
with open(os.path.join(WORK, "ngram_after.txt"), "w", encoding="utf-8", newline="\n") as f:
    for s in sorted(sa): f.write(("NEW " if s not in sb else "    ") + s + " || " + json.dumps({k: v for k, v in sa[s].items() if k not in ("ngram", "gram", "string", "text")}, ensure_ascii=False)[:160] + "\n")
