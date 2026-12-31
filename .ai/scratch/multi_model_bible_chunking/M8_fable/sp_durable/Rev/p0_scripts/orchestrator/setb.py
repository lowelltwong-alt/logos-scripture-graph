import json, sys, re
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); X = SP / "Rev/review/extracts"
R = [json.loads(l) for l in (X / "W5_word_study.v1.jsonl").read_text(encoding="utf-8").splitlines()]
k = next(r for r in R if r.get("kind") == "strongs"); nt = k["nt_occurrences"]
print("nt_occurrences keys", list(nt), "| B:", json.dumps(nt.get("B"), ensure_ascii=False)[:330])
for i in range(1, 11):
    low = zero = tot = 0; ex = []
    for r in map(json.loads, (X / ("W%d_word_study.v1.jsonl" % i)).read_text(encoding="utf-8").splitlines()):
        if not r.get("kind"): continue
        b = (r.get("nt_occurrences") or {}).get("B") or {}; s = ((r.get("book_occurrences") or {}).get("sbl") or {}).get("count", 0); tot += 1
        if isinstance(b.get("total"), int) and b["total"] < s: low += 1; zero += b["total"] == 0; ex.append(r["key"])
    print("W%d lemma rows %d, B total below Rev's own SBL count: %d (zero: %d) %s" % (i, tot, low, zero, ex[:6]))
pat = re.compile(r"nt_occurrences(?!\.A)|set B|NT set|\bB total|SBLGNT (NT )?total", re.I)
for p in sorted((SP / "Rev/review/landed").glob("lens_*.json")):
    d = json.loads(p.read_text(encoding="utf-8")); hits = []
    def w(o, path=""):
        if isinstance(o, dict):
            for a, v in o.items(): w(v, path + "/" + a)
        elif isinstance(o, list):
            for j, v in enumerate(o): w(v, path + "/%d" % j)
        elif isinstance(o, str) and pat.search(o): hits.append((path[:70], o[max(0, pat.search(o).start() - 60):pat.search(o).end() + 80]))
    w(d)
    if hits: print(p.name, len(hits), hits[:4])
n = 0
for p in sorted((SP / "Rev/writer_landed").glob("W*/W*_rows.jsonl")):
    for l in p.read_text(encoding="utf-8").splitlines(): n += len(re.findall(r"(New Testament|NT)[^.]{0,40}(occur|times|only here)|hapax", l))
print("writer-row phrases about NT counts:", n)
