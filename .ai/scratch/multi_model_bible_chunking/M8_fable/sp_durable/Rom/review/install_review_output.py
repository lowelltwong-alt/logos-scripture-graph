#!/usr/bin/env python3
"""Install one landed Romans review-round output byte-identical by receipt.

R1 (2026-12-09, attempt rom_review_tooling_r1_a1, claude-opus-5-5, grader_fallback (OW-25)) changed, function by
function:
  - main(): BATCHES joins the tables read from the builder by ast; TB is an attempt on BOOK (ruling_TB_BOOK.json to
    Rom/review/landed/) and PBB an attempt on a batch, whose outputs are one ruling per part of the batch,
    ruling_PB_<P>.json, all installed by this ONE receipt append (as FIXUP's two outputs are), each to PB's path
    Rom/review/landed/ruling_PB_<P>.json; the completion row must name exactly those outputs;
  - main(): PB and PBB never both rule one part: a PB install is REFUSED on a part whose ruling path already carries an
    install row of a PBB attempt, and a PBB install on a part whose ruling path carries one of a PB attempt (the
    builder refuses the same at launch; this is the install-time twin);
  - nearest_dir() and main(): with --dry-run, a destination whose folder does not exist yet is guarded at its nearest
    existing ancestor folder (the pin guard treats a folder as PINNED when any in-flight execution pins a file under
    it, so it fails closed) and the dry run passes when that is CLEAR, creating nothing. Before R1 the pin guard refused
    the not-yet-existing destination outright (it names no file or folder under SP). Without --dry-run the folder is
    created first, as before, and the destination itself is guarded.
The R0 description follows, unchanged.

Ported 2026-12-09 by lane rom_review_tooling_r0_a1 (claude-opus-5-5, grader_fallback (OW-25)) from
SP/Rev/review/install_review_output.py (sha256 1e282d713730...). The lane, its scope, its deliverable names and their
install paths are read from build_review_launch.py beside this file by ast (never run): PARTS, BOOK_SCOPES, LANE_TOKENS,
ATTEMPT_FMT, DELIVERABLE and INSTALL_TO. Every output goes to Rom/review/landed/ (a FIXUP's rows as
<P>_rows_fx1.jsonl and its changes as fixup_<P>_changes.json; BB's ruling as ruling_BB_BOOK.json). Changed from
Revelation: the receipts file is SP/Rom/rom_review_attempt_receipts.jsonl; BB on BOOK replaces L3 on its halves; the
FIXUP rows go to review/landed/ instead of a writer_landed/ folder Romans does not have. It refuses unless: the review
receipts are at --expect-before and hold no CR bytes; exactly one completion row amends --execution and it names exactly
the lane's outputs (one, or two for FIXUP) by file name; each scratch output is at that row's digest and holds no CR
bytes; the pin guard is CLEAR on each destination and on the receipts. An existing destination with other bytes is
REFUSED; with the same bytes and an install row already present, that output is a no-op. It appends one install row per
output under an exclusive lock with an atomic replace and a post-write check.
WRITE SITES (E-67): each destination (and its folder if absent), <dest>.tmp beside it, the receipts file, <receipts>.lock
and <receipts>.tmp_append.

usage: install_review_output.py --execution ID --expect-before SHA [--dry-run]
"""
import argparse
import ast
import hashlib
import json
import os
import stat
import subprocess
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent            # SP/Rom/review
BK = HERE.parent
SP = HERE.parents[1]
REC = BK / "rom_review_attempt_receipts.jsonl"
env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
TABLES = ("PARTS", "BOOK_SCOPES", "BATCHES", "LANE_TOKENS", "ATTEMPT_FMT", "DELIVERABLE", "INSTALL_TO")
B = {}
for _n in ast.parse((HERE / "build_review_launch.py").read_text(encoding="utf-8")).body:
    if isinstance(_n, ast.Assign) and isinstance(_n.targets[0], ast.Name) and _n.targets[0].id in TABLES:
        B[_n.targets[0].id] = ast.literal_eval(_n.value)
if len(B) != len(TABLES):
    raise SystemExit("REFUSED: build_review_launch.py no longer defines its tables as literals")


def guard(rel):
    g = subprocess.run([sys.executable, "-B", str(SP / "campaign" / "_inflight_pin_guard.py"), "--book", "Rom",
                        "--target", rel], capture_output=True, text=True, encoding="utf-8", cwd=str(SP), env=env)
    if '"verdict": "CLEAR"' not in g.stdout:
        raise SystemExit("REFUSED by pin guard on %s: %s" % (rel, (g.stdout or g.stderr)[-300:]))


def nearest_dir(p):
    """R1: the nearest folder at or above p that exists (by os.stat on each exact path, never a listing), as an
    SP-relative posix path; SP itself is the last resort."""
    for d in [p] + list(p.parents):
        try:
            if stat.S_ISDIR(os.stat(d).st_mode):
                return Path(os.path.relpath(d, SP)).as_posix()
        except FileNotFoundError:
            continue
        if d == SP:
            break
    return "."


def scopes(lane):
    return B["BOOK_SCOPES"] if lane in ("BB", "TB") else list(B["BATCHES"]) if lane == "PBB" else B["PARTS"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--execution", required=True)
    ap.add_argument("--expect-before", required=True)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    att = a.execution.split("#")[0]
    who = [(ln, q) for ln in B["LANE_TOKENS"] for q in scopes(ln)
           if B["ATTEMPT_FMT"] % (ln.lower(), q.lower()) == att]
    if len(who) != 1:
        raise SystemExit("REFUSED: %s is not an attempt build_review_launch.py builds" % att)
    lane, q = who[0]
    if lane == "PBB":   # R1: one ruling per part of the batch, at PB's install path
        want = {B["DELIVERABLE"]["PBB"].replace("%s", p): B["INSTALL_TO"]["PBB"].replace("%s", p)
                for p in B["BATCHES"][q]}
    else:
        keys = ["FIXUP", "FIXUP_CHANGES"] if lane == "FIXUP" else [lane]
        want = {B["DELIVERABLE"][k].replace("%s", q): B["INSTALL_TO"][k].replace("%s", q) for k in keys}
    before = REC.read_bytes()
    if sha(before) != a.expect_before:
        raise SystemExit("REFUSED: review receipts are at %s, not --expect-before" % sha(before)[:12])
    if b"\r" in before:
        raise SystemExit("REFUSED: CR bytes in the review receipts")
    old = [json.loads(x) for x in before.decode("utf-8").splitlines() if x.strip()]
    done = [r for r in old if r.get("record_kind") == "completion" and r.get("amends_execution_id") == a.execution]
    if len(done) != 1:
        raise SystemExit("REFUSED: need exactly one completion row for %s, found %d" % (a.execution, len(done)))
    outs = done[0].get("outputs") or []
    if not isinstance(outs, list) or sorted(Path(o.get("path", "")).name for o in outs) != sorted(want):
        raise SystemExit("REFUSED: the completion row's outputs are not exactly %s" % sorted(want))
    if lane in ("PB", "PBB"):   # R1: PB and PBB never both rule one part
        other = "PBB" if lane == "PB" else "PB"
        other_atts = {B["ATTEMPT_FMT"] % (other.lower(), s.lower()) for s in scopes(other)}
        for rel in want.values():
            by = sorted({r.get("attempt_id") for r in old if r.get("record_kind") == "install"
                         and r.get("installed_path") == "sp_durable/" + rel and r.get("attempt_id") in other_atts})
            if by:
                raise SystemExit("REFUSED: %s already carries a ruling installed by %s (%s); %s may not rule that part"
                                 % (rel, by, other, lane))
    plan, rows, guarded = [], [], []
    for o in outs:
        src = Path(o["path"])
        b = src.read_bytes()
        if sha(b) != o.get("sha256"):
            raise SystemExit("REFUSED: %s is not at the completion row's digest" % src.name)
        if b"\r" in b:
            raise SystemExit("REFUSED: CR bytes in %s" % src.name)
        rel = want[src.name]
        dst = SP / rel
        try:
            have = dst.read_bytes()
        except FileNotFoundError:
            have = None
        if have is not None and have != b:
            raise SystemExit("REFUSED: %s exists with different bytes" % rel)
        done_row = any(r.get("record_kind") == "install" and r.get("installs_execution_id") == a.execution
                       and r.get("installed_path") == "sp_durable/" + rel and r.get("output_sha256") == sha(b)
                       for r in old)
        if have is not None and done_row:
            continue
        if not a.dry_run:
            dst.parent.mkdir(parents=True, exist_ok=True)
            guard(rel)
            guarded.append(rel)
        else:   # R1: a folder not yet made is guarded at its nearest existing ancestor; nothing is created
            near = nearest_dir(dst.parent)
            tgt = rel if near == Path(rel).parent.as_posix() else near
            guard(tgt)
            guarded.append(tgt)
        plan.append((src, dst, rel, b, have is None))
    if not plan:
        print(json.dumps({"noop": "already installed", "execution": a.execution}))
        return
    guard("Rom/" + REC.name)
    if a.dry_run:
        print(json.dumps({"dry_run": True, "would_install": [p[2] for p in plan], "guarded": guarded}))
        return
    for src, dst, rel, b, new in plan:
        if new:
            tmp = dst.with_name(dst.name + ".tmp")
            tmp.write_bytes(b)
            os.replace(tmp, dst)
        if sha(dst.read_bytes()) != sha(b):
            raise SystemExit("REFUSED: the installed %s is not at the completion row's digest" % rel)
        rows.append({"schema": "m8_attempt_receipt.v1", "record_kind": "install", "book": "Rom", "attempt_id": att,
                     "installs_execution_id": a.execution, "source": str(src), "installed_path": "sp_durable/" + rel,
                     "output_sha256": sha(b), "method": "byte-identical copy by Rom/review/install_review_output.py; "
                     "pin guard CLEAR", "recorded_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())})
    after = (before + (b"" if not before or before.endswith(b"\n") else b"\n")
             + "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows).encode("utf-8"))
    lock = REC.with_name(REC.name + ".lock")
    fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    try:
        if REC.read_bytes() != before:
            raise SystemExit("REFUSED: receipts changed under the lock")
        tmp = REC.with_name(REC.name + ".tmp_append")
        tmp.write_bytes(after)
        os.replace(tmp, REC)
        if sha(REC.read_bytes()) != sha(after):
            REC.write_bytes(before)
            raise SystemExit("ROLLED BACK: receipt post-write check failed")
    finally:
        os.close(fd)
        os.remove(lock)
    print(json.dumps({"installed": [r["installed_path"] for r in rows], "receipts": [sha(before), sha(after)]}))


if __name__ == "__main__":
    main()
