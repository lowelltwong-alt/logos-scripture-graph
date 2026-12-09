#!/usr/bin/env python3
"""John FIXUP-3 landing and apply (r3 gate.s2_conditions; TF-8).
Ported 2026-11-17 from fx2/land_fixup2.py (TF-8). The licence comes from fx3_licence.py (the same map the brief
prints); the triage baseline and the classified sweep hits come from triage_baseline_fixup2_applied.v1.json
(make_baseline3.py: 01-06 and cor dispositions from the post-FIXUP-2 report, 07 and 08 from the TF-7 coverage
report v2).

land:  land_fixup3.py land --part W6 --rows-sha SHA --changes-sha SHA --tokens N --tool-uses N --duration-ms N
                           --row-out FILE [--note TEXT] [--execution N]
       Copies the part's deliverables to fixup/landed3/<part>_e<n>/ (create-only), diffs them against the pinned rows,
       records as a problem every change outside the part's licensed (row, field) pairs or outside its kind, every
       changed field whose Greek runs differ in content or order, and every changes.json entry whose
       field_sha256_before / field_sha256_after do not equal the digests the lander computes from the bytes. Writes
       its own field-digest table (every field of every row the part delivered, before and after) beside the deliverables,
       the proof that the bytes outside the spans are unchanged (s2_conditions: "proven by the TF-8 field digests").
       Then runs the suite, ngram7, tiling, the CWO sweep and the part validator (--book-index on the merged copy) on
       a scratch copy and writes a completion row to --row-out.
apply: land_fixup3.py apply --parts W2,W4:e2,... [--out-rows FILE]
       Applies the six landed parts onto the pinned rows, re-verifies each part's diff and field digests against its
       landed changes.json, runs the same checks with the part validator for ALL nine parts, and writes the applied
       rows plus a manifest create-only (default fixup/draft_rows_fixup3_applied.jsonl). The manifest and the printed
       result carry both the source_rows and the applied sha256 (S3-11).
field_digest(v) = sha256 of json.dumps(v, ensure_ascii=False) in UTF-8 (fx3_licence.field_digest).
Sweep rule: a hit on a part's rows is kept only if the frozen baseline classified that exact hit not_defect / kept /
not_defect_recorded / kept_context_moved. A kept hit whose context window moved because nearby licensed text changed
is still kept when its (order, row, field, match) has only non-defect baseline hits and the count did not rise. Every
CWO-JOHN-07 and -08 row_defect hit of the baseline is therefore open until it is cured. Any CWO-JOHN-05cor hit on a
part in scope is open (TF-6 scope test first).
S3-07 (W2 tag-only pass): changes.json lists s3_07_tagged_sentences and s3_07_noops ({row, field, sentence}); each
sentence must stand verbatim in the new field, each tagged one must carry a tier tag, and every S3-07 pair must be
covered by at least one entry. In tags and spans_tags fields MEASURED may not rise (S3-07: "MEASURED is added
nowhere").
"""
import argparse
import hashlib
import json
import os
import re
import sys
from collections import Counter
from pathlib import Path

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import fx3_licence as L  # noqa: E402
from make_baseline3 import triage, hit_key, BASELINE  # noqa: E402

BK = L.BK
SP = BK.parent
SCR = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9"
           r"\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r")
LANDED = BK / "fixup/landed3"
APPLIED = BK / "fixup/draft_rows_fixup3_applied.jsonl"
RANGE = "John.1.1-John.21.25"
env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1", PYTHONIOENCODING="utf-8")
GREEK = re.compile(r"[\u0370-\u03FF\u1F00-\u1FFF]+")
KEPT = ("not_defect", "kept", "not_defect_recorded", "kept_context_moved")
MAINTAINER_NOTICE = ("CTL-03 maintainer notice: cor_control keys are Corinthians control formulae carried in the John "
                     "device inventory's formula pool. They never go into a John row (no field, no signal element). "
                     "The inventory marking and a writer-validator refusal are OWED for the next wave.")


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def shab(b):
    return hashlib.sha256(b).hexdigest()


def rel(p):
    return "sp_durable/" + Path(p).relative_to(SP).as_posix()


def load(p):
    return [json.loads(x) for x in Path(p).read_text(encoding="utf-8").splitlines() if x.strip()]


def r6(r):
    return r["decision_id"][-6:]


def pinned():
    if sha(L.PINNED) != L.PINNED_SHA:
        raise SystemExit("REFUSED: the pinned rows moved")
    return load(L.PINNED)


def merged(base, new):
    by = {r["decision_id"]: r for r in new}
    return [by.get(r["decision_id"], r) for r in base]


def rows_bytes(rows):
    return "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows).encode("utf-8")


def guard(p):
    import subprocess
    g = subprocess.run([sys.executable, "-B", str(SP / "campaign/_inflight_pin_guard.py"), "--book", "John", "--target",
                        Path(p).resolve().relative_to(SP).as_posix()], capture_output=True, text=True,
                       encoding="utf-8", cwd=str(SP), env=env)
    if '"verdict": "CLEAR"' not in g.stdout:
        raise SystemExit("REFUSED by pin guard on %s: %s" % (p, g.stdout[-300:]))


def put(p, b):
    """Create-only write under SP behind the pin guard; equal bytes are a no-op."""
    p = Path(p)
    if b"\r" in b:
        raise SystemExit("REFUSED: CR in %s" % p.name)
    q = p
    while not q.exists():
        q = q.parent
    guard(q)
    if p.exists():
        if p.read_bytes() != b:
            raise SystemExit("REFUSED: %s exists with different bytes" % p)
        return
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_name(p.name + ".tmp")
    tmp.write_bytes(b)
    os.replace(tmp, p)


def frozen():
    b = json.loads(BASELINE.read_text(encoding="utf-8"))
    if b["rows_file"]["sha256"] != L.PINNED_SHA:
        raise SystemExit("REFUSED: the frozen baseline is not of the pinned rows")
    return b


def greek(v):
    """Greek runs in order (s2_conditions: Greek bytes and run order unchanged)."""
    return GREEK.findall(json.dumps(v, ensure_ascii=False))


def sweep_verdict(c, mine, base_hits):
    """Classify the current sweep hits against the frozen baseline: (open, kept, kept_context_moved)."""
    exact = {json.dumps(h[:5], ensure_ascii=False): h[5] for h in base_hits}
    by_m = {}
    for h in base_hits:
        by_m.setdefault(json.dumps(h[:4], ensure_ascii=False), []).append(h[5])
    cur_m = Counter()
    bad, kept, moved = [], 0, []
    for cid, hs in c.items():
        if not (cid.startswith("CWO-JOHN-") and isinstance(hs, list)):
            continue
        for h in hs:
            k = hit_key(cid, h)
            if not mine(k[1]):
                continue
            if cid == "CWO-JOHN-05cor":
                bad.append(k[:4] + ["cor (CTL-03: 0 in any field)", str(k[4])[:120]])
                continue
            d = exact.get(json.dumps(k, ensure_ascii=False))
            if d in KEPT:
                kept += 1
                continue
            if d is None:
                mk = json.dumps(k[:4], ensure_ascii=False)
                bd = by_m.get(mk, [])
                cur_m[mk] += 1
                if bd and all(x in KEPT for x in bd) and cur_m[mk] <= len(bd):
                    moved.append(k[:4])
                    continue
            bad.append(k[:4] + [d or "new", str(k[4])[:120]])
    return bad, kept, moved


def checks(rows, work, parts, validate_parts):
    """Run every gate on a scratch copy of rows; return (results, problems)."""
    import subprocess
    os.makedirs(work, exist_ok=True)
    f = Path(work) / "rows_applied.jsonl"
    f.write_bytes(rows_bytes(rows))
    probs, out = [], {}
    run = lambda *x: subprocess.run([sys.executable, "-B", *x], capture_output=True, text=True,  # noqa: E731
                                    encoding="utf-8", env=env, cwd=str(work))
    fb = frozen()
    rc, rep, per = triage(f)
    summ = rep["summary"]
    out["suite"] = {"rc": rc, "hard_status": summ.get("hard_status"), "dead_members": summ.get("dead_members"),
                    "triage_flags": summ.get("triage_flags"), "refs_mirror": summ["worklists"]["refs_mirror"]}
    if summ.get("hard_status") != "GREEN" or summ.get("dead_members"):
        probs.append("suite: %s" % out["suite"])
    rt = rep.get("role_tokens") or {}
    rts = rt.get("status") if isinstance(rt, dict) else None
    out["suite"]["role_tokens_status"] = rts
    if rts != "GREEN":
        probs.append("role_tokens: %s" % rts)
    base = fb["triage_baseline_per_row"]
    rise = []
    for row in sorted(set(base) | set(per)):
        b, n = base.get(row, {}), per.get(row, {})
        for k in set(b) | set(n):
            if n.get(k, 0) > b.get(k, 0):
                rise.append([row, k, b.get(k, 0), n.get(k, 0)])
    out["triage_rise"] = rise
    if rise:
        probs.append("triage counters above the pinned baseline: %s" % rise)
    n = run(str(BK / "tools/ngram7.py"), str(f), "--gate", "10", "--full-ids")
    try:
        jn = json.loads(n.stdout[n.stdout.index("{"):])
    except ValueError:
        jn = {}
    out["ngram7"] = {"rc": n.returncode, "status": jn.get("status"), "offending": jn.get("offending_7grams")}
    if jn.get("status") != "GREEN":
        probs.append("ngram7: %s" % out["ngram7"])
    t = run(str(BK / "tools/check_tiling.py"), str(f), "--range", RANGE)
    out["tiling"] = {"rc": t.returncode, "tail": t.stdout.strip()[-160:]}
    if t.returncode != 0:
        probs.append("tiling: %s" % out["tiling"])
    w = run(str(BK / "review/cwo_sweep_john.py"), str(f))
    try:
        c = json.loads(w.stdout[w.stdout.index("{"):])
    except ValueError:
        c = {}
    if not c:
        probs.append("sweep printed no JSON (rc %s): %s" % (w.returncode, w.stderr[-300:]))
    mine = lambda k: any(k.startswith(p + "-") for p in parts)  # noqa: E731
    bad, kept, moved = sweep_verdict(c, mine, fb["sweep"]["hits"])
    out["sweep"] = {"open_on_parts": bad, "recorded_not_defect_kept": kept, "kept_context_moved": moved,
                    "totals": {k: len(v) for k, v in c.items() if k.startswith("CWO-JOHN-") and isinstance(v, list)}}
    if bad:
        probs.append("CWO hits open (row_defect, new or cor): %s" % bad)
    pv = {}
    for p in validate_parts:
        sl = Path(work) / ("slice_%s.jsonl" % p)
        sl.write_bytes(rows_bytes([r for r in rows if r6(r).startswith(p + "-")]))
        v = run(str(BK / "writer_lanes/_validate_writer_part_john.py"), str(sl), "--part", p, "--book-index", str(f))
        vo = Path(work) / ("validator_%s.out" % p)
        vo.write_bytes(v.stdout.replace("\r", "").encode("utf-8"))
        pv[p] = {"rc": v.returncode, "slice_sha256": sha(sl), "stdout_sha256": sha(vo), "tail": v.stdout.strip()[-200:]}
        if v.returncode != 0:
            probs.append("part validator %s: %s" % (p, pv[p]))
    out["part_validator"] = pv
    out["rows_applied_sha256"] = sha(f)
    return out, probs


def diff_part(part, base, new, chg, problems, table=None):
    byid = {r["decision_id"]: r for r in base}
    logged = {(c.get("row"), str(c.get("field")).split("[")[0]) for c in chg.get("changes", [])}
    dig = {}
    for c in chg.get("changes", []):
        dig.setdefault((c.get("row"), c.get("field")), []).append(c)
    lic = L.part_licence(part)
    diff, kinds = [], Counter()
    for r in new:
        old = byid.get(r.get("decision_id"))
        if old is None:
            continue
        if set(r) != set(old):
            problems.append("%s: field set differs: %s" % (r["decision_id"], sorted(set(r) ^ set(old))))
        if table is not None:
            table[r6(r)] = {k: [L.field_digest(old[k]), L.field_digest(r.get(k))] for k in old}
        for k in old:
            if k not in r or r[k] == old[k]:
                continue
            key = (r6(r), k)
            diff.append(key)
            if greek(old[k]) != greek(r[k]):
                problems.append("%s.%s: Greek runs changed (gate d)" % key)
            e = lic.get(key)
            if e is None:
                problems.append("%s.%s changed outside the licence (s2_conditions a)" % key)
                continue
            kinds[e["kind"]] += 1
            ds = dig.get(key, [])
            want = [L.field_digest(old[k]), L.field_digest(r[k])]
            if len(ds) != 1 or [ds[0].get("field_sha256_before"), ds[0].get("field_sha256_after")] != want:
                problems.append("%s.%s: changes.json field digests %s do not match the bytes %s (TF-8)"
                                % (key[0], key[1], [[d.get("field_sha256_before", "")[:12], d.get("field_sha256_after", "")[:12]] for d in ds], [w[:12] for w in want]))
            if e["kind"] in ("tags", "spans_tags") and str(r[k]).count("MEASURED") > str(old[k]).count("MEASURED"):
                problems.append("%s.%s: MEASURED added (S3-07)" % key)
            why = L.check(e["kind"], old[k], r[k], L.SPANS.get(key), e)
            if why:
                problems.append("%s.%s (%s): %s" % (key[0], key[1], e["kind"], why))
            if key not in logged:
                problems.append("%s.%s changed but is not in the change log" % key)
    stale = sorted("%s.%s" % k for k in dig if (k[0], str(k[1]).split("[")[0]) not in set(diff))
    if stale:
        problems.append("change log entries for fields that did not change: %s" % stale)
    return diff, kinds


def s307(chg, base, new):
    """S3-07 record check for W2: the problems found in changes.json's tagged and no-op lists."""
    problems = []
    newby = {r6(r): r for r in new}
    oldby = {r6(r): r for r in base}
    ts, no = chg.get("s3_07_tagged_sentences"), chg.get("s3_07_noops")
    if not isinstance(ts, list) or not isinstance(no, list):
        problems.append("W2 changes.json must list s3_07_tagged_sentences and s3_07_noops (S3-07)")
    else:
        cover = set()
        for kind, lst in (("tagged", ts), ("noop", no)):
            for x in lst:
                k = (x.get("row") if isinstance(x, dict) else None, x.get("field") if isinstance(x, dict) else None)
                s = str(x.get("sentence") or "") if isinstance(x, dict) else ""
                fld = str((newby.get(k[0]) or oldby.get(k[0]) or {}).get(k[1]) or "")
                if k not in L.TAG_ONLY or not s or s not in fld:
                    problems.append("S3-07 %s sentence not found verbatim in a named field: %s" % (kind, str(x)[:160]))
                    continue
                if kind == "tagged" and not L.TAG_GROUP.search(s):
                    problems.append("S3-07 tagged sentence carries no tier tag: %s" % s[:120])
                cover.add(k)
        miss = sorted("%s.%s" % k for k in L.TAG_ONLY if k not in cover)
        if miss:
            problems.append("S3-07 fields with no tagged or no-op record: %s" % miss)
    return problems


def land(a):
    part, ex = a.part, a.execution
    src = SCR / "john_fx3" / (part if ex == 1 else "%s_e%d" % (part, ex))
    rows_f, chg_f = "fixup3_%s_rows.jsonl" % part, "fixup3_%s_changes.json" % part
    tab_f = "fixup3_%s_field_digests.lander.json" % part
    dest = LANDED / ("%s_e%d" % (part, ex))
    problems = []
    for name, want in ((rows_f, a.rows_sha), (chg_f, a.changes_sha)):
        got = sha(src / name)
        if got != want:
            problems.append("%s is at %s, the final message says %s" % (name, got[:12], want[:12]))
        put(dest / name, (src / name).read_bytes())
    base = pinned()
    new = load(dest / rows_f)
    order = [r["decision_id"] for r in base if r6(r).startswith(part + "-")]
    ids = [r.get("decision_id") for r in new]
    if not new:
        problems.append("no rows")
    if len(set(ids)) != len(ids) or [i for i in order if i in ids] != ids:
        problems.append("row ids are not unique, not this part's, or not in the pinned order: %s" % ids)
    chg = json.loads((dest / chg_f).read_text(encoding="utf-8"))
    if chg.get("attempt_id") != "john_fixup3_%s_a1" % part or chg.get("rows_file_sha256") != L.PINNED_SHA \
            or chg.get("input_rows_sha256", L.PINNED_SHA) != L.PINNED_SHA:
        problems.append("changes header: attempt %s, rows_file_sha256 %s, input_rows_sha256 %s"
                        % (chg.get("attempt_id"), str(chg.get("rows_file_sha256"))[:12],
                           str(chg.get("input_rows_sha256"))[:12]))
    table = {}
    diff, kinds = diff_part(part, base, new, chg, problems, table)
    tab = {"schema": "m8_john_fixup3_field_digests.v1", "part": part, "digest": "sha256 of json.dumps(v, ensure_ascii=False) in UTF-8",
           "source_rows_sha256": L.PINNED_SHA, "rows_sha256": sha(dest / rows_f),
           "changed": sorted("%s.%s" % k for k in diff), "fields": table}
    put(dest / tab_f, (json.dumps(tab, ensure_ascii=False, indent=0, sort_keys=True) + "\n").encode("utf-8"))
    moved = sorted("%s.%s" % (rw, f) for rw, fs in table.items() for f, (b0, b1) in fs.items()
                   if b0 != b1 and (rw, f) not in set(diff))
    if moved:
        problems.append("field digests moved outside the diff: %s" % moved)
    lic = L.part_licence(part)
    blocked = {(b.get("row"), str(b.get("field")).split("[")[0]) for b in chg.get("blocked", []) if isinstance(b, dict)}
    untouched = sorted("%s.%s" % k for k in lic
                       if k not in diff and k not in blocked and lic[k]["kind"] not in ("tags", "spans_tags"))
    if untouched:
        problems.append("licensed defect pairs left unchanged: %s" % untouched)
    if part == "W2":
        problems += s307(chg, base, new)
    res, probs = checks(merged(base, new), SCR / "m8recon/fx3land" / (part if ex == 1 else "%s_e%d" % (part, ex)),
                        [part], [part])
    problems += probs
    eid = "john_fixup3_%s_a1#e%d" % (part, ex)
    row = {"schema": "m8_attempt_receipt.v1", "record_kind": "completion", "attempt_id": "john_fixup3_%s_a1" % part,
           "amends_execution_id": eid, "book": "John", "parent_agent_id": "orchestrator",
           "outcome": "LANDED" if not problems else "LANDED_WITH_PROBLEMS", "model_actual": "claude-opus-5-5",
           "tokens_notification": a.tokens,
           "tokens_spend": {"subagent_tokens": a.tokens, "tool_uses": a.tool_uses, "duration_ms": a.duration_ms},
           "outputs": [{"path": rel(dest / x), "sha256": sha(dest / x)} for x in (rows_f, chg_f, tab_f)],
           "lander_checks": {"part": part, "execution": eid, "lander": rel(Path(__file__)),
                             "lander_sha256": sha(Path(__file__)), "licence_sha256": sha(HERE / "fx3_licence.py"),
                             "baseline_sha256": sha(BASELINE), "rows_changed": len(new), "fields_changed": len(diff),
                             "by_kind": dict(kinds), "licensed_pairs": len(lic),
                             "change_log_entries": len(chg.get("changes", [])), "blocked": chg.get("blocked", []),
                             "field_digest_table": {"path": rel(dest / tab_f), "sha256": sha(dest / tab_f)},
                             "source_rows_sha256": L.PINNED_SHA},
           "orchestrator_verification": {"problems": problems, "applied_copy": res}, "note": a.note or ""}
    Path(a.row_out).write_text(json.dumps(row, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"part": part, "outcome": row["outcome"], "rows": len(new), "fields": len(diff),
                      "by_kind": dict(kinds), "blocked": len(chg.get("blocked", [])), "problems": problems,
                      "res": res}, ensure_ascii=False)[:3000])


def apply_(a):
    base = pinned()
    parts = a.parts.split(",")
    new, srcs, chgs = [], {}, {}
    for spec in parts:
        m = re.fullmatch(r"(W[1-9])(?::e([1-9]))?", spec)
        if not m or m.group(1) not in L.PARTS:
            raise SystemExit("REFUSED: bad part spec %s" % spec)
        p, ex = m.group(1), int(m.group(2) or 1)
        f = LANDED / ("%s_e%d" % (p, ex)) / ("fixup3_%s_rows.jsonl" % p)
        cf = LANDED / ("%s_e%d" % (p, ex)) / ("fixup3_%s_changes.json" % p)
        rr = load(f)
        new += rr
        chgs[p] = json.loads(cf.read_text(encoding="utf-8"))
        srcs[p] = {"execution": "john_fixup3_%s_a1#e%d" % (p, ex), "rows": rel(f), "sha256": sha(f), "changed": len(rr),
                   "changes": rel(cf), "changes_sha256": sha(cf)}
    if sorted(srcs) != sorted(L.PARTS):
        raise SystemExit("REFUSED: apply needs every FIXUP-3 part %s, got %s" % (L.PARTS, sorted(srcs)))
    rows = merged(base, new)
    if len(rows) != len(base) or len({r["decision_id"] for r in new}) != len(new):
        raise SystemExit("REFUSED: row count or a row claimed by two parts")
    probs = []
    diff_all = {}
    for p in L.PARTS:
        dl, kinds = diff_part(p, base, [r for r in new if r6(r).startswith(p + "-")], chgs[p], probs)
        diff_all[p] = {"fields_changed": len(dl), "by_kind": dict(kinds)}
    res, p2 = checks(rows, SCR / "m8recon/fx3apply", list(L.ALL_PARTS), list(L.ALL_PARTS))
    probs += p2
    out = Path(a.out_rows) if a.out_rows else APPLIED
    if probs:
        print(json.dumps({"problems": probs, "res": res}, ensure_ascii=False)[:3000])
        raise SystemExit("REFUSED: the applied draft fails a gate; nothing written")
    put(out, rows_bytes(rows))
    man = {"schema": "m8_rows_manifest.v1", "book": "John", "stage": "fixup3_applied",
           "source_rows": {"path": rel(L.PINNED), "sha256": L.PINNED_SHA}, "parts": srcs,
           "unchanged_parts": [p for p in L.ALL_PARTS if p not in L.PARTS],
           "diff_by_part": diff_all, "applied": {"path": rel(out), "sha256": sha(out)},
           "validator_runs_all_parts": res["part_validator"], "baseline_sha256": sha(BASELINE),
           "maintainer_notice": MAINTAINER_NOTICE, "grader_fallback": "claude-opus-5-5 (OW-25)",
           "checks_on_scratch_copy": res}
    put(out.with_name(out.name.replace(".jsonl", ".manifest.json")),
        (json.dumps(man, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
    print(json.dumps({"source_rows": {"path": rel(L.PINNED), "sha256": L.PINNED_SHA},
                      "applied": {"path": rel(out), "sha256": sha(out)}, "parts": list(srcs), "res": res},
                     ensure_ascii=False)[:2500])


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    l_ = sub.add_parser("land")
    l_.add_argument("--part", required=True, choices=L.PARTS)
    l_.add_argument("--rows-sha", required=True)
    l_.add_argument("--changes-sha", required=True)
    l_.add_argument("--tokens", type=int, required=True)
    l_.add_argument("--tool-uses", type=int, required=True)
    l_.add_argument("--duration-ms", type=int, required=True)
    l_.add_argument("--row-out", required=True)
    l_.add_argument("--note")
    l_.add_argument("--execution", type=int, default=1)
    m_ = sub.add_parser("apply")
    m_.add_argument("--parts", required=True)
    m_.add_argument("--out-rows")
    a = ap.parse_args()
    land(a) if a.cmd == "land" else apply_(a)
