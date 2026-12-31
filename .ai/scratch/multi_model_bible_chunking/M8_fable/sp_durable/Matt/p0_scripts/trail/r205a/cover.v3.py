"""v3 (mk_cover_v3.py): as-read pieces from MIN, pool copies from COPY_MIN. v2 (mk_cover_v2.py): the pool adds C*/E*.json, the two packet lists, shown_before.v3. R205 A, stage 1 (measure only): for every value that differs between the record the readers in force read (Matt/disputes.json.pre_8d5d8b89d923) and the record now, cover
the new value, left to right, by the longest verbatim pieces (at least MIN characters) found either in that same value as read ("as read") or in a landed worker file the generator
reads (the pool: every string of those files, each with its file and JSON place). What is left is the gaps. Writes per-value covers and gaps; no ruling. Uses check_minimum_trail.leaves
for the value paths. usage (from SP): cover.py MIN OUT.json (create-only)"""
import bisect, hashlib, json, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, "campaign/decision_index")
import check_minimum_trail as C  # noqa: E402
MIN, CMIN, OUT = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]; M = Path("Matt"); T = M / "decision_trail"
SRC = [T / "readers/RS/review_RS.json", T / "readers/RF/review_RF.json", T / "judge/RULING.json", T / "readers/first_marks_order.v1.json", M / "review/r1/FIX_LIST.b1-b8.json",
       M / "review/r1/FIX_LOG.b1-b8.json", T / "readers/seen_note.v4.json", T / "entry_attachments.v1.json", M / "review/r1/rows_fixed.b8.jsonl", M / "review/r1/reviewed_rows.jsonl",
       M / "review/r1/owner_exception_13_53.v1.json", T / "worker_runs.v4.jsonl", M / "fable_end_review/routed_items.v1.jsonl",
       *sorted(p for p in (M / "fable_end_review").glob("routed_items.addendum_*.jsonl") if ".pre_" not in p.name), *sorted((T / "stories/third_writing").glob("b[0-9][0-9].json")),
       *sorted(p for q in sorted(M.glob("review/r1/confirm/C[0-9]*")) for p in q.glob("[AE][0-9][0-9].json")), *sorted((T / "readers").glob("R[SF]/[SF][123]/S*.json")),
       M / "review/r1/packets/packets.json", M / "review/r1/joins/packets/packets.json", T / "readers/shown_before.v3.json"]
parts, spans = [], []
def walk(v, at, f):
    if isinstance(v, str):
        if len(v) >= MIN: spans.append((sum(len(p) + 1 for p in parts), f, at)); parts.append(v)
    elif isinstance(v, dict): [walk(x, f"{at}/{k}", f) for k, x in v.items()]
    elif isinstance(v, list): [walk(x, f"{at}/{i}", f) for i, x in enumerate(v)]
files = {}
for p in SRC:
    b = p.read_bytes(); files[p.as_posix()] = hashlib.sha256(b).hexdigest(); t = b.decode("utf-8")
    if p.suffix == ".jsonl": [walk(json.loads(l), f"line{i + 1}", p.as_posix()) for i, l in enumerate(t.splitlines()) if l.strip()]
    else: walk(json.loads(t), "", p.as_posix())
POOL = "\x00".join(parts); starts = [s[0] for s in spans]
def where(off):
    i = bisect.bisect_right(starts, off) - 1; return spans[i][1], spans[i][2]
def longest(v, i, hay):
    lo, hi = 0, len(v) - i
    while lo < hi:
        m = (lo + hi + 1) // 2
        if hay.find(v[i:i + m]) >= 0: lo = m
        else: hi = m - 1
    return lo
rd = sorted(str(p) for p in M.glob("disputes.json.pre_8d5d8b89d923*"))[0]
(old, _), (new, _) = C.leaves(json.loads(Path(rd).read_text(encoding="utf-8"))), C.leaves(json.loads((M / "disputes.json").read_text(encoding="utf-8")))
diff = sorted(k for k in old.keys() | new.keys() if k not in old or k not in new or old[k] != new[k] or type(old[k]) is not type(new[k]))
out = []
for k in diff:
    nv, ov = new.get(k), old.get(k); rec = {"path": k, "frozen": bool(C.FROZEN_FIELD.search(k.partition("/")[2].split("/")[0] if "/" in k else k)), "in_read": k in old, "in_now": k in new}
    if not isinstance(nv, str):
        rec["kind"] = "gone" if k not in new else type(nv).__name__; rec["value"] = nv; out.append(rec); continue
    os_ = ov if isinstance(ov, str) else ""; cov, gaps, i, g0 = [], [], 0, None
    while i < len(nv):
        a = longest(nv, i, os_) if os_ else 0; b = longest(nv, i, POOL)
        if a >= MIN or b >= CMIN:
            if g0 is not None: gaps.append(nv[g0:i]); g0 = None
            if a >= MIN and (a >= b or b < CMIN): cov.append(["as_read", i, a]); i += a
            else:
                f, at = where(POOL.find(nv[i:i + b])); cov.append(["copy", i, b, f, at]); i += b
        else:
            g0 = i if g0 is None else g0; i += 1
    if g0 is not None: gaps.append(nv[g0:])
    rec.update({"kind": "str", "len": len(nv), "cover": cov, "gaps": gaps}); out.append(rec)
rep = {"schema": "m8_r205a_cover.v3", "min": MIN, "copy_min": CMIN, "read_copy": rd, "read_sha256": hashlib.sha256(Path(rd).read_bytes()).hexdigest(), "now_sha256": hashlib.sha256((M / "disputes.json").read_bytes()).hexdigest(),
       "pool_files": files, "pool_chars": len(POOL), "values": out}
Path(OUT).open("x", encoding="utf-8", newline="\n").write(json.dumps(rep, ensure_ascii=False) + "\n")
S = [r for r in out if r["kind"] == "str"]; G = [g for r in S for g in r["gaps"]]
print("values", len(out), "| strings", len(S), "| no gaps", sum(not r["gaps"] for r in S), "| gap chars", sum(map(len, G)), "of", sum(r["len"] for r in S), "| other kinds", len(out) - len(S), "| pool", len(POOL))
