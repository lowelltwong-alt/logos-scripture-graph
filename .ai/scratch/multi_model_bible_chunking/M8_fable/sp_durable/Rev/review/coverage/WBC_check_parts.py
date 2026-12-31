"""check_parts.py BOOK.jsonl NEW_FOLDER: cuts the 95-row book into its ten writer parts inside NEW_FOLDER (created; give a full path inside your OUT\\work) and runs run_validator_suite.py and _validate_writer_part_rev.py on each, three at a time. Prints one line per part, then every problem. ngram7 is judged on the whole book elsewhere."""
import collections, hashlib, json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); W = Path(sys.argv[2]); W.mkdir(exist_ok=True); env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1"); P = collections.OrderedDict()
for l in Path(sys.argv[1]).read_text(encoding="utf-8").splitlines(): P.setdefault(json.loads(l)["decision_id"].split("-")[0], []).append(l)
def one(k):
    a = W / (k + "_after.jsonl"); b = ("\n".join(P[k]) + "\n").encode("utf-8"); a.write_bytes(b); run = lambda *x: subprocess.run([sys.executable, "-B", *map(str, x)], cwd=W, env=env, capture_output=True, text=True, encoding="utf-8")
    d = json.loads(run(SP / "Rev/tools/run_validator_suite.py", a).stdout); v = run(SP / "Rev/writer_lanes/_validate_writer_part_rev.py", a, "--part", k); e = json.loads(v.stdout[v.stdout.index("{"):])
    return "%s %d rows | suite %s dead %s flags %s | writer part %s, %d problems | %s" % (k, len(P[k]), d["hard_status"], d["dead_members"], d["triage_flags"], e["verdict"], len(e["problems"]), hashlib.sha256(b).hexdigest()[:12]) + "".join("\n   " + x for x in e["problems"])
with ThreadPoolExecutor(3) as X:
    for o in X.map(one, P): print(o, flush=True)
