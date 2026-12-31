#!/usr/bin/env python3
"""Split one installed batched round-1 BOSS ruling (lane PB, half A or B; OW-46 rule 2) into its per-part ruling files.

Built 2026-12-09 by lane rev_review_tooling_r1_a1 (claude-opus-5-5, bounded build work checked by Fable). The half
ruling Rev/review/landed/ruling_PB_<H>.json (installed by install_review_output.py) holds one section per part of the
half, in the half's order, each in exactly the per-part PB schema (SECTION_KEYS; `target_answers` optional, because the
per-part brief asks for it). Each section is written alone, create-only, to the per-part path INSTALL_TO["PB"] gives
(Rev/review/landed/ruling_PB_<P>.json), in PER_PART_FORM: json.dumps(section, ensure_ascii=False, indent=1) + LF.
Those are the bytes a per-part PB lane writing that same object would deliver in that form, so apply_part_ruling.py and
the FIXUP/PB2 builds read them unchanged. Tables (PARTS, PB_HALVES, ATTEMPT_FMT, DELIVERABLE, INSTALL_TO) are read from
build_review_launch.py beside this file by ast, never run.
It REFUSES unless: the review receipts are at --expect-before and hold no CR bytes; the half ruling is at the digest of
an install row for its installed path; it holds book Rev, lane PB, half H, parts equal to the half's parts in order,
the half's attempt id and an execution of it; every section has exactly SECTION_KEYS (plus the optional key), book Rev,
lane PB, its own part in the half's order, the half's attempt and execution ids and a PB verdict; the pin guard is CLEAR
on each destination and on the receipts. A destination that exists with other bytes is REFUSED; with the same bytes and
an install row it is a no-op. One install row per written part is appended under an exclusive lock with an atomic
replace and a post-write check; the per-part rulings are then "installed by receipt" exactly as the builder requires.
WRITE SITES (E-67): each per-part destination and <dest>.tmp beside it; the receipts file, <receipts>.lock and
<receipts>.tmp_append.

usage: split_half_ruling.py --half A|B --expect-before SHA [--dry-run]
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
SECTION_KEYS = ["attempt_id", "execution_id", "book", "lane", "part", "rows_file", "lens_inputs", "verdict", "rulings",
                "corrections_in_order", "expected_rows_sha256_after", "fixup_orders", "dismissed",
                "for_fable_end_review", "verification", "unresolved_uncertainty", "e19_selfreport", "limit"]
SECTION_OPTIONAL = ["target_answers"]
B = {}
for _n in ast.parse((HERE / "build_review_launch.py").read_text(encoding="utf-8")).body:
    if isinstance(_n, ast.Assign) and isinstance(_n.targets[0], ast.Name) and _n.targets[0].id in (
            "PARTS", "PB_HALVES", "ATTEMPT_FMT", "DELIVERABLE", "INSTALL_TO"):
        B[_n.targets[0].id] = ast.literal_eval(_n.value)
if len(B) != 5:
    raise SystemExit("REFUSED: build_review_launch.py no longer defines its tables as literals")


def per_part_form(section):
    """PER_PART_FORM: the one serialisation of a per-part ruling object."""
    return (json.dumps(section, ensure_ascii=False, indent=1) + "\n").encode("utf-8")


def refuse(stage, msg):
    print(json.dumps({"verdict": "REFUSED", "stage": stage, "reason": msg}, ensure_ascii=False))
    raise SystemExit(1)


def guard(rel):
    g = subprocess.run([sys.executable, "-B", str(SP / "campaign" / "_inflight_pin_guard.py"), "--book", "Rev",
                        "--target", rel], capture_output=True, text=True, encoding="utf-8", cwd=str(SP), env=env)
    if '"verdict": "CLEAR"' not in g.stdout:
        refuse("pin_guard", "the pin guard is not CLEAR on %s: %s" % (rel, (g.stdout or g.stderr)[-200:]))


def sections_of(half, hb, recs):
    hrel = B["INSTALL_TO"]["PB"].replace("%s", half)
    if not any(r.get("record_kind") == "install" and r.get("installed_path") == "sp_durable/" + hrel
               and r.get("output_sha256") == sha(hb) for r in recs):
        refuse("install", "%s has no install row at its digest %s" % (hrel, sha(hb)[:12]))
    if b"\r" in hb:
        refuse("half", "CR bytes in %s" % hrel)
    try:
        h = json.loads(hb.decode("utf-8"))
    except ValueError:
        refuse("half", "%s is not JSON" % hrel)
    parts, att = B["PB_HALVES"][half], B["ATTEMPT_FMT"] % ("pb", half.lower())
    eid = str(h.get("execution_id") or "")
    if (h.get("book"), h.get("lane"), h.get("half"), h.get("parts"), h.get("attempt_id")) != ("Rev", "PB", half, parts,
                                                                                               att) \
            or eid.split("#")[0] != att or not eid.split("#")[-1].startswith("e"):
        refuse("half", "%s is not the half %s ruling of attempt %s on parts %s" % (hrel, half, att, parts))
    secs = h.get("sections")
    if not isinstance(secs, list) or len(secs) != len(parts):
        refuse("sections", "%s holds %s sections, not one per part (%d)" % (
            hrel, len(secs) if isinstance(secs, list) else "no", len(parts)))
    for i, (s, p) in enumerate(zip(secs, parts)):
        if not isinstance(s, dict):
            refuse("sections", "section %d is not an object" % (i + 1))
        keys = set(s)
        if not set(SECTION_KEYS) <= keys or keys - set(SECTION_KEYS) - set(SECTION_OPTIONAL):
            refuse("sections", "section %d (%s) is not the per-part PB schema: missing %s, extra %s" % (
                i + 1, s.get("part"), sorted(set(SECTION_KEYS) - keys),
                sorted(keys - set(SECTION_KEYS) - set(SECTION_OPTIONAL))))
        if (s["book"], s["lane"], s["part"], s["attempt_id"], s["execution_id"]) != ("Rev", "PB", p, att, eid):
            refuse("sections", "section %d is not part %s of %s (book, lane, part, attempt or execution differ)"
                   % (i + 1, p, eid))
        if s["verdict"] not in ("ACCEPT", "ACCEPT_WITH_CORRECTIONS", "FIXUP"):
            refuse("sections", "section %d (%s): verdict %r is not a PB verdict" % (i + 1, p, s["verdict"]))
    return hrel, eid, list(zip(parts, secs))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--half", required=True, choices=sorted(B["PB_HALVES"]))
    ap.add_argument("--expect-before", required=True)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    before = REC.read_bytes()
    if sha(before) != a.expect_before:
        refuse("receipts", "review receipts are at %s, not --expect-before" % sha(before)[:12])
    if b"\r" in before:
        refuse("receipts", "CR bytes in the review receipts")
    old = [json.loads(x) for x in before.decode("utf-8").splitlines() if x.strip()]
    hb = (SP / B["INSTALL_TO"]["PB"].replace("%s", a.half)).read_bytes()
    hrel, eid, pairs = sections_of(a.half, hb, old)
    plan = []
    for i, (p, s) in enumerate(pairs):
        b = per_part_form(s)
        rel = B["INSTALL_TO"]["PB"].replace("%s", p)
        dst = SP / rel
        try:
            have = dst.read_bytes()
        except FileNotFoundError:
            have = None
        if have is not None and have != b:
            refuse("create_only", "%s exists with other bytes" % rel)
        done = any(r.get("record_kind") == "install" and r.get("installs_execution_id") == eid
                   and r.get("installed_path") == "sp_durable/" + rel and r.get("output_sha256") == sha(b) for r in old)
        if have is not None and done:
            continue
        guard(rel)
        plan.append((i, p, dst, rel, b, have is None))
    if not plan:
        print(json.dumps({"noop": "already split", "half": a.half}))
        return 0
    guard("Rev/review/" + REC.name)
    if a.dry_run:
        print(json.dumps({"dry_run": True, "would_write": [(x[3], sha(x[4])) for x in plan]}))
        return 0
    rows = []
    for i, p, dst, rel, b, new in plan:
        if new:
            tmp = dst.with_name(dst.name + ".tmp")
            tmp.write_bytes(b)
            os.replace(tmp, dst)
        if sha(dst.read_bytes()) != sha(b):
            refuse("post_write", "the written %s is not at its section's digest" % rel)
        rows.append({"schema": "m8_attempt_receipt.v1", "record_kind": "install", "book": "Rev",
                     "attempt_id": eid.split("#")[0], "installs_execution_id": eid,
                     "source": "sp_durable/%s#sections[%d]" % (hrel, i), "installed_path": "sp_durable/" + rel,
                     "output_sha256": sha(b), "method": "split by Rev/review/split_half_ruling.py from the installed "
                     "half ruling at %s; PER_PART_FORM; pin guard CLEAR" % sha(hb),
                     "recorded_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())})
    after = (before + (b"" if not before or before.endswith(b"\n") else b"\n")
             + "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows).encode("utf-8"))
    lock = REC.with_name(REC.name + ".lock")
    fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    try:
        if REC.read_bytes() != before:
            refuse("receipts", "receipts changed under the lock")
        tmp = REC.with_name(REC.name + ".tmp_append")
        tmp.write_bytes(after)
        os.replace(tmp, REC)
        if sha(REC.read_bytes()) != sha(after):
            REC.write_bytes(before)
            raise SystemExit("ROLLED BACK: receipt post-write check failed")
    finally:
        os.close(fd)
        os.remove(lock)
    print(json.dumps({"verdict": "SPLIT", "half": a.half, "written": [(r["installed_path"], r["output_sha256"])
                                                                      for r in rows], "receipts": [sha(before), sha(after)]}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
