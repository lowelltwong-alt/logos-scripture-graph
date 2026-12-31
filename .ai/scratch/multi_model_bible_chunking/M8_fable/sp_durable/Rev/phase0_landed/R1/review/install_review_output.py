#!/usr/bin/env python3
"""Install one landed Revelation review-round output byte-identical by receipt.

Built 2026-12-09 by lane rev_review_tooling_r0_a1 on the pattern of John's review install step (form only). The lane,
its scope, its deliverable names and their install paths are read from build_review_launch.py beside this file by ast (lane R1,
OW-46: a PB attempt is scoped by half, A or B, and installs ruling_PB_<H>.json; split_half_ruling.py then writes the
per-part rulings)
(never run): DELIVERABLE and INSTALL_TO. A lens, ruling or confirm deliverable goes to Rev/review/landed/; a FIXUP's two
outputs go to Rev/writer_landed/<P>/<P>_rows_fx1.jsonl and Rev/review/landed/fixup_<P>_changes.json. It refuses unless:
the review receipts are at --expect-before and hold no CR bytes; exactly one completion row amends --execution and it
names exactly the lane's outputs (one, or two for FIXUP) by file name; each scratch output is at that row's digest and
holds no CR bytes; the pin guard is CLEAR on each destination and on the receipts. An existing destination with other
bytes is REFUSED; with the same bytes and an install row already present, that output is a no-op. It appends one install
row per output under an exclusive lock with an atomic replace and a post-write check.
WRITE SITES (E-67): each destination (and its folder if absent), <dest>.tmp beside it, the receipts file, <receipts>.lock
and <receipts>.tmp_append.

usage: install_review_output.py --execution ID --expect-before SHA [--dry-run]
"""
import argparse
import ast
import hashlib
import json
import os
import subprocess
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
SP = HERE.parents[1]
REC = HERE / "rev_review_attempt_receipts.jsonl"
env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
B = {}
for _n in ast.parse((HERE / "build_review_launch.py").read_text(encoding="utf-8")).body:
    if isinstance(_n, ast.Assign) and isinstance(_n.targets[0], ast.Name) and _n.targets[0].id in (
            "PARTS", "L3_SCOPES", "PB_HALVES", "LANE_TOKENS", "ATTEMPT_FMT", "DELIVERABLE", "INSTALL_TO"):
        B[_n.targets[0].id] = ast.literal_eval(_n.value)
if len(B) != 7:
    raise SystemExit("REFUSED: build_review_launch.py no longer defines its tables as literals")


def guard(rel):
    g = subprocess.run([sys.executable, "-B", str(SP / "campaign" / "_inflight_pin_guard.py"), "--book", "Rev",
                        "--target", rel], capture_output=True, text=True, encoding="utf-8", cwd=str(SP), env=env)
    if '"verdict": "CLEAR"' not in g.stdout:
        raise SystemExit("REFUSED by pin guard on %s: %s" % (rel, (g.stdout or g.stderr)[-300:]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--execution", required=True)
    ap.add_argument("--expect-before", required=True)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    att = a.execution.split("#")[0]
    # OW-46 rule 2 (lane R1): PB is built per half, so its attempts are scoped A and B, never a part
    who = [(ln, q) for ln in B["LANE_TOKENS"] for q in (list(B["L3_SCOPES"]) if ln == "L3" else list(B["PB_HALVES"])
                                                        if ln == "PB" else B["PARTS"])
           if B["ATTEMPT_FMT"] % (ln.lower(), q.lower()) == att]
    if len(who) != 1:
        raise SystemExit("REFUSED: %s is not an attempt build_review_launch.py builds" % att)
    lane, q = who[0]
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
    if sorted(Path(o.get("path", "")).name for o in outs) != sorted(want):
        raise SystemExit("REFUSED: the completion row's outputs are not exactly %s" % sorted(want))
    plan, rows = [], []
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
        dst.parent.mkdir(parents=True, exist_ok=True)
        guard(rel)
        plan.append((src, dst, rel, b, have is None))
    if not plan:
        print(json.dumps({"noop": "already installed", "execution": a.execution}))
        return
    guard("Rev/review/" + REC.name)
    if a.dry_run:
        print(json.dumps({"dry_run": True, "would_install": [p[2] for p in plan]}))
        return
    for src, dst, rel, b, new in plan:
        if new:
            tmp = dst.with_name(dst.name + ".tmp")
            tmp.write_bytes(b)
            os.replace(tmp, dst)
        if sha(dst.read_bytes()) != sha(b):
            raise SystemExit("REFUSED: the installed %s is not at the completion row's digest" % rel)
        rows.append({"schema": "m8_attempt_receipt.v1", "record_kind": "install", "book": "Rev", "attempt_id": att,
                     "installs_execution_id": a.execution, "source": str(src), "installed_path": "sp_durable/" + rel,
                     "output_sha256": sha(b), "method": "byte-identical copy by Rev/review/install_review_output.py; "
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
