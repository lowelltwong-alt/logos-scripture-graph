"""Did any finished run get an out-of-date version of the rows? For each launch with a brief: every rows file it pins (path and digest), judged against
(a) the bytes of every version of that part that exists, (b) which versions had already been installed when the run was launched (install receipts, else file time)."""
import collections, datetime as dt, hashlib, json, re
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); R = SP / "Rev"; sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
W = [json.loads(l) for l in open("worker_runs.draft.jsonl", encoding="utf-8")]; J = lambda p: [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]
ver = collections.defaultdict(list)                                                    # part -> [(installed at, kind, path, sha)]
iso = lambda p: dt.datetime.fromtimestamp(p.stat().st_mtime, dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
for p in list(R.glob("writer_landed/W*/W*_rows*.jsonl")) + list(R.glob("review/accepted/W*_rows.jsonl")) + list(R.glob("review/byte_fix/W*_rows*.jsonl")) + list(R.glob("review/landed/*rows*.jsonl")):
    m = re.search(r"W\d+", p.name) or re.search(r"W\d+", str(p.parent)); ver[m[0]].append((iso(p), p.relative_to(R).as_posix(), sha(p)))
known = {s: (k, a, t) for k, L in ver.items() for t, a, s in L}; n = pins = 0; lanes = collections.Counter(); odd = []; none = []
for w in W:
    b = (SP / w["instructions"]["path"]).read_text(encoding="utf-8"); got = []
    for m in re.finditer(r"SP\\(Rev\\[^`|]*?rows[^`|]*?\.jsonl)`[^\n]*?`?([0-9a-f]{64})", b): got.append((m[1].replace("\\", "/")[4:], m[2]))
    got = sorted(set(got))
    if not got: none.append(w["run"]); continue
    n += 1; lanes[re.sub(r"_[aW]?\d.*|#.*", "", w["run"].replace("rev_review_", "").replace("rev_", ""))[:14]] += 1
    for rel, d in got:
        pins += 1; v = known.get(d)
        if not v: odd.append((w["run"], w["launched_at"], rel, d[:12], "digest is no version that stands now")); continue
        part, path, t = v; newer = [(a, x) for x, a, s in ver[part] if s != d and x < w["launched_at"] and x > t]
        if path != rel: odd.append((w["run"], rel, "digest belongs to", path))
        if newer: odd.append((w["run"], w["launched_at"], rel, "newer version existed:", newer))
print("runs in the worker record", len(W), "| that pin rows", n, "| pins", pins, dict(lanes)); print("versions by part", {k: len(v) for k, v in sorted(ver.items())}); print("to look at:", len(odd)); [print("  ", x) for x in odd[:30]]
print("runs with no rows pin", len(none), collections.Counter(re.sub(r"_a\d.*", "", x)[:22] for x in none if "review" in x and "tooling" not in x))
