"""Account for every Acts Phase 0 record: receipted outputs, launch messages, lane scripts, the orchestrator's own checks
and the scripts the log cites. What the project lacks is staged (LF bytes, no byte-order mark) with a manifest; scratch
is only read. usage: collect_phase0_records_acts.py SP SCR STAGE PAIRS_OUT"""
import collections, hashlib, json, re, sys
from pathlib import Path

SP, SCR, STAGE, PAIRS = map(Path, sys.argv[1:5])
ACTS = SP / "Acts"
DEST = "phase0_records"
raw_sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
def lf(b): return (b[3:] if b.startswith(b"\xef\xbb\xbf") else b).replace(b"\r\n", b"\n")
have = {}
for p in sorted(ACTS.rglob("*")):
    if p.is_file() and "__pycache__" not in p.parts:
        b = p.read_bytes()
        for h in (raw_sha(b), raw_sha(lf(b))): have.setdefault(h, p.relative_to(SP).as_posix())
rows, staged, count = [], {}, collections.Counter()
SECRET = re.compile(rb"sk-ant|api[_-]?key\s*[=:]|BEGIN [A-Z ]*PRIVATE|password\s*[=:]", re.I)


def keep(src, rel, meta, want=None):
    """Record one file: already in the project, staged now, or unavailable."""
    if not src.is_file():
        if want and want in have: rows.append(dict(meta, status="IN_PROJECT", path=have[want], sha256=want)); count["IN_PROJECT"] += 1
        else: rows.append(dict(meta, status="UNAVAILABLE", source_path=str(src), receipted_sha256=want)); count["UNAVAILABLE"] += 1
        return
    raw = src.read_bytes(); b = lf(raw); h, r = raw_sha(b), raw_sha(raw)
    if want and r != want:
        if want in have: rows.append(dict(meta, status="IN_PROJECT", path=have[want], sha256=want, note="the scratch file changed after the receipt")); count["IN_PROJECT"] += 1; return
        meta = dict(meta, note="scratch bytes differ from the receipt's digest", receipted_sha256=want); count["RECEIPT_MISMATCH"] += 1
    if not b: rows.append(dict(meta, status="EMPTY", source_path=str(src))); count["EMPTY"] += 1; return
    if h in have or r in have: rows.append(dict(meta, status="IN_PROJECT", path=have.get(r) or have[h], sha256=h, source_sha256=r)); count["IN_PROJECT"] += 1; return
    try: b.decode("utf-8")
    except UnicodeDecodeError: rows.append(dict(meta, status="SKIPPED", why="not UTF-8 text", source_path=str(src))); count["SKIPPED"] += 1; return
    if b"\r" in b or SECRET.search(b): rows.append(dict(meta, status="SKIPPED", why="lone CR or a secret-like string", source_path=str(src))); count["SKIPPED"] += 1; return
    q = "%s/%s" % (DEST, rel)
    if q in staged: raise SystemExit("REFUSED: two files for %s" % q)
    f = STAGE / rel; f.parent.mkdir(parents=True, exist_ok=True)
    with open(f, "xb") as fh: fh.write(b)
    staged[q] = h; have[h] = have[r] = "Acts/" + q
    rows.append(dict(meta, status="COPIED", path="Acts/" + q, sha256=h, bytes=len(b), source_path=str(src), source_sha256=r, bytes_changed=raw != b)); count["COPIED"] += 1


rec = [json.loads(l) for l in (ACTS / "acts_phase0_attempt_receipts.jsonl").read_text(encoding="utf-8").splitlines()]
lanes = {}
for r in rec:
    ex = r.get("execution_id") or r["amends_execution_id"]
    m = {"execution_id": ex}
    if r["record_kind"] == "launch":
        lanes[ex] = {"kind": "lane", "execution_id": ex, "lane": r["lane"], "role": r.get("role"), "model_ordered": r["model"], "launched_at": r["launched_at"]}
        for k in ("launch_message", "brief"):
            p = Path(r[k]) if ":" in r[k] else SP.parent / r[k]
            keep(p, "%s/%s" % (ex.replace("#", "_"), p.name), dict(m, kind=k), r[k + "_sha256"])
    else:
        lanes[ex].update(outcome=r["outcome"], model_actual=r["model_actual"], model_actual_tier=r.get("model_actual_tier"), grader_role=r.get("grader_role"), landed_at=r["recorded_at"])
        for n, h in (r["outputs"] or {}).items():
            h = h if isinstance(h, str) else h.get("sha256")
            keep(Path(r["out_dir"]) / n, "%s/%s" % (ex.replace("#", "_"), n.replace("\\", "/")), dict(m, kind="receipted output", file=n), h)
        # the lane's own scripts and results, outside its mirrors and generated test data
        o = Path(r["out_dir"])
        for p in sorted(o.rglob("*")) if o.is_dir() else []:
            d = p.relative_to(o).parts
            if not p.is_file() or p.suffix not in (".py", ".json", ".jsonl", ".md", ".txt", ".raw") or p.stat().st_size > 700_000: continue
            if any(x in ("mirror", "mirror_f", "M8", "M8_fable", "sp_durable", "fixtures", "tmp", "broken", "__pycache__", "build") or
                   re.match(r"(harness_run|stage|run)\d*$", x) for x in d[:-1]): continue
            if "/".join(d) in {x.replace("\\", "/") for x in (r["outputs"] or {})}: continue
            if raw_sha(lf(p.read_bytes())) in have: continue
            keep(p, "%s/%s" % (ex.replace("#", "_"), "/".join(d)), dict(m, kind="lane script or result"))
SKIP = re.compile(r"(cs[_.]|evid_|temp_only|lean_main|OW-48|guard_|inst_|tk_|fix_collect|collect_|phase0_records|launch_message_|rc_shape|cat_)")
for p in sorted(SCR.iterdir()):
    if p.is_file() and p.suffix in (".py", ".json", ".txt", ".diff") and not SKIP.match(p.name) and p.stat().st_size <= 700_000:
        keep(p, "orchestrator/" + p.name, {"kind": "orchestrator check, script or landing row", "lane": "orchestrator"})
for d in ("probes_iso", "mask_fix", "orch_t3", "v1_verify"):
    for p in sorted((SCR / d).glob("*")):
        if p.is_file() and p.suffix in (".py", ".json", ".txt") and p.stat().st_size <= 700_000: keep(p, "orchestrator/%s/%s" % (d, p.name), {"kind": "orchestrator check", "lane": "orchestrator"})
keep(SCR / "w0_proof/prove_w0.py", "orchestrator/prove_w0.py", {"kind": "orchestrator check", "lane": "orchestrator"})
MAIN = {x.rsplit("/", 1)[-1]: "%s at %s" % (x, sys.argv[5]) for x in sys.argv[6:]}
cited = sorted(set(re.findall(r"[A-Za-z_]\w*\.py\b", (ACTS / "freeze/CYCLE_STATE.md").read_text(encoding="utf-8"))))
inproj = collections.defaultdict(list)
for p in SP.rglob("*.py"): inproj[p.name].append(p.relative_to(SP).as_posix())
names = {Path(q).name: "Acts/" + q for q in staged}
cs = collections.Counter()
for n in cited:
    acts = [x for x in inproj[n] if x.startswith("Acts/")]
    same = next((have[raw_sha(lf(q.read_bytes()))] for q in sorted(SCR.glob("lane_*/" + n)) if raw_sha(lf(q.read_bytes())) in have), None)
    rest = sorted(inproj[n], key=lambda x: (not x.startswith("campaign/"), "mirror" in x, "phase0_records" in x, x))
    short = [x for k, v in inproj.items() if k.endswith(n) for x in v if x.startswith("Acts/")]
    st, path = (("IN_PROJECT", acts[0]) if acts else ("COPIED", names[n]) if n in names else ("IN_PROJECT", same) if same else
                ("ELSEWHERE", rest[0]) if rest else ("ON_MAIN", MAIN[n]) if n in MAIN else
                ("IN_PROJECT", short[0] + " (the log shortens this name)") if short else ("UNAVAILABLE", None))
    found = None if path else next((str(q) for q in SCR.rglob(n)), None)
    cs[st] += 1
    rows.append({"kind": "script the log cites", "script": n, "cited_by": "Acts/freeze/CYCLE_STATE.md", "status": st, "path": path, **({"found_in_scratch": found} if not path else {})})
head = {"schema": "m8_acts_phase0_records_manifest.v1", "book": "Acts", "why": "the decision trail (Lowell, 2026-12-14) needs every Phase 0 record in the project; temp has been wiped before",
        "status_words": {"COPIED": "copied here from scratch as the lane left it; CRLF line ends and a leading byte-order mark removed where bytes_changed is true; nothing rerun",
                         "IN_PROJECT": "already in the project, found by content", "ELSEWHERE": "a shared tool or another book's script", "ON_MAIN": "on the main branch", "EMPTY": "a zero-byte file, not copied"},
        "source_root": str(SCR), "not_copied": "project mirrors, generated test rows, deliberately broken copies and guard or install logs; the models' raw thinking was never recorded (UNAVAILABLE)",
        "word_evidence_reviews": "none exist yet: the original-language layer's blind checks have not run"}
rows = [head] + list(lanes.values()) + [{k: (v.replace(str(SCR) + "\\", "") if k == "source_path" else v) for k, v in r.items()} for r in rows]
(STAGE / "MANIFEST.v1.jsonl").write_bytes(("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n").encode("utf-8"))
staged[DEST + "/MANIFEST.v1.jsonl"] = raw_sha((STAGE / "MANIFEST.v1.jsonl").read_bytes())
PAIRS.write_bytes(("\n".join("%s=%s=%s" % ((STAGE / q[len(DEST) + 1:]).as_posix(), q, h) for q, h in sorted(staged.items())) + "\n").encode("utf-8"))
print(dict(count), "cited scripts", dict(cs), "staged", len(staged), "bytes", sum((STAGE / q[len(DEST) + 1:]).stat().st_size for q in staged))
for r in rows:
    if "status" in r and r["status"] in ("UNAVAILABLE", "SKIPPED") or (r.get("note") and "status" in r): print(r["status"], r.get("execution_id", ""), r["kind"], r.get("file") or r.get("script") or r.get("source_path"), r.get("note", r.get("why", "")), r.get("found_in_scratch") or "")
