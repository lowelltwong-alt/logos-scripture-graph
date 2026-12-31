"""R279 point 4, by measurement: did the page of 16:13-20, which the passed find test used, change only by the ordered labels, and are the
test's quotations still there? Two decision indexes are read with the same viewer; nothing is written but OUT (create-only).
usage from sp_durable: find_page_check.v2.py OLD_INDEX NEW_INDEX FIND_TEST.json OUT.json WHY   (v2: the reason is an argument)"""
import difflib, hashlib, json, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
old, new, test, out, why = sys.argv[1:]; UNIT = "M8-Matt-106"; V = "campaign/decision_index/show_decision.py"
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
def page(index, *a):
    r = subprocess.run([sys.executable, "-B", V, *a, "--index", index], capture_output=True, stdin=subprocess.DEVNULL); assert r.returncode == 0, r.stderr[-300:]
    return r.stdout.decode("utf-8").replace("\r\n", "\n").splitlines()
def texts(o):
    if isinstance(o, dict): return [t for v in o.values() for t in texts(v)]
    if isinstance(o, list): return [t for v in o for t in texts(v)]
    return [o] if isinstance(o, str) else []
flat = lambda s: " ".join(s.split())
views = {"page": ["--unit", UNIT], "every step": ["--unit", UNIT, "--trail"], "still open": ["--unit", UNIT, "--open"], "every step in full": ["--unit", UNIT, "--full"], "ten hardest": ["--hardest", "10"]}
res, seen = {}, {"old": [], "new": []}
for n, a in views.items():
    x, y = page(old, *a), page(new, *a); seen["old"] += x; seen["new"] += y
    d = [l for l in difflib.unified_diff(x, y, lineterm="", n=0) if l[:3] not in ("---", "+++") and l[:2] != "@@"]
    res[n] = {"lines_old": len(x), "lines_new": len(y), "changed_lines": d}
q = [t if isinstance(t, str) else next(t[k] for k in ("quote", "words", "text") if k in t) for t in json.load(open(test, encoding="utf-8"))["quotes"]]
rows = [json.loads(l) for l in open(new, encoding="utf-8") if l.strip()]; whole = flat("\n".join(texts(rows)))
r = {"schema": "m8_find_page_check.v1", "book": "Matt", "why": why, "made_by": "p0_scripts/trail/later_answers/find_page_check.v2.py", "unit": UNIT,
     "index_the_find_test_read": sha(old), "index_in_force": sha(new), "viewer": sha(V), "find_test": sha(test), "views": res,
     "quotations": len(q), "quotations_in_the_new_index": sum(flat(t) in whole for t in q),
     "quotations_on_the_new_pages": sum(flat(t) in flat(" ".join(seen["new"])) for t in q), "quotations_on_the_old_pages": sum(flat(t) in flat(" ".join(seen["old"])) for t in q)}
open(out, "x", encoding="utf-8", newline="\n").write(json.dumps(r, ensure_ascii=False, indent=1) + "\n")
print({k: len(v["changed_lines"]) for k, v in res.items()}, {k: v for k, v in r.items() if k.startswith("quot")})
