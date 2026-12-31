#!/usr/bin/env python3
"""Install one Romans ruling SUPPLEMENT create-only by one receipt row.

New 2026-12-09 (attempt rom_review_tooling_s1_a1#e1, claude-opus-5-5, grader_fallback (OW-25)), modelled on
install_review_output.py. A supplement (schema rom_ruling_supplement.v1; see apply_part_ruling.py) is the step between
a part ruling (PB, or PB2) and the part validator: a BOSS amendment, or the orchestrator's class sweep under the TB
ruling. This script installs the --supplement file byte-identical at Rom/review/landed/supplement_<LANE>_<P>_<k>.json and
appends ONE install row (record_kind install, installed_path, output_sha256, supplement_kind, follows_lane, part, k,
author) to SP/Rom/rom_review_attempt_receipts.jsonl. It refuses unless:
  - the supplement's schema is whole (apply_part_ruling.check_supplement, imported) and it holds no CR bytes;
  - k is the next free number for that part and lane: the installed chain (apply_part_ruling.chain_rows, imported, which
    opens exact names only) holds k-1 supplements and no install row names a k or above;
  - the chain digest before it equals base_rows_sha256, and applying it (apply_part_ruling.apply, imported, never
    copied) gives expected_rows_sha256_after;
  - for a boss_amendment, author names an execution with a landing row in the review receipts (a completion row
    amending it, with an outcome that is not RUNNING) whose own launch row carries the launch
    lane of an execution that installed ruling_<LANE>_<P>.json (S1C2-D1); for an orchestrator_sweep, authority.tb_ruling_sha256
    is the digest of the installed Rom/review/landed/ruling_TB_BOOK.json, which carries an install row at that digest;
  - the review receipts are at --expect-before;
  - the pin guard is CLEAR on the destination and on the receipts for EVERY book that has an *_attempt_receipts.jsonl
    under SP. The books are found from disk at run time (the folders directly under SP, each searched for receipts
    files as the pin guard itself does); no list is typed.
--dry-run runs every check and writes nothing. An existing destination with the same bytes and an install row at its
digest is a no-op; with other bytes it is REFUSED.
WRITE SITES (E-67): the destination and <dest>.tmp beside it, the receipts file, <receipts>.lock and
<receipts>.tmp_append.

usage: install_supplement.py --supplement FILE --expect-before SHA [--dry-run]
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent            # SP/Rom/review
BK = HERE.parent
SP = HERE.parents[1]
sys.path.insert(0, str(HERE))
import apply_part_ruling as APR  # noqa: E402  the applier's own apply(), check_supplement() and chain_rows()

REC = BK / "rom_review_attempt_receipts.jsonl"
TB = HERE / "landed" / "ruling_TB_BOOK.json"
env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731


def stop(msg):
    raise SystemExit("REFUSED: " + msg)


def books_with_receipts():
    """Every folder directly under SP that holds an *_attempt_receipts.jsonl at any depth (found from disk)."""
    return [d.name for d in sorted(SP.iterdir()) if d.is_dir() and next(d.rglob("*_attempt_receipts.jsonl"), None)]


def guard_all(targets):
    books = books_with_receipts()
    if "Rom" not in books:
        stop("the book scan found no Romans receipts under SP")
    for book in books:
        g = subprocess.run([sys.executable, "-B", str(SP / "campaign" / "_inflight_pin_guard.py"), "--book", book]
                           + [x for t in targets for x in ("--target", t)], capture_output=True, text=True,
                           encoding="utf-8", cwd=str(SP), env=env)
        try:
            v = json.loads(g.stdout).get("verdict")
        except ValueError:
            v = "ERROR"
        if v != "CLEAR":
            stop("the pin guard is not CLEAR for book %s on %s (%s): %s" % (book, targets, v,
                                                                           (g.stdout or g.stderr)[-300:]))
    return books


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--supplement", required=True)
    ap.add_argument("--expect-before", required=True)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    src = Path(a.supplement)
    b = src.read_bytes()
    if b"\r" in b:
        stop("CR bytes in %s" % src.name)
    try:
        s = json.loads(b.decode("utf-8"))
    except ValueError:
        stop("%s is not JSON" % src.name)
    why = APR.check_supplement(s)
    if why:
        stop(why)
    part, lane, k = s["part"], s["follows_lane"], s["k"]
    before = REC.read_bytes()
    if sha(before) != a.expect_before:
        stop("review receipts are at %s, not --expect-before" % sha(before)[:12])
    if b"\r" in before:
        stop("CR bytes in the review receipts")
    recs = [json.loads(x) for x in before.decode("utf-8").splitlines() if x.strip()]
    name = APR.supp_name(lane, part, k)
    dst = HERE / "landed" / name
    ipath = APR.supp_installed_path(lane, part, k)
    try:
        have = dst.read_bytes()
    except FileNotFoundError:
        have = None
    if have is not None:
        if have != b:
            stop("%s exists with other bytes" % name)
        if APR.installed_at(recs, ipath, sha(b)):
            print(json.dumps({"noop": "already installed", "installed_path": ipath}))
            return
    # the chain before it: the installed ruling's result and the installed supplements k' < k
    rows, ruling, inst, _ = APR.chain_rows(part, lane, upto=k)
    nxt = len(inst) + 1 if have is None else len(inst)
    if k != nxt or (have is not None and inst and inst[-1][0] != k):
        stop("k=%d is not the next free number for %s after %s (next is %d)" % (k, part, lane, nxt))
    higher = sorted(j for j in APR.supp_install_ks(recs, lane, part) if j >= k)
    if higher and have is None:
        stop("an install row already names a supplement at k=%s for %s after %s" % (higher, part, lane))
    if s["base_rows_sha256"] != sha(rows):
        stop("base_rows_sha256 is not the chain digest before k=%d (%s)" % (k, sha(rows)[:12]))
    out, log = APR.apply(rows, s)
    if sha(out) != s["expected_rows_sha256_after"]:
        stop("applying it gives %s, not expected_rows_sha256_after" % sha(out)[:12])
    if s["kind"] == "boss_amendment":
        au = s["author"]
        landed = [r for r in recs if r.get("record_kind") == "completion" and r.get("amends_execution_id") == au
                  and str(r.get("outcome") or "").strip() and not str(r.get("outcome")).strip().upper()
                  .startswith("RUNNING")]
        if not landed:
            stop("the amendment's author %s has no landing row in the review receipts" % au)
        rp = "sp_durable/Rom/review/landed/ruling_%s_%s.json" % (lane, part)
        rulers = {r.get("installs_execution_id") for r in recs if r.get("record_kind") == "install"
                  and r.get("installed_path") == rp}
        lanes = {r.get("lane") for r in recs if r.get("record_kind") == "launch" and r.get("execution_id") in rulers}
        ruled = [r for r in recs if r.get("record_kind") == "launch" and r.get("execution_id") == au
                 and r.get("lane") and r.get("lane") in lanes]
        if not ruled:
            stop("the amendment's author %s did not rule %s (no launch row of it carries the lane that installed ruling_%s_%s.json)"
                 % (au, part, lane, part))
    else:
        try:
            tb = TB.read_bytes()
        except FileNotFoundError:
            stop("the TB ruling is not installed")
        if s["authority"]["tb_ruling_sha256"] != sha(tb) or not APR.installed_at(
                recs, "sp_durable/Rom/review/landed/" + TB.name, sha(tb)):
            stop("the sweep's authority.tb_ruling_sha256 is not the installed TB ruling's digest with an install row")
    rel = "Rom/review/landed/" + name
    books = guard_all([rel, "Rom/" + REC.name])
    if a.dry_run:
        print(json.dumps({"dry_run": True, "would_install": ipath, "k": k, "corrections": len(log),
                          "chain_before": sha(rows), "chain_after": sha(out), "guarded_books": books}))
        return
    if have is None:
        tmp = dst.with_name(dst.name + ".tmp")
        fd = os.open(str(tmp), os.O_CREAT | os.O_EXCL | os.O_WRONLY | getattr(os, "O_BINARY", 0))
        try:
            os.write(fd, b)
        finally:
            os.close(fd)
        try:
            dst.read_bytes()
            tmp.unlink()
            stop("%s appeared during the install" % name)
        except FileNotFoundError:
            pass
        os.replace(tmp, dst)
    if sha(dst.read_bytes()) != sha(b):
        stop("the installed %s is not at the source digest" % name)
    row = {"schema": "m8_attempt_receipt.v1", "record_kind": "install", "book": "Rom", "source": str(src),
           "installed_path": ipath, "output_sha256": sha(b), "supplement_kind": s["kind"], "follows_lane": lane,
           "part": part, "k": k, "author": s["author"],
           "method": "byte-identical copy by Rom/review/install_supplement.py; chain checked by apply_part_ruling.apply; "
                     "pin guard CLEAR for every book with receipts",
           "recorded_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    after = (before + (b"" if not before or before.endswith(b"\n") else b"\n")
             + (json.dumps(row, ensure_ascii=False) + "\n").encode("utf-8"))
    lock = REC.with_name(REC.name + ".lock")
    fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    try:
        if REC.read_bytes() != before:
            stop("receipts changed under the lock")
        tmp = REC.with_name(REC.name + ".tmp_append")
        tmp.write_bytes(after)
        os.replace(tmp, REC)
        if sha(REC.read_bytes()) != sha(after):
            REC.write_bytes(before)
            raise SystemExit("ROLLED BACK: receipt post-write check failed")
    finally:
        os.close(fd)
        os.remove(lock)
    print(json.dumps({"installed": ipath, "k": k, "receipts": [sha(before), sha(after)], "guarded_books": books}))


if __name__ == "__main__":
    main()
