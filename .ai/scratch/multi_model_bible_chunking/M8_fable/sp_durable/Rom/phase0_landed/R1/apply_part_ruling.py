#!/usr/bin/env python3
"""Apply one Romans BOSS ruling (lane PB, or PB2 on a part's FIXUP rows) to the part's rows.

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

usage: apply_part_ruling.py --part W1..W9 --ruling FILE [--digest-only]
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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--part", required=True, choices=PARTS)
    ap.add_argument("--ruling", required=True)
    ap.add_argument("--digest-only", action="store_true")
    a = ap.parse_args()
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
        print(json.dumps({"verdict": "DIGEST_ONLY", "writes": "nothing", "part": a.part, "lane": lane,
                          "corrections_applied": log, "result_sha256": got,
                          "equals_expected": got == ruling.get("expected_rows_sha256_after")}, ensure_ascii=False))
        return 0
    if got != ruling.get("expected_rows_sha256_after"):
        refuse("digest", "the result is at %s, not expected_rows_sha256_after" % got[:12], result_sha256=got)
    inst = SP / ("Rom/review/landed/ruling_%s_%s.json" % (lane, a.part))
    try:
        rec = REC.read_bytes()
    except FileNotFoundError:
        rec = b""
    recs = [json.loads(x) for x in rec.decode("utf-8").splitlines() if x.strip()]
    if Path(a.ruling).resolve() != inst.resolve() or not any(
            r.get("record_kind") == "install" and r.get("installed_path") == "sp_durable/Rom/review/landed/" + inst.name
            and r.get("output_sha256") == sha(rb) for r in recs):
        refuse("install", "the ruling must be the installed %s with an install row at its digest" % inst.name)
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
    print(json.dumps({"verdict": "ACCEPTED", "part": a.part, "lane": lane, "ruling_verdict": verdict,
                      "corrections_applied": log, "written": "Rom/review/accepted/" + target.name, "sha256": got,
                      "validator": vv}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
