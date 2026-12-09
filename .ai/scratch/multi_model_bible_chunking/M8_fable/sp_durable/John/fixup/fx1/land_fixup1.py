#!/usr/bin/env python3
"""John FIXUP-1 landing and apply (S1-ROUTING diff gate; S1-13 --book-index on the merged draft).
Ported 2026-11-16 from 1Cor/fixup/fx3/land_fixup3.py. The licence comes from fx1_licence.py (the same map the brief
printed); the triage baseline comes from refs_worklist_pinned_draft.v1.json (frozen by make_worklist.py).

land:  land_fixup1.py land --part W8 --rows-sha SHA --changes-sha SHA --tokens N --tool-uses N --duration-ms N
                           --row-out FILE [--note TEXT]
       Copies the part's deliverables to fixup/landed1/<part>_e1/ (create-only), diffs them against the pinned draft,
       refuses (records as a problem) every change outside the part's licensed (row, field) pairs or outside its kind,
       then runs the suite, ngram7, tiling, the CWO sweep and the part validator (--book-index on the merged copy) on a
       scratch copy, and writes a completion row to --row-out (scratch). A failing deliverable is still landed with each
       failure under orchestrator_verification.problems; the row is not appended here (append_review_landing_row.py).
apply: land_fixup1.py apply --parts W8,W4,... [--out-rows FILE]
       Applies the landed parts onto the pinned draft (part order), runs the same checks on a scratch copy, and writes
       the applied rows plus a manifest create-only (default fixup/draft_rows_fixup1_applied.jsonl).
"""
import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from collections import Counter
from pathlib import Path

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import fx1_licence as L  # noqa: E402
from make_worklist import triage  # noqa: E402

BK = L.BK
SP = BK.parent
SCR = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9"
           r"\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r")
LANDED = BK / "fixup/landed1"
APPLIED = BK / "fixup/draft_rows_fixup1_applied.jsonl"
RANGE = "John.1.1-John.21.25"
env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1", PYTHONIOENCODING="utf-8")
CWO_IDS = ("CWO-JOHN-01", "CWO-JOHN-02", "CWO-JOHN-03")


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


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


def baseline_hits():
    rep = json.loads(L.REPORT.read_text(encoding="utf-8"))
    return {(cid, h["row"][-6:], h["field"], h["text"]): h["disposition"] for cid, o in rep["orders"].items()
            for h in o["hits"]}


def checks(rows, work, parts):
    """Run every gate on a scratch copy of rows; return (results, problems) for the rows of `parts`."""
    os.makedirs(work, exist_ok=True)
    f = Path(work) / "rows_applied.jsonl"
    f.write_bytes(rows_bytes(rows))
    probs, out = [], {}
    run = lambda *x: subprocess.run([sys.executable, "-B", *x], capture_output=True, text=True,  # noqa: E731
                                    encoding="utf-8", env=env, cwd=str(work))
    rc, rep, per = triage(f)
    summ = rep["summary"]
    out["suite"] = {"rc": rc, "hard_status": summ.get("hard_status"), "dead_members": summ.get("dead_members"),
                    "triage_flags": summ.get("triage_flags"), "refs_mirror": summ["worklists"]["refs_mirror"]}
    if summ.get("hard_status") != "GREEN" or summ.get("dead_members"):
        probs.append("suite: %s" % out["suite"])
    base = json.loads(L.WORKLIST.read_text(encoding="utf-8"))["triage_baseline_per_row"]
    mine = lambda k: any(k.startswith(p + "-") for p in parts)  # noqa: E731
    rise, left = [], []
    for row in sorted(set(base) | set(per)):
        b, n = base.get(row, {}), per.get(row, {})
        for k in set(b) | set(n):
            if n.get(k, 0) > b.get(k, 0):
                rise.append([row, k, b.get(k, 0), n.get(k, 0)])
        if not mine(row):
            continue
        if row.startswith("W8-") and n.get("register:mark_as_agent", 0):
            left.append([row, "register:mark_as_agent", n["register:mark_as_agent"]])
        if row[:2] in ("W5", "W6") and n.get("refs_mirror", 0):
            left.append([row, "refs_mirror", n["refs_mirror"]])
    out["triage_rise"], out["targeted_left"] = rise, left
    if rise:
        probs.append("triage counters above the pinned baseline: %s" % rise)
    if left:
        probs.append("ordered counters not cleared on this part: %s" % left)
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
    bh = baseline_hits()
    bad, kept = [], 0
    for cid in CWO_IDS:
        for h in c.get(cid) or []:
            row = str(h.get("row", ""))[-6:]
            if not mine(row):
                continue
            d = bh.get((cid, row, h.get("field"), h.get("text")))
            if d in (None, "row_defect"):
                bad.append([cid, row, h.get("field"), d or "new", h.get("text", "")[:120]])
            else:
                kept += 1
    out["sweep"] = {"open_on_parts": bad, "recorded_not_defect_kept": kept,
                    "totals": {cid: len(c.get(cid) or []) for cid in CWO_IDS}}
    if bad:
        probs.append("CWO hits open on this part (row_defect or new): %s" % bad)
    pv = {}
    for p in parts:
        sl = Path(work) / ("slice_%s.jsonl" % p)
        sl.write_bytes(rows_bytes([r for r in rows if r6(r).startswith(p + "-")]))
        v = run(str(BK / "writer_lanes/_validate_writer_part_john.py"), str(sl), "--part", p, "--book-index", str(f))
        pv[p] = {"rc": v.returncode, "tail": v.stdout.strip()[-200:]}
        if v.returncode != 0:
            probs.append("part validator %s: %s" % (p, pv[p]))
    out["part_validator"] = pv
    out["rows_applied_sha256"] = sha(f)
    return out, probs


def land(a):
    part = a.part
    ex = a.execution
    src = SCR / "john_fx1" / (part if ex == 1 else "%s_e%d" % (part, ex))
    rows_f, chg_f = "fixup1_%s_rows.jsonl" % part, "fixup1_%s_changes.json" % part
    dest = LANDED / ("%s_e%d" % (part, ex))
    problems = []
    for name, want in ((rows_f, a.rows_sha), (chg_f, a.changes_sha)):
        got = sha(src / name)
        if got != want:
            problems.append("%s is at %s, the final message says %s" % (name, got[:12], want[:12]))
        put(dest / name, (src / name).read_bytes())
    base = pinned()
    byid = {r["decision_id"]: r for r in base}
    new = load(dest / rows_f)
    order = [r["decision_id"] for r in base if r6(r).startswith(part + "-")]
    ids = [r.get("decision_id") for r in new]
    if not new:
        problems.append("no rows")
    if len(set(ids)) != len(ids) or [i for i in order if i in ids] != ids:
        problems.append("row ids are not unique, not this part's, or not in the pinned order: %s" % ids)
    chg = json.loads((dest / chg_f).read_text(encoding="utf-8"))
    if chg.get("attempt_id") != "john_fixup1_%s_a1" % part or chg.get("rows_file_sha256") != L.PINNED_SHA:
        problems.append("changes header: attempt %s, rows_file_sha256 %s" % (chg.get("attempt_id"),
                                                                            str(chg.get("rows_file_sha256"))[:12]))
    logged = {(c.get("row"), str(c.get("field")).split("[")[0]) for c in chg.get("changes", [])}
    lic = L.part_licence(part)
    diff, kinds = [], Counter()
    for r in new:
        old = byid.get(r.get("decision_id"))
        if old is None:
            continue
        if set(r) != set(old):
            problems.append("%s: field set differs: %s" % (r["decision_id"], sorted(set(r) ^ set(old))))
        for k in old:
            if k not in r or r[k] == old[k]:
                continue
            key = (r6(r), k)
            diff.append(key)
            e = lic.get(key)
            if e is None:
                problems.append("%s.%s changed outside the licence (S1-ROUTING)" % key)
                continue
            kinds[e["kind"]] += 1
            why = L.check(e["kind"], old[k], r[k], L.SPANS.get(key))
            if why:
                problems.append("%s.%s (%s): %s" % (key[0], key[1], e["kind"], why))
            if key not in logged:
                problems.append("%s.%s changed but is not in the change log" % key)
    if part == "W4":
        mc = chg.get("measured_counts") or {}
        if sorted(mc) != ["W4-%03d" % i for i in range(1, 20)]:
            problems.append("W4 measured_counts must name W4-001..W4-019 (S1-07): %s" % sorted(mc))
    res, probs = checks(merged(base, new), SCR / "m8recon/fx1land" / (part if ex == 1 else "%s_e%d" % (part, ex)),
                        [part])
    problems += probs
    eid = "john_fixup1_%s_a1#e%d" % (part, ex)
    row = {"schema": "m8_attempt_receipt.v1", "record_kind": "completion", "attempt_id": "john_fixup1_%s_a1" % part,
           "amends_execution_id": eid, "book": "John", "parent_agent_id": "orchestrator",
           "outcome": "LANDED" if not problems else "LANDED_WITH_PROBLEMS", "model_actual": "claude-opus-5-5",
           "tokens_notification": a.tokens,
           "tokens_spend": {"subagent_tokens": a.tokens, "tool_uses": a.tool_uses, "duration_ms": a.duration_ms},
           "outputs": [{"path": rel(dest / x), "sha256": sha(dest / x)} for x in (rows_f, chg_f)],
           "lander_checks": {"part": part, "execution": eid, "lander": rel(Path(__file__)),
                             "lander_sha256": sha(Path(__file__)), "licence_sha256": sha(HERE / "fx1_licence.py"),
                             "rows_changed": len(new), "fields_changed": len(diff), "by_kind": dict(kinds),
                             "change_log_entries": len(chg.get("changes", [])), "blocked": chg.get("blocked", [])},
           "orchestrator_verification": {"problems": problems, "applied_copy": res}, "note": a.note or ""}
    Path(a.row_out).write_text(json.dumps(row, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"part": part, "outcome": row["outcome"], "rows": len(new), "fields": len(diff),
                      "by_kind": dict(kinds), "blocked": len(chg.get("blocked", [])), "problems": problems,
                      "res": res}, ensure_ascii=False)[:3000])


def apply_(a):
    base = pinned()
    parts = a.parts.split(",")
    new, srcs = [], {}
    for spec in parts:
        m = re.fullmatch(r"(W[2-8])(?::e([1-9]))?", spec)
        if not m or m.group(1) not in L.PARTS:
            raise SystemExit("REFUSED: bad part spec %s" % spec)
        p, ex = m.group(1), int(m.group(2) or 1)
        f = LANDED / ("%s_e%d" % (p, ex)) / ("fixup1_%s_rows.jsonl" % p)
        rr = load(f)
        new += rr
        srcs[p] = {"execution": "john_fixup1_%s_a1#e%d" % (p, ex), "rows": rel(f), "sha256": sha(f), "changed": len(rr)}
    rows = merged(base, new)
    if len(rows) != len(base) or len({r["decision_id"] for r in new}) != len(new):
        raise SystemExit("REFUSED: row count or a row claimed by two parts")
    res, probs = checks(rows, SCR / "m8recon/fx1apply", [s.split(":")[0] for s in parts])
    out = Path(a.out_rows) if a.out_rows else APPLIED
    if probs:
        print(json.dumps({"problems": probs, "res": res}, ensure_ascii=False)[:3000])
        raise SystemExit("REFUSED: the applied draft fails a gate; nothing written")
    b = rows_bytes(rows)
    put(out, b)
    man = {"schema": "m8_rows_manifest.v1", "book": "John", "stage": "fixup1_applied",
           "source_rows": {"path": rel(L.PINNED), "sha256": L.PINNED_SHA}, "parts": srcs,
           "applied": {"path": rel(out), "sha256": sha(out)}, "grader_fallback": "claude-opus-5-5 (OW-25)",
           "checks_on_scratch_copy": res}
    put(out.with_name(out.name.replace(".jsonl", ".manifest.json")),
        (json.dumps(man, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
    print(json.dumps({"applied": rel(out), "sha256": sha(out), "parts": list(srcs), "res": res}, ensure_ascii=False)[:2500])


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
