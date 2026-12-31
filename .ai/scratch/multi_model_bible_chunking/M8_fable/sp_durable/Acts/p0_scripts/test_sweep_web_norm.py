"""Regression test for sweep.py --web (2026-12-09, defect found by Mark, relayed by the parent): the query went through
norm_english (curly quotes, apostrophes and dashes to ASCII) but the WEB text it was compared against did not, so any
query with an apostrophe, a curly quote or a dash under-counted, often to 0 (MEASURED on Acts: --web "God's" gave 0).

The expected counts are computed WITHOUT norm_english: a verse is a hit when its lowercased clean text contains the
query in any of its typographic spellings (each straight apostrophe as ' or U+2019; each hyphen as -, U+2014 or U+2013).
So the test does not share the code path it checks. It runs the installed sweep.py as a subprocess and writes nothing.
usage: python -B test_sweep_web_norm.py      (exit 0 = every check ok)
"""
import itertools
import json
import os
import subprocess
import sys
from pathlib import Path

ACTS = Path(__file__).resolve().parents[1]
TOOLS = ACTS / "tools"
sys.path.insert(0, str(TOOLS))
sys.dont_write_bytecode = True
from acts_lib import load_verse_maps  # noqa: E402

web, _rp = load_verse_maps()
ALT = {"'": ["'", "’"], "-": ["-", "—", "–"]}


def spellings(q):
    parts = [ALT.get(ch, [ch]) for ch in q.lower()]
    return {"".join(p) for p in itertools.product(*parts)}


def expected(q):
    forms = spellings(q)
    return sorted((r for r, d in web.items() if any(f in d["clean"].lower() for f in forms)),
                  key=lambda r: list(web).index(r))


def run(q):
    env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
    r = subprocess.run([sys.executable, "-B", str(TOOLS / "sweep.py"), "--web", q], capture_output=True, text=True,
                       encoding="utf-8", env=env, cwd=str(TOOLS))
    return json.loads(r.stdout)


checks = []
# the dash query is taken from the text itself: the words either side of the first em dash, dash written as '-'
dash_q = None
for r, d in web.items():
    t = d["clean"]
    i = t.find("—")
    if i > 0:
        left = t[:i].split()[-1:]
        right = t[i + 1:].split()[:1]
        if left and right:
            dash_q = left[0] + "-" + right[0]
            break
for q in ["God's", "Lord's"] + ([dash_q] if dash_q else []):
    got, want = run(q), expected(q)
    checks.append({"query": q, "count": got["count"], "expected": len(want),
                   "ok": got["count"] == len(want) and got["refs"] == want and len(want) > 0})
res = {"checks": len(checks), "ok": sum(c["ok"] for c in checks), "dash_query_found": dash_q is not None,
       "detail": checks}
print(json.dumps(res, ensure_ascii=False, indent=1))
raise SystemExit(0 if res["ok"] == res["checks"] and res["checks"] >= 2 else 1)
