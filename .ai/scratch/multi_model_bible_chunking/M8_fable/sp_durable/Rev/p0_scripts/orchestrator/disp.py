import json, re, subprocess, collections
from pathlib import Path
W = r"C:\wt\logos-t423-m8-fable"; M = Path(W) / ".ai/scratch/multi_model_bible_chunking/M8_fable"; SP = M / "sp_durable"; P = ".ai/scratch/multi_model_bible_chunking/M8_fable/"
def g(*a): return subprocess.run(["git", "-C", W, *a], capture_output=True).stdout.decode("utf-8", "replace")
L = (M / "ERROR_PATTERN_LEDGER.v1.md").read_text(encoding="utf-8").splitlines()
for i, x in enumerate(L):
    if x.startswith("## ") and re.search(r"OW-(17|18|19)\b", x): print(i + 1, x[:170])
out = []
for r in sorted((M / "receipts").glob("*_completion.json")):
    b = r.name[:-16]; j = json.loads(r.read_text(encoding="utf-8")); ks = [k for k in j if re.search("clos|complet|date|utc|at$", k, re.I)]
    d = next((str(j[k]) for k in ("closed_at_utc", "completed_at_utc", "closed_at", "completed_at", "generated_at_utc", "created_at_utc") if j.get(k)), "")
    if not d: m = re.search(r"2026-\d\d-\d\d", json.dumps(j)); d = "first date in file " + (m.group(0) if m else "?")
    rv = [p for p in (M / "reviews").glob(b + "*")]; n = sum(1 for p in rv for q in ([p] if p.is_file() else p.rglob("*")) if q.is_file())
    sp = [q.name for q in (SP / b).iterdir()] if (SP / b).is_dir() else []
    out.append((d[-10:] if d.startswith("first") else d[:10], b, n, (SP / b / "scholar_record").is_dir(), len(j.get("held_decisions") or []) if isinstance(j.get("held_decisions"), (list, dict)) else j.get("held_decisions"), len(sp)))
for o in sorted(out): print("%s %-5s review files %3d | disputes record %s | held in receipt %s | work folders %d" % o)
T = g("ls-tree", "-r", "--name-only", "origin/main", P).splitlines()
for b in ("Amos", "Gal", "2Cor", "Phil"):
    print(b, [t.split("/sp_durable/")[1].split("/", 1)[1] for t in T if "/sp_durable/%s/" % b in t][:20])
