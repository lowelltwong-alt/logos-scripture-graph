"""Pack every scratch file of Acts whose bytes stand nowhere in SP/Acts into one zip, with a list of digests, and read the zip back.
Left out, and listed with the reason: planted test copies of the word files (au_cases*), and the lanes named with --running.
The zip holds lexicon and MorphGNT text, so its name says _NOT_FOR_COMMIT. Deletes nothing.
usage: save_scratch_acts.v2.py SCRATCH ACTS OUT_DIR NAME [--leave-out PREFIX=REASON ...] [--running W11 W12]
v2 adds --leave-out: every file under PREFIX (a path inside SCRATCH) is left out and listed with its digest and the reason."""
import hashlib, json, re, sys, zipfile
from collections import Counter
from pathlib import Path
S, A, O, name = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), sys.argv[4]; running = sys.argv[sys.argv.index("--running") + 1:] if "--running" in sys.argv else []
skip = [sys.argv[i + 1].split("=", 1) for i, a in enumerate(sys.argv) if a == "--leave-out"]
if "_NOT_FOR_COMMIT" not in name: sys.exit("REFUSED: the name must hold _NOT_FOR_COMMIT")
z, lst = O / (name + ".zip"), O / (name + ".digests.jsonl")
if z.exists() or lst.exists(): sys.exit("REFUSED: %s exists" % name)
sha = lambda b: hashlib.sha256(b).hexdigest(); have, held = set(), {}
for p in A.rglob("*"):
    if p.is_file():
        if p.suffix == ".zip" and "acts_scratch_save" in p.name:
            with zipfile.ZipFile(p) as q: held.update({sha(q.read(i)): "%s:%s" % (p.name, i.filename) for i in q.infolist()})
        have.add(sha(p.read_bytes()))
rows, first = [], {}
with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as q:
    for p in sorted(S.rglob("*")):
        if not p.is_file() or O in p.parents: continue
        r = p.relative_to(S).as_posix(); b = p.read_bytes(); d = sha(b); e = {"path": r, "sha256": d, "bytes": len(b)}
        if d in have: continue
        if d in held: e.update(status="IN AN EARLIER SAVE", where=held[d])
        elif re.match(r"acts_p0/lex/au_cases\d*/", r) and p.name in ("acts_words.v1.jsonl", "acts_lemmas.v1.jsonl"): e.update(status="LEFT OUT", why="planted test copy of a word file, made by the checker's self-test; its result file is in the zip")
        elif any(r.startswith("acts_w/lane_%s/" % x) for x in running): e.update(status="LEFT OUT", why="the writer is still running; saved after its landing")
        elif any(r.startswith(x) for x, _ in skip): e.update(status="LEFT OUT", why=next(w for x, w in skip if r.startswith(x)))
        elif d in first: e.update(status="SAME BYTES", where=first[d])
        else: q.writestr(zipfile.ZipInfo(r, (2026, 12, 21, 0, 0, 0)), b, zipfile.ZIP_DEFLATED, 9); first[d] = r; e.update(status="IN THE ZIP")
        rows.append(e)
bad = []
with zipfile.ZipFile(z) as q:
    if q.testzip(): sys.exit("the zip does not read back")
    want = {x["path"]: x["sha256"] for x in rows if x["status"] == "IN THE ZIP"}
    bad = [i.filename for i in q.infolist() if sha(q.read(i)) != want.get(i.filename)]; n = len(q.infolist())
if bad or n != len(want): sys.exit("READ-BACK FAILED: %s" % bad[:5])
head = {"save": name, "zip_sha256": sha(z.read_bytes()), "zip_bytes": z.stat().st_size, "counts": dict(Counter(x["status"] for x in rows)), "read_back": "%d of %d members have their digest" % (n, n), "never_commit": "the zip holds lexicon and MorphGNT text"}
lst.write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in [head] + rows), encoding="utf-8", newline="\n"); print(json.dumps(head, indent=1))
