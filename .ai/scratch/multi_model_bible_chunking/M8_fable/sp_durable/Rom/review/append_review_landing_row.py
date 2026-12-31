#!/usr/bin/env python3
"""Append the landing receipt of one Romans review-round execution to SP/Rom/rom_review_attempt_receipts.jsonl.

R2 (2026-12-09, attempt rom_review_tooling_r2_a1, claude-opus-5-5, grader_fallback (OW-25)), under the owner's third
answer of 2026-12-09 (owner_answers_2026-12-09c.md: lens L2 on Fable), changed: LENS_MODEL["L2"] = "fable", equal to the
builder's (E-92). Everything else is R1's, unchanged.

R1 (2026-12-09, attempt rom_review_tooling_r1_a1, claude-opus-5-5, grader_fallback (OW-25)) changed: BATCHES joins the
tables compared at load with build_review_launch.py's (E-92), and the built attempt ids now include TB on BOOK
(rom_review_tb_book_a1) and PBB on each batch (rom_review_pbb_a_a1, rom_review_pbb_b_a1). A PBB landing row lists all
of the execution's outputs (one ruling per part of the batch); install_review_output.py checks that list. Everything
else is R0's, unchanged.

Ported 2026-12-09 by lane rom_review_tooling_r0_a1 (claude-opus-5-5, grader_fallback (OW-25)) from
SP/Rev/review/append_review_landing_row.py (sha256 768dccb609b6...), on the receipt form of
../writer_lanes/append_landing_row.py. A landing row closes one launched execution, whether it completed, failed or was
stopped: record_kind "completion", naming its execution by amends_execution_id; the in-flight pin guard treats the
execution as landed once this row exists. Changed from Revelation: the receipts file sits in SP/Rom/; book "Rom"; the
built attempt ids are those of L1, L2, PB, PB2, FIXUP and RC on W1-W9 and of BB on BOOK; and the row's `outputs`, when
present, must be the list of {path, sha256} that install_review_output.py reads (the writer receipts' {name: sha256}
dict carries no path, so a review landing row may not use it). It refuses unless all of the following hold:
  - AT LOAD (E-92): this recorder's own tables equal build_review_launch.py's (read by ast, never run);
  - the row file holds one JSON object with schema m8_attempt_receipt.v1, record_kind "completion", book "Rom", an
    amends_execution_id, an attempt_id equal to that execution's and one that build_review_launch.py builds, and a
    non-empty outcome;
  - the named execution has a launch row, and no landing row yet;
  - the pin guard is CLEAR on the receipts file, and the receipts file is at --expect-before.
It stamps recorded_at, then appends under an exclusive lock with an atomic replace and a post-write check.
WRITE SITES (E-67): the receipts file, <receipts>.lock and <receipts>.tmp beside it. Nothing else.

usage: append_review_landing_row.py --row-file FILE --expect-before SHA
"""
import argparse
import ast
import hashlib
import json
import os
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent            # SP/Rom/review
BK = HERE.parent
SP = HERE.parents[1]
sys.path.insert(0, str(SP / "campaign"))
from _inflight_pin_guard import lands  # noqa: E402  one landing rule, shared with the pin guard
REC = BK / "rom_review_attempt_receipts.jsonl"
SCR = r"C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_r"
PARTS = ["W1", "W2", "W3", "W4", "W5", "W6", "W7", "W8", "W9"]
BOOK_SCOPES = ["BOOK"]
BATCHES = {"A": ["W1", "W2", "W3", "W4", "W5"], "B": ["W6", "W7", "W8", "W9"]}
LANE_TOKENS = ["L1", "L2", "PB", "PB2", "FIXUP", "RC", "BB", "TB", "PBB"]
ATTEMPT_FMT = "rom_review_%s_%s_a1"
LENS_MODEL = {"L1": "opus", "L2": "fable", "PB": "fable", "PB2": "fable", "FIXUP": "opus", "RC": "opus", "BB": "fable",
              "TB": "fable", "PBB": "fable"}
MINE = {"SCR": SCR, "PARTS": PARTS, "BOOK_SCOPES": BOOK_SCOPES, "BATCHES": BATCHES, "LANE_TOKENS": LANE_TOKENS,
        "ATTEMPT_FMT": ATTEMPT_FMT, "LENS_MODEL": LENS_MODEL}
_B = {}
for _n in ast.parse((HERE / "build_review_launch.py").read_text(encoding="utf-8")).body:
    if isinstance(_n, ast.Assign) and isinstance(_n.targets[0], ast.Name) and _n.targets[0].id in MINE:
        _B[_n.targets[0].id] = ast.literal_eval(_n.value)
_diff = sorted(k for k in MINE if _B.get(k) != MINE[k])
if _diff:
    raise SystemExit("REFUSED: this recorder's %s differ from build_review_launch.py's (E-92)" % ", ".join(_diff))
BUILT = ({ATTEMPT_FMT % (ln.lower(), p.lower()) for ln in LANE_TOKENS if ln not in ("BB", "TB", "PBB") for p in PARTS}
         | {ATTEMPT_FMT % (ln, s.lower()) for ln in ("bb", "tb") for s in BOOK_SCOPES}
         | {ATTEMPT_FMT % ("pbb", q.lower()) for q in BATCHES})
sha = lambda b: hashlib.sha256(b).hexdigest()      # noqa: E731
ap = argparse.ArgumentParser()
ap.add_argument("--row-file", required=True)
ap.add_argument("--expect-before", required=True)
a = ap.parse_args()
row = json.loads(Path(a.row_file).read_text(encoding="utf-8"))
need = {"schema": "m8_attempt_receipt.v1", "record_kind": "completion", "book": "Rom"}
bad = [k for k, v in need.items() if row.get(k) != v]
eid = row.get("amends_execution_id") or ""
if bad or not eid or row.get("attempt_id") != eid.split("#")[0] or not str(row.get("outcome") or "").strip():
    raise SystemExit("REFUSED: the row is malformed (%s)" % (bad or "amends_execution_id/attempt_id/outcome"))
if row.get("attempt_id") not in BUILT:
    raise SystemExit("REFUSED: attempt_id %r is not one build_review_launch.py builds (E-92)" % row.get("attempt_id"))
outs = row.get("outputs")
if outs is not None and (not isinstance(outs, list) or not all(isinstance(o, dict) and {"path", "sha256"} <= set(o)
                                                               for o in outs)):
    raise SystemExit("REFUSED: outputs must be a list of {path, sha256} (install_review_output.py reads it)")
env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
g = json.loads(subprocess.run([sys.executable, "-B", "campaign/_inflight_pin_guard.py", "--book", "Rom", "--target",
                               "Rom/" + REC.name], cwd=str(SP), capture_output=True, text=True, encoding="utf-8",
                              env=env).stdout)
if g["verdict"] != "CLEAR":
    raise SystemExit("REFUSED by pin guard: %s" % json.dumps(g)[-300:])
before = REC.read_bytes()
if sha(before) != a.expect_before:
    raise SystemExit("REFUSED: receipts are at %s, not --expect-before" % sha(before)[:12])
if b"\r" in before:
    raise SystemExit("REFUSED: CR bytes in the receipts")
rows = [json.loads(x) for x in before.decode("utf-8").splitlines() if x.strip()]
if not any(r.get("record_kind") == "launch" and r.get("execution_id") == eid for r in rows):
    raise SystemExit("REFUSED: %s has no launch row" % eid)
if any(lands(r) and eid in (r.get("execution_id"), r.get("amends_execution_id")) for r in rows):
    raise SystemExit("REFUSED: %s already has a landing row" % eid)
row["recorded_at"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
after = (before + (b"" if not before or before.endswith(b"\n") else b"\n")
         + (json.dumps(row, ensure_ascii=False) + "\n").encode("utf-8"))
lock = REC.with_suffix(REC.suffix + ".lock")
fd = os.open(str(lock), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
try:
    if REC.read_bytes() != before:
        raise SystemExit("REFUSED: receipts changed under the lock")
    tmp = REC.with_suffix(REC.suffix + ".tmp")
    tmp.write_bytes(after)
    os.replace(tmp, REC)
    if sha(REC.read_bytes()) != sha(after):
        REC.write_bytes(before)
        raise SystemExit("ROLLED BACK: receipt post-write check failed")
finally:
    os.close(fd)
    lock.unlink()
print(json.dumps({"landed": eid, "outcome": row["outcome"][:60], "receipts": [sha(before), sha(after)]}))
