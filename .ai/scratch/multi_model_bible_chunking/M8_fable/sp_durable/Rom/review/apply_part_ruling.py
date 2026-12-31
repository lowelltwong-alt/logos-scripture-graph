#!/usr/bin/env python3
"""Apply one Romans BOSS ruling (lane PB, or PB2 on a part's FIXUP rows) to the part's rows.

S1 (2026-12-09, attempt rom_review_tooling_s1_a1#e1, claude-opus-5-5, grader_fallback (OW-25)) adds SUPPLEMENTS, the
step between a part ruling and the validator. A supplement is Rom/review/landed/supplement_<LANE>_<P>_<k>.json (LANE the
ruling it follows, PB or PB2; k = 1, 2, 3 with no gap), schema rom_ruling_supplement.v1, kind boss_amendment or
orchestrator_sweep (check_supplement() states the keys). After the ruling's result stands at its expected digest (an
ACCEPT ruling's result is the base), each installed supplement is applied in order by the SAME apply() rules; its
base_rows_sha256 must equal the digest before it and expected_rows_sha256_after the digest after it; each must be the
installed copy with an install row at its digest in the review receipts. Supplements are found by opening the exact
names for k = 1, 2, ... until one is absent (and k+1 once more, so a gap is seen); no listing, no glob. An install row
for a supplement whose file is absent, a file with no install row at its digest, and a gap are REFUSED. The validator
runs once, on the final bytes. With no supplement file and no supplement install row for the part, every output and
refusal is byte-for-byte what it was. --digest-only takes --supplement FILE (repeatable, in order): draft supplements are
applied after the ruling and each stage's digest is printed; nothing is written and no install is needed.
install_supplement.py and make_class_sweeps.py import apply(), check_supplement() and chain_rows() from this file.

Ported 2026-12-09 by lane rom_review_tooling_r0_a1 (claude-opus-5-5, grader_fallback (OW-25)) from
SP/Rev/review/apply_part_ruling.py (sha256 57105b4f03ce...). The rules are Revelation's; what changed: the base rows are
the part's writer rows Rom/writer/<P>_rows.jsonl for PB and its installed FIXUP rows Rom/review/landed/<P>_rows_fx1.jsonl
for PB2; parts are W1-W9; the review receipts are SP/Rom/rom_review_attempt_receipts.jsonl; the validator is
Rom/writer_lanes/_validate_writer_part_rom.py, run with --part <P> --attempt rom_writer_<P>_a1, so a correction cannot
silently change the writer attempt a row records. The ruling's rows_file.sha256 must equal the base's digest. By verdict:
  - FIXUP: REFUSED, writing nothing (the part goes to its one writer re-execution, OW-40);
  - ACCEPT: no correction and no order, expected_rows_sha256_after equal to the base digest; the result is the base,
    byte for byte;
  - ACCEPT_WITH_CORRECTIONS: corrections_in_order applied in order, each to the result of the ones before: its row_id
    must name exactly one row, and its `old` must occur exactly once in that row's current value of `field` (a string
    field) or equal the whole current JSON value (any other field); a `span` correction is REFUSED (a seam moves only
    by a FIXUP order); anything else is REFUSED with the count. A corrected row's line becomes
    json.dumps(row, ensure_ascii=False); every other line keeps its bytes. The result's sha256 must equal
    expected_rows_sha256_after, or it is REFUSED.
Then, unless --digest-only: the ruling file must be the installed copy (Rom/review/landed/ruling_<LANE>_<P>.json, with
an install row at its digest in the review receipts); the target Rom/review/accepted/<P>_rows.jsonl is create-only (an
existing target with the same bytes is a no-op, with other bytes REFUSED); the pin guard must be CLEAR on it; the result
is written create-only to <P>_rows.pending.jsonl beside the target and the writer validator runs on those exact bytes;
only on GREEN is the pending file renamed to the target; on any other verdict the pending file is removed and the run is
REFUSED. No rows file the validator has not passed ever stands under accepted/.
--digest-only (the BOSS's self-check on a draft ruling) runs the match and prints the result's digest; it writes nothing
and needs no install.
WRITE SITES (E-67): without --digest-only, SP/Rom/review/accepted/ (created if absent), <P>_rows.pending.jsonl in it
(removed on refusal, renamed on GREEN) and <P>_rows.jsonl in it. The validator it runs writes nothing.

usage: apply_part_ruling.py --part W1..W9 --ruling FILE [--digest-only [--supplement FILE ...]]
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent            # SP/Rom/review
BK = HERE.parent
SP = BK.parent
REC = BK / "rom_review_attempt_receipts.jsonl"
PARTS = ["W1", "W2", "W3", "W4", "W5", "W6", "W7", "W8", "W9"]
BASE = {"PB": "Rom/writer/%s_rows.jsonl", "PB2": "Rom/review/landed/%s_rows_fx1.jsonl"}
VERDICTS = {"PB": {"ACCEPT", "ACCEPT_WITH_CORRECTIONS", "FIXUP"}, "PB2": {"ACCEPT", "ACCEPT_WITH_CORRECTIONS"}}
WRITER_ATTEMPT = "rom_writer_%s_a1"
sha = lambda b: hashlib.sha256(b).hexdigest()      # noqa: E731


def refuse(stage, msg, **kw):
    print(json.dumps(dict({"verdict": "REFUSED", "stage": stage, "reason": msg}, **kw), ensure_ascii=False))
    raise SystemExit(1)


def apply(base, ruling):
    """Return (result bytes, log). Refuses on any correction that does not match exactly once, in order."""
    if b"\r" in base:
        refuse("base", "CR bytes in the base rows")
    lines = base.decode("utf-8").split("\n")
    trail = lines and lines[-1] == ""
    body = lines[:-1] if trail else lines
    rows = [json.loads(x) if x.strip() else None for x in body]
    ids = [r.get("decision_id") if r else None for r in rows]
    log = []
    for i, c in enumerate(ruling.get("corrections_in_order") or []):
        if not isinstance(c, dict) or not {"row_id", "field", "old", "new"} <= set(c):
            refuse("match", "correction %d lacks row_id, field, old or new" % (i + 1))
        at = [k for k, x in enumerate(ids) if x == c["row_id"]]
        if len(at) != 1:
            refuse("match", "correction %d: row %r matches %d rows, not 1" % (i + 1, c["row_id"], len(at)),
                   correction=i + 1, count=len(at))
        r = rows[at[0]]
        if c["field"] == "span":
            refuse("match", "correction %d: a correction never moves a seam; a span change needs a FIXUP order or goes to "
                   "for_fable_end_review" % (i + 1), correction=i + 1, count=0)
        if c["field"] not in r:
            refuse("match", "correction %d: row %s has no field %r" % (i + 1, c["row_id"], c["field"]),
                   correction=i + 1, count=0)
        v = r[c["field"]]
        if isinstance(v, str) and isinstance(c["old"], str):
            n = v.count(c["old"]) if c["old"] else 0
            if n != 1:
                refuse("match", "correction %d: old matches %d times in %s.%s, not 1" % (i + 1, n, c["row_id"],
                       c["field"]), correction=i + 1, count=n)
            if not isinstance(c["new"], str):
                refuse("match", "correction %d: new is not a string for the string field %s.%s" % (i + 1, c["row_id"],
                       c["field"]), correction=i + 1, count=n)
            r[c["field"]] = v.replace(c["old"], c["new"], 1)
        else:
            if v != c["old"]:
                refuse("match", "correction %d: old is not the whole current value of %s.%s" % (i + 1, c["row_id"],
                       c["field"]), correction=i + 1, count=0)
            r[c["field"]] = c["new"]
        body[at[0]] = json.dumps(r, ensure_ascii=False)
        log.append({"n": i + 1, "row_id": c["row_id"], "field": c["field"], "matches": 1})
    out = "\n".join(body) + ("\n" if trail else "")
    return out.encode("utf-8"), log


# S1: supplements ------------------------------------------------------------------------------------------------------
SUPP_SCHEMA = "rom_ruling_supplement.v1"
SUPP_KEYS = {"schema", "book", "part", "follows_lane", "k", "kind", "author", "authority", "base_rows_sha256",
             "corrections_in_order", "expected_rows_sha256_after"}
SUPP_OPTIONAL = {"left_unchanged", "counts"}
SUPP_KINDS = {"boss_amendment", "orchestrator_sweep"}
SWEEP_CLASSES = {"A", "N", "NG2"}     # S2b: NG2 = landed/ruling_TB_BOOK_NG2_amendment.json, row_rule
HEX64 = set("0123456789abcdef")


def supp_name(lane, part, k):
    return "supplement_%s_%s_%d.json" % (lane, part, k)


def supp_installed_path(lane, part, k):
    return "sp_durable/Rom/review/landed/" + supp_name(lane, part, k)


def is_digest(x):
    return isinstance(x, str) and len(x) == 64 and set(x) <= HEX64


def check_supplement(s, part=None, lane=None, k=None):
    """S1: the whole schema of one supplement; returns a reason string, or '' when it is whole."""
    if not isinstance(s, dict):
        return "a supplement is a JSON object"
    miss = sorted(SUPP_KEYS - set(s))
    extra = sorted(set(s) - SUPP_KEYS - SUPP_OPTIONAL)
    if miss or extra:
        return "supplement keys: missing %s, unknown %s" % (miss, extra)
    if s["schema"] != SUPP_SCHEMA or s["book"] != "Rom" or s["part"] not in PARTS or s["follows_lane"] not in BASE:
        return "supplement schema, book, part or follows_lane is not a Rom %s supplement on W1..W9 after PB or PB2" \
            % SUPP_SCHEMA
    if (part and s["part"] != part) or (lane and s["follows_lane"] != lane):
        return "the supplement is for %s after %s, not %s after %s" % (s["part"], s["follows_lane"], part, lane)
    if not isinstance(s["k"], int) or isinstance(s["k"], bool) or s["k"] < 1 or (k is not None and s["k"] != k):
        return "supplement k is %r, not %r" % (s["k"], k)
    if s["kind"] not in SUPP_KINDS:
        return "supplement kind %r is not one of %s" % (s["kind"], sorted(SUPP_KINDS))
    if not (is_digest(s["base_rows_sha256"]) and is_digest(s["expected_rows_sha256_after"])):
        return "base_rows_sha256 and expected_rows_sha256_after must be sha256 digests"
    if not isinstance(s["corrections_in_order"], list) or not s["corrections_in_order"]:
        return "a supplement carries at least one correction"
    au, ay = s["author"], s["authority"]
    if s["kind"] == "orchestrator_sweep":
        if au != "orchestrator":
            return "an orchestrator_sweep's author is 'orchestrator'"
        if (not isinstance(ay, dict) or set(ay) != {"tb_class_ids", "tb_ruling_sha256"}
                or not isinstance(ay["tb_class_ids"], list) or not ay["tb_class_ids"]
                or not set(ay["tb_class_ids"]) <= SWEEP_CLASSES or not is_digest(ay["tb_ruling_sha256"])):
            return "an orchestrator_sweep's authority is {tb_class_ids: subset of %s, tb_ruling_sha256}" \
                % sorted(SWEEP_CLASSES)
        if any(not isinstance(c, dict) or c.get("field") not in ("device_notes", "boundary_evidence_refs")
               for c in s["corrections_in_order"]):
            return "an orchestrator_sweep corrects device_notes and boundary_evidence_refs only (TB classes A, N)"
    else:
        if not isinstance(au, str) or "#e" not in au:
            return "a boss_amendment's author is an execution id (<attempt>#e<N>)"
        if (not isinstance(ay, dict) or set(ay) != {"cures"} or not isinstance(ay["cures"], list) or not ay["cures"]
                or not all(isinstance(x, str) and x.strip() for x in ay["cures"])):
            return "a boss_amendment's authority is {cures: [the validator problem lines it cures]}"
    return ""


def read_recs():
    try:
        rec = REC.read_bytes()
    except FileNotFoundError:
        rec = b""
    return rec, [json.loads(x) for x in rec.decode("utf-8").splitlines() if x.strip()]


def installed_at(recs, installed_path, digest):
    return any(r.get("record_kind") == "install" and r.get("installed_path") == installed_path
               and r.get("output_sha256") == digest for r in recs)


def supp_install_ks(recs, lane, part):
    """S1: the k of every install row naming a supplement file of this lane and part."""
    pre, ks = "sp_durable/Rom/review/landed/supplement_%s_%s_" % (lane, part), set()
    for r in recs:
        p = r.get("installed_path") or ""
        if r.get("record_kind") == "install" and p.startswith(pre) and p.endswith(".json"):
            mid = p[len(pre):-len(".json")]
            ks.add(int(mid) if mid.isdigit() else -1)
    return ks


def installed_supplements(lane, part, recs):
    """S1: [(k, path, bytes, obj)] for the installed supplements of this lane and part, in order, each checked whole and
    at an install row; exact names only (k = 1, 2, ... until absent, then k+1 once more for a gap)."""
    out, k = [], 1
    while True:
        p = HERE / "landed" / supp_name(lane, part, k)
        try:
            b = p.read_bytes()
        except FileNotFoundError:
            break
        try:
            s = json.loads(b.decode("utf-8"))
        except ValueError:
            refuse("supplement", "%s is not JSON" % p.name)
        why = check_supplement(s, part, lane, k)
        if why:
            refuse("supplement", "%s: %s" % (p.name, why))
        if b"\r" in b:
            refuse("supplement", "CR bytes in %s" % p.name)
        if not installed_at(recs, supp_installed_path(lane, part, k), sha(b)):
            refuse("supplement", "%s has no install row at its digest; a supplement counts only as the installed copy"
                   % p.name)
        out.append((k, p, b, s))
        k += 1
    try:
        (HERE / "landed" / supp_name(lane, part, k + 1)).read_bytes()
        refuse("supplement", "%s exists while %s is absent: a gap in k" % (supp_name(lane, part, k + 1),
                                                                         supp_name(lane, part, k)))
    except FileNotFoundError:
        pass
    stray = sorted(j for j in supp_install_ks(recs, lane, part) if j >= k or j < 1)
    if stray:
        refuse("supplement", "an install row names %s with no file at k=%s (the chain stops at k=%d)"
               % (supp_name(lane, part, stray[0]) if stray[0] > 0 else "a malformed supplement name", stray, k))
    return out


def apply_supplements(rows, supps):
    """S1: apply each supplement in order with apply(); returns (final bytes, stage log)."""
    stages = []
    for k, name, s in supps:
        before = sha(rows)
        if s["base_rows_sha256"] != before:
            refuse("supplement", "%s: base_rows_sha256 is not the digest before it (%s)" % (name, before[:12]),
                   digest_before=before)
        rows, log = apply(rows, s)
        after = sha(rows)
        stages.append({"k": k, "supplement": name, "kind": s["kind"], "author": s["author"], "base_sha256": before,
                       "result_sha256": after, "corrections_applied": len(log),
                       "equals_expected": after == s["expected_rows_sha256_after"]})
    return rows, stages


def chain_rows(part, lane, upto=None):
    """S1 (for install_supplement.py and make_class_sweeps.py): the installed ruling's result at its expected digest,
    then the installed supplements k < upto (all when upto is None), each at its install row and expected digest.
    Returns (rows bytes, ruling, installed supplement list, receipts objects)."""
    _, recs = read_recs()
    rp = HERE / "landed" / ("ruling_%s_%s.json" % (lane, part))
    try:
        rb = rp.read_bytes()
    except FileNotFoundError:
        refuse("chain", "%s is not installed" % rp.name)
    if not installed_at(recs, "sp_durable/Rom/review/landed/" + rp.name, sha(rb)):
        refuse("chain", "%s has no install row at its digest" % rp.name)
    ruling = json.loads(rb.decode("utf-8"))
    if ruling.get("verdict") not in ("ACCEPT", "ACCEPT_WITH_CORRECTIONS"):
        refuse("chain", "a %r ruling has no result to supplement" % ruling.get("verdict"))
    base = (SP / BASE[lane].replace("%s", part)).read_bytes()
    if (ruling.get("rows_file") or {}).get("sha256") != sha(base):
        refuse("chain", "the ruling's rows_file.sha256 is not the digest of its base")
    rows = base if ruling["verdict"] == "ACCEPT" else apply(base, ruling)[0]
    if sha(rows) != ruling.get("expected_rows_sha256_after"):
        refuse("chain", "the ruling's result is not at expected_rows_sha256_after")
    inst = installed_supplements(lane, part, recs)
    use = [x for x in inst if upto is None or x[0] < upto]
    rows, _ = apply_supplements(rows, [(k, p.name, s) for k, p, _, s in use])
    if use and sha(rows) != use[-1][3]["expected_rows_sha256_after"]:
        refuse("chain", "the installed chain is not at its last expected digest")
    return rows, ruling, inst, recs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--part", required=True, choices=PARTS)
    ap.add_argument("--ruling", required=True)
    ap.add_argument("--digest-only", action="store_true")
    ap.add_argument("--supplement", action="append", default=[])     # S1: drafts, with --digest-only only
    a = ap.parse_args()
    if a.supplement and not a.digest_only:
        refuse("supplement", "--supplement is for --digest-only; an applied supplement must be the installed copy")
    rb = Path(a.ruling).read_bytes()
    ruling = json.loads(rb.decode("utf-8"))
    lane = ruling.get("lane")
    if ruling.get("book") != "Rom" or ruling.get("part") != a.part or lane not in BASE:
        refuse("ruling", "the ruling is not a PB or PB2 ruling on Rom part %s" % a.part)
    verdict = ruling.get("verdict")
    if verdict not in VERDICTS[lane]:
        refuse("ruling", "verdict %r is not one %s may give" % (verdict, lane))
    if verdict == "FIXUP":
        refuse("verdict", "a FIXUP ruling is applied by the part's writer re-execution, never here (OW-40)")
    corr, orders = ruling.get("corrections_in_order") or [], ruling.get("fixup_orders") or []
    if orders:
        refuse("ruling", "an %s ruling carries no fixup_orders" % verdict)
    if (verdict == "ACCEPT") != (not corr):
        refuse("ruling", "ACCEPT carries no correction and ACCEPT_WITH_CORRECTIONS at least one")
    base_rel = BASE[lane].replace("%s", a.part)
    base = (SP / base_rel).read_bytes()
    if (ruling.get("rows_file") or {}).get("sha256") != sha(base):
        refuse("base", "the ruling's rows_file.sha256 is not the digest of %s" % base_rel, base_sha256=sha(base))
    result, log = (base, []) if verdict == "ACCEPT" else apply(base, ruling)
    got = sha(result)
    if a.digest_only:
        res = {"verdict": "DIGEST_ONLY", "writes": "nothing", "part": a.part, "lane": lane,
               "corrections_applied": log, "result_sha256": got,
               "equals_expected": got == ruling.get("expected_rows_sha256_after")}
        if a.supplement:     # S1: draft supplements after the ruling; each stage's digest printed
            drafts = []
            for i, f in enumerate(a.supplement, 1):
                db = Path(f).read_bytes()
                try:
                    s = json.loads(db.decode("utf-8"))
                except ValueError:
                    refuse("supplement", "draft %d is not JSON" % i)
                why = check_supplement(s, a.part, lane)
                if why:
                    refuse("supplement", "draft %d: %s" % (i, why))
                drafts.append((s["k"], Path(f).name, s))
            result, stages = apply_supplements(result, drafts)
            res["supplements"] = stages
            res["final_sha256"] = sha(result)
        print(json.dumps(res, ensure_ascii=False))
        return 0
    if got != ruling.get("expected_rows_sha256_after"):
        refuse("digest", "the result is at %s, not expected_rows_sha256_after" % got[:12], result_sha256=got)
    inst = SP / ("Rom/review/landed/ruling_%s_%s.json" % (lane, a.part))
    rec, recs = read_recs()
    if Path(a.ruling).resolve() != inst.resolve() or not any(
            r.get("record_kind") == "install" and r.get("installed_path") == "sp_durable/Rom/review/landed/" + inst.name
            and r.get("output_sha256") == sha(rb) for r in recs):
        refuse("install", "the ruling must be the installed %s with an install row at its digest" % inst.name)
    supps = installed_supplements(lane, a.part, recs)          # S1: [] when the part has none
    stages = []
    if supps:
        result, stages = apply_supplements(result, [(k, p.name, s) for k, p, _, s in supps])
        bad = [x["supplement"] for x in stages if not x["equals_expected"]]
        if bad:
            refuse("supplement", "%s: the result is not at expected_rows_sha256_after" % bad[0], stages=stages)
        got = sha(result)
    acc = HERE / "accepted"
    target = acc / ("%s_rows.jsonl" % a.part)
    try:
        have = target.read_bytes()
    except FileNotFoundError:
        have = None
    if have is not None:
        if have != result:
            refuse("create_only", "%s exists with other bytes" % target.name)
        print(json.dumps({"verdict": "NOOP", "reason": "already accepted with these bytes", "sha256": got}))
        return 0
    acc.mkdir(exist_ok=True)
    env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
    g = subprocess.run([sys.executable, "-B", "campaign/_inflight_pin_guard.py", "--book", "Rom", "--target",
                        "Rom/review/accepted/" + target.name], cwd=str(SP), capture_output=True, text=True,
                       encoding="utf-8", env=env)
    try:
        gv = json.loads(g.stdout).get("verdict")
    except ValueError:
        gv = "ERROR"
    if gv != "CLEAR":
        refuse("pin_guard", "the pin guard is not CLEAR on %s (%s)" % (target.name, gv))
    pend = acc / ("%s_rows.pending.jsonl" % a.part)
    # O_BINARY: on Windows os.open defaults to text mode and would write CRLF.
    fd = os.open(str(pend), os.O_CREAT | os.O_EXCL | os.O_WRONLY | getattr(os, "O_BINARY", 0))
    try:
        os.write(fd, result)
    finally:
        os.close(fd)
    v = subprocess.run([sys.executable, "-B", str(BK / "writer_lanes" / "_validate_writer_part_rom.py"), str(pend),
                        "--part", a.part, "--attempt", WRITER_ATTEMPT % a.part], capture_output=True, text=True,
                       encoding="utf-8", env=env)
    try:
        vj = json.loads(v.stdout)
        vv = vj.get("verdict")
        probs = (vj.get("problems") or [])[:3]
    except ValueError:
        vv, probs = "ERROR", [(v.stderr or v.stdout)[-300:]]
    pend_sha = sha(pend.read_bytes())
    if vv != "GREEN" or pend_sha != got:
        pend.unlink()
        refuse("validator", "the writer validator says %s on the result; nothing accepted" % vv,
               validator_problems=probs, pending_sha256=pend_sha, result_sha256=got)
    try:
        target.read_bytes()
        pend.unlink()
        refuse("create_only", "%s appeared during validation" % target.name)
    except FileNotFoundError:
        pass
    os.replace(pend, target)
    res = {"verdict": "ACCEPTED", "part": a.part, "lane": lane, "ruling_verdict": verdict,
           "corrections_applied": log, "written": "Rom/review/accepted/" + target.name, "sha256": got,
           "validator": vv}
    if stages:          # S1: only when the part has supplements, so the no-supplement output is unchanged
        res["supplements_applied"] = stages
    print(json.dumps(res, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
