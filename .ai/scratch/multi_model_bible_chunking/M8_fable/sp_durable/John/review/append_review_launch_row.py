#!/usr/bin/env python3
"""Append the launch receipt of one John review lane to
SP/John/review/john_review_attempt_receipts.jsonl.

Derived 2026-11-16 by counted replacements from ../writer_lanes/append_launch_row.py, as 1Cor/review did;
refusal rules unchanged. The row takes the shape of
the Phase 0 launch rows (m8_attempt_receipt.v1), plus the launch-message file and its sha256 (ledger E-62). The part's
runtime id goes in agent_id, never in parent_agent_id, which holds "orchestrator" (ledger E-63). The orders field names
OW-36, the owner's grant for this book. It refuses unless all of the following hold:
  - --launched-at is a measured ISO time no earlier than the message file and no later than now;
  - the brief is at --brief-sha;
  - the message file is at --message-sha, and `_launch_message_check.py --book John` still returns MATCH on it;
  - the pin guard is CLEAR on the receipts file;
  - the receipts file is at --expect-before (ABSENT for the first row);
  - the execution has no launch row yet;
  - for --execution N > 1, execution N-1 has a launch row AND a landing row (one the pin guard's lands() accepts).
It appends under an exclusive lock with an atomic replace and a post-write check.

usage: append_review_launch_row.py --lane S1 --agent-id ID --brief-sha SHA --message-sha SHA --expect-before SHA|ABSENT
                            --launched-at ISO [--execution N --retry-reason TEXT]
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
SP = HERE.parents[1]
sys.dont_write_bytecode = True
sys.path.insert(0, str(SP / "campaign"))
from _inflight_pin_guard import lands  # noqa: E402  one landing rule, shared with the pin guard
REC = SP / "John" / "review" / "john_review_attempt_receipts.jsonl"
SCR = (r"C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9"
       r"\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r")
PARTS = {"S1": ("john_writer_wave_spot_review_s1_a1", "review_S1",
                "John S1 distinct-checker spot review of the installed combined writer draft "
                "(John/writer/draft_rows_combined.jsonl): form, seams, a stratified row sample, Greek bytes, "
                "book-wide checks, flags, rewording drift and confidence against the binding strategy; not a "
                "lens. Writes in OUT only"),
         "S2": ("john_fixup_wave_review_s2_a1", "review_S2",
                "John S2 fresh distinct-checker review of the FIXUP-1 applied rows "
                "(John/fixup/draft_rows_fixup1_applied.jsonl): tests every s2_condition from the bytes and its own "
                "runs (tool-fix receipts with plants, fix-up spans against the inlined licence maps, suite, tiling, "
                "ngram7, the CWO reports, claims and flags), the ruled findings, the carried items, the scrutiny "
                "targets, an untouched sample outside S1's and the digests; not a lens. Writes in OUT only")}
OUTDIR = {"S1": "john_s1", "S2": "john_s2"}
BRIEFNAME = {"S1": "BRIEF_S1", "S2": "BRIEF_S2"}
# FX4C: OW-40 rule-3 blind confirming lane; added 2026-12-06.
PARTS["FX4C"] = ("john_fixup4_confirm_a1", "confirm_FX4C",
                 "John FX4C blind confirming check (OW-40 rule 3) of the one-field FIXUP-4 change (W6-021 "
                 "device_notes) between draft_rows_fixup3_applied and draft_rows_fixup4_applied: re-measures every "
                 "claim on the witness bytes and tries to refute; not a lens. Writes in OUT only")
OUTDIR["FX4C"] = "john_fx4c"
BRIEFNAME["FX4C"] = "BRIEF_FX4C"
# FX5C: OW-40 rule-3 blind confirming lane for FIXUP-5 (primary-round byte errors); added 2026-12-08.
PARTS["FX5C"] = ("john_fixup5_confirm_a1", "confirm_FX5C",
                 "John FX5C blind confirming check (OW-40 rule 3) of the FIXUP-5 span edits between "
                 "draft_rows_fixup4_applied and draft_rows_fixup5_applied: finds every changed span, re-measures "
                 "every claim on the witness bytes and tries to refute; not a lens. Writes in OUT only")
OUTDIR["FX5C"] = "john_fx5c"
BRIEFNAME["FX5C"] = "BRIEF_FX5C"
# Primary lens lanes P_<LENS>_<cNN> (John strategy section 11: LF and CR blind lanes plus the OL lane on every cluster of
# John/review_clusters.json); added 2026-12-07. Briefs under review/primaries/, OUT under john_prim/.
_LENS = (("LF", "literary form and discourse"), ("CR", "cross-book and reception"), ("OL", "original language and versional"))
for _c in json.loads((SP / "John" / "review_clusters.json").read_text(encoding="utf-8"))["clusters"]:
    for _l, _t in _LENS:
        _p = "P_%s_%s" % (_l, _c["id"])
        PARTS[_p] = ("john_primary_%s_%s_a1" % (_l.lower(), _c["id"]), "primary_%s_%s" % (_l, _c["id"]),
                     "John primary review, %s lens (%s), on cluster %s (%s, %d rows) of the FIXUP-4 applied rows, "
                     "read through its scoped extract; blind to every other lane; a lens. Writes in OUT only"
                     % (_t, _l, _c["id"], _c["span"], _c["rows"]))
        OUTDIR[_p] = "john_prim\\%s_%s" % (_l, _c["id"])
        BRIEFNAME[_p] = "primaries/PRIMARY_BRIEF_%s_%s" % (_l, _c["id"])
# Close-kit lanes come from the data table (TE-1); a new lane is a row there, not an edit here. Added 2026-12-08.
_CL = SP / "John" / "close" / "close_lanes.v1.json"
CLOSE = json.loads(_CL.read_text(encoding="utf-8"))["lanes"] if _CL.is_file() else {}
for _l, _e in CLOSE.items():
    if _l in PARTS:
        raise SystemExit("REFUSED: close lane %s collides with a review part" % _l)
    PARTS[_l] = (_e["attempt"], _e["review_lane"], _e["role"])
    OUTDIR[_l] = _e["out_dir"]
    BRIEFNAME[_l] = _e["brief"]
# Every part needs an explicit producer and catcher (the Phase 0 tables once defaulted a wrong pair; E-75).
PRODUCER = {p: "this lane (John review lane %s, claude-opus-5-5 on grader_fallback, OW-25)" % p for p in PARTS}
CATCHER = {p: ("the orchestrator's landing check of the deliverable against its schema and its claimed runs; the "
               "controlling execution that rules on its findings; Fable at the campaign-end review (OW-28)") for p in PARTS}
CATCHER["S2"] = ("the orchestrator's landing check of the deliverable against its schema and its claimed runs; the "
                 "controlling execution that rules on any change it requires; the two blind lanes and the "
                 "original-language lens that read the rows after it; Fable at the campaign-end review (OW-28)")
for _p in [x for x in PARTS if x.startswith("P_")]:
    CATCHER[_p] = ("the orchestrator's landing check (John/review/tools/make_primary_landing.py: schema, thin-work and "
                   "Greek-byte checks); the orchestrator's triage under OW-40 (a factual byte error: an orchestrator fix "
                   "plus one blind confirming lane; tier or wording: fable_end_review); the two blind merged-close lanes; "
                   "Fable at the campaign-end review (OW-28)")
for _l, _e in CLOSE.items():
    CATCHER[_l] = _e["catcher"]
if set(PRODUCER) != set(PARTS) or set(CATCHER) != set(PARTS):
    raise SystemExit("REFUSED: every part needs an explicit PRODUCER and CATCHER entry")
sha = lambda b: hashlib.sha256(b).hexdigest()      # noqa: E731
ap = argparse.ArgumentParser()
ap.add_argument("--lane", dest="part", required=True, choices=sorted(PARTS))
ap.add_argument("--agent-id", required=True)
ap.add_argument("--brief-sha", required=True)
ap.add_argument("--message-sha", required=True)
ap.add_argument("--expect-before", required=True)
ap.add_argument("--launched-at", required=True)
ap.add_argument("--execution", type=int, default=1)
ap.add_argument("--retry-reason")
a = ap.parse_args()
att, lane, role = PARTS[a.part]
if a.execution < 1 or (a.execution > 1) != bool(a.retry_reason):
    raise SystemExit("REFUSED: --execution must be >= 1, and --retry-reason is required exactly when it is > 1")
eid = "%s#e%d" % (att, a.execution)
prev = "%s#e%d" % (att, a.execution - 1) if a.execution > 1 else None
tag = "" if a.execution == 1 else "_e%d" % a.execution
brief = HERE / ("%s%s.md" % (BRIEFNAME[a.part], tag))
# P_ lanes (2026-12-07): build_primary_launch.py writes messages and OUTs under the scratchpad root, not john_r.
ROOT = str(Path(SCR).parent) if a.part.startswith("P_") else SCR
msg = Path(ROOT) / "john_review_msgs" / ("launch_message_%s%s.txt" % (a.part, tag))
_now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
_floor = datetime.fromtimestamp(msg.stat().st_mtime, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
if not re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", a.launched_at) or not _floor <= a.launched_at <= _now:
    raise SystemExit("REFUSED: --launched-at %s is not a measured time in [%s, %s]" % (a.launched_at, _floor, _now))
if sha(brief.read_bytes()) != a.brief_sha:
    raise SystemExit("REFUSED: the brief is not at --brief-sha")
if sha(msg.read_bytes()) != a.message_sha:
    raise SystemExit("REFUSED: the launch message is not at --message-sha")
env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
run = lambda *x: subprocess.run([sys.executable, "-B", *x], cwd=str(SP), capture_output=True, text=True,  # noqa: E731
                                encoding="utf-8", env=env)
lm = json.loads(run("campaign/_launch_message_check.py", "--book", "John", "--message", str(msg)).stdout)
if lm["verdict"] != "MATCH":
    raise SystemExit("REFUSED: the launch message no longer MATCHes: %s" % lm["gaps"])
g = json.loads(run("campaign/_inflight_pin_guard.py", "--book", "John", "--target", "John/review/" + REC.name).stdout)
if g["verdict"] != "CLEAR":
    raise SystemExit("REFUSED by pin guard: %s" % json.dumps(g)[-300:])
before = REC.read_bytes() if REC.exists() else None
if (a.expect_before == "ABSENT") != (before is None) or (before is not None and sha(before) != a.expect_before):
    raise SystemExit("REFUSED: receipts are at %s, not --expect-before"
                     % (sha(before)[:12] if before is not None else "ABSENT"))
before = before or b""
rows = [json.loads(x) for x in before.decode("utf-8").splitlines() if x.strip()]
launched = {r.get("execution_id") for r in rows if r.get("record_kind") == "launch"}
landed = {x for r in rows if lands(r) for x in (r.get("execution_id"), r.get("amends_execution_id")) if x}
if eid in launched:
    raise SystemExit("REFUSED: %s already has a launch row" % eid)
if prev and not (prev in launched and prev in landed):
    raise SystemExit("REFUSED: %s needs a launch row and a landing row before %s may launch" % (prev, eid))
now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
row = {"schema": "m8_attempt_receipt.v1", "record_kind": "launch", "attempt_id": att, "execution_id": eid,
       "execution_of": att, "execution_ordinal": a.execution, "previous_execution_id": prev, "retry_of": prev,
       "retry_reason": a.retry_reason, "book": "John",
       "lane": lane, "role": role,
       "producer": PRODUCER[a.part], "catcher": CATCHER[a.part],
       "agent": "general-purpose subagent", "agent_id": a.agent_id, "parent_agent_id": "orchestrator",
       "model": "claude-opus-5-5", "model_actual": "PENDING - read from the completion usage block", "effort": "inherited",
       "orders": "launch message file (E-62): verify the brief sha, read it whole, execute; OW-36 grant; E-13 (NT "
                 "preamble); E-19; M8-EFFICIENCY-V1",
       "launch_message": str(msg), "launch_message_sha256": a.message_sha,
       "brief": "sp_durable/" + brief.relative_to(SP).as_posix(), "brief_sha256": a.brief_sha,
       "launched_at": a.launched_at, "recorded_at": now, "outcome": "RUNNING",
       "output_dir": ROOT + "\\" + OUTDIR[a.part] + tag,
       "tokens_unit_note": "at landing record BOTH units: notification (the ceiling unit, OW-28) and spend (usage "
                           "fields, E-55)"}
after = (before + (b"" if not before or before.endswith(b"\n") else b"\n")
         + (json.dumps(row, ensure_ascii=False) + "\n").encode("utf-8"))
lock = REC.with_suffix(REC.suffix + ".lock")
fd = os.open(str(lock), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
try:
    if (REC.read_bytes() if REC.exists() else b"") != before:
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
print(json.dumps({"appended": eid, "receipts": [sha(before), sha(after)]}))
