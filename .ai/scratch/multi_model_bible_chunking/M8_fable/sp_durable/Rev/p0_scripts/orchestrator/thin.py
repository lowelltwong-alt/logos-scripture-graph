import collections, json, re, subprocess, statistics as st, base64, sys
from pathlib import Path
W = r"C:\wt\logos-t423-m8-fable"; M = Path(W) / ".ai/scratch/multi_model_bible_chunking/M8_fable"; D = Path(sys.argv[1]); P = ".ai/scratch/multi_model_bible_chunking/M8_fable/"
R = subprocess.run(["git", "-C", W, "remote", "get-url", "origin"], capture_output=True, text=True).stdout.strip(); R = re.sub(r"\.git$", "", re.sub(r".*github\.com[:/]", "", R))
J = lambda s: [json.loads(x) for x in s.splitlines() if x.strip()]; books = {}
for r in sorted((M / "receipts").glob("*_completion.json")):
    b = r.name[:-16]; books[b] = ("full", max((J(q.read_text(encoding="utf-8")) for q in (M / "book_chunks" / b).glob("*.jsonl")), key=len))
tr = json.loads((D / "main_tree.json").read_text(encoding="utf-8"))["tree"]
for x in tr:
    m = re.match(re.escape(P) + r"book_chunks/([^/]+)/[^/]+\.jsonl$", x["path"])
    if m and m.group(1) not in books:
        v = J(base64.b64decode(json.loads(subprocess.run(["gh", "api", "repos/%s/git/blobs/%s" % (R, x["sha"])], capture_output=True).stdout)["content"]).decode("utf-8"))
        if len(v) > len(books.get(m.group(1), ("", []))[1]): books[m.group(1)] = ("lean", v)
wd = lambda s: len(re.findall(r"\w+", s)); txt = lambda v: v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)
norm = lambda s: re.sub(r"\d+", "#", re.sub(r"\s+", " ", s.lower())).strip()
tot = collections.defaultdict(collections.Counter); thin = []
for b, (k, rows) in books.items():
    sc = collections.Counter(); 
    for r in rows: sc.update({norm(s) for s in re.split(r"(?<=[.;])\s+", txt(r["boundary_rationale"])) if wd(s) >= 5})
    w = [wd(txt(r["boundary_rationale"])) for r in rows]; a = [wd(txt(r["strongest_rejected_alternative"])) for r in rows]; cop = sh = na = 0
    for r, x, y in zip(rows, w, a):
        s = [norm(q) for q in re.split(r"(?<=[.;])\s+", txt(r["boundary_rationale"])) if wd(q) >= 5]; c = bool(s) and sum(sc[q] >= 3 for q in s) / len(s) >= .5
        cop += c; sh += x < 20; na += y < 12
        if c or x < 20 or y < 12: thin.append((b, r.get("chunk_decision_id"), x, y))
    print("%-6s %s rows %3d | reason words median %3d min %3d | rival median %3d min %3d | under 20 words %3d | rival under 12 %3d | mostly copied %3d" % (b, k, len(rows), st.median(w), min(w), st.median(a), min(a), sh, na, cop))
    tot[k].update(rows=len(rows), short=sh, rival_short=na, copied=cop, books=1)
print({k: dict(v) for k, v in tot.items()}, "| any signal", len(thin)); Path(D / "thin_rows.json").write_text(json.dumps(thin), encoding="utf-8")
mn = sorted(thin, key=lambda z: z[2])[:3]
for b, i, x, y in mn:
    r = next(r for r in books[b][1] if r.get("chunk_decision_id") == i); print(b, i, "|", txt(r["boundary_rationale"])[:260], "|| RIVAL:", txt(r["strongest_rejected_alternative"])[:200])
