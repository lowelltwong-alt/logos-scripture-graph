#!/usr/bin/env python3
"""Append the launch receipt of one Romans review-round lane to SP/Rom/rom_review_attempt_receipts.jsonl.

R2 (2026-12-09, attempt rom_review_tooling_r2_a1, claude-opus-5-5, grader_fallback (OW-25)), under the owner's third
answer of 2026-12-09 (owner_answers_2026-12-09c.md: lens L2 on Fable), changed: LENS_MODEL["L2"] = "fable";
FABLE_CHECK_LANES (L2 only) joins the tables compared at load with the builder's (E-92); the model-line check counts four
marks (the OW-25 sentence, the BOSS line, the FABLE_CHECK line naming this lane, and any Fable line) and needs exactly
the lane's own kind: OPUS for L1, FIXUP and RC (a Fable line of either kind on them is refused), FABLE_CHECK for the
lanes in FABLE_CHECK_LANES only, i.e. L2 (the OW-25 sentence or a BOSS line on L2 is refused), FABLE_BOSS for the BOSS
lanes; a FABLE_CHECK line must also cite owner_answers_2026-12-09c.md, and every Fable line cites
owner_answers_2026-12-09b.md as before; the producer field names the check role for L2. Everything else is R1's.

R1 (2026-12-09, attempt rom_review_tooling_r1_a1, claude-opus-5-5, grader_fallback (OW-25)) changed: the lanes TB (the
class BOSS, scope BOOK, no --part) and PBB (the batched part BOSS, --part A|B) are recorded, both on claude-fable-5-2;
BATCHES joins the tables compared at load with build_review_launch.py's (E-92); --part takes W1..W9 or a batch, and a
batch is accepted for PBB only, a part for the per-part lanes only; ROLE and CATCHER carry TB and PBB; and a Fable
launch message must also cite the owner's second answer file (owner_answers_2026-12-09b.md), as the builder's R1 Fable
boss line does. Everything else is R0's, unchanged.

Ported 2026-12-09 by lane rom_review_tooling_r0_a1 (claude-opus-5-5, grader_fallback (OW-25)) from
SP/Rev/review/append_review_launch_row.py (sha256 da89c1189...), on the receipt form of ../writer_lanes/append_launch_row.py:
schema m8_attempt_receipt.v1, record_kind "launch", plus the launch-message file and its sha256 (E-62). The lane's
runtime id goes in agent_id, never in parent_agent_id, which holds "orchestrator" (E-63). Changed from Revelation: the
receipts file sits in SP/Rom/ (the R0 brief), not in review/; the lanes are L1, L2, PB, PB2, FIXUP, RC and BB (no L1F,
no L3; BB takes no --part); the model is claude-fable-5-2 for the BOSS lanes by the owner's answer of 2026-12-09 and
claude-opus-5-5 (grader_fallback, OW-25) for the rest, and the message's model sentence is checked against it; the
OW-42/OW-44 wording and the Fable weekly-percentage note are dropped (Revelation's only). It refuses unless:
  - AT LOAD (E-92): this recorder's own tables (SCR, PARTS, BOOK_SCOPES, LANE_TOKENS, ATTEMPT_FMT, LENS_MODEL) equal
    build_review_launch.py's, read beside this file by ast and never run, so the attempt id it records is the one the
    builder put in the brief;
  - --launched-at is a measured ISO time (the prelaunch gate's), no earlier than the message file and no later than now;
  - the brief is at --brief-sha, and the message file is at --message-sha, still MATCHes
    `_launch_message_check.py --book Rom`, and carries the model sentence of the lane's model;
  - the pin guard is CLEAR on the receipts file, and the receipts file is at --expect-before (ABSENT for the first row,
    which creates the file);
  - the execution has no launch row yet; for --execution N > 1, execution N-1 has a launch row AND a landing row;
  - FIXUP (OW-40): --execution 1 only, and no receipt row of any kind for the part's FIXUP attempt.
It appends under an exclusive lock with an atomic replace and a post-write check.
WRITE SITES (E-67): the receipts file, and beside it <receipts>.lock (created exclusively, removed at exit) and
<receipts>.tmp (written, then replaced into the receipts file). Nothing else.

usage: append_review_launch_row.py --lane LANE [--part W1..W9|A|B] --agent-id ID --brief-sha SHA --message-sha SHA
                                   --expect-before SHA|ABSENT --launched-at ISO [--execution N --retry-reason TEXT]
"""
import argparse
import ast
import hashlib
import json
import os
import re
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
FABLE_CHECK_LANES = ["L2"]   # R2: the check lanes on Fable (the owner's third answer of 2026-12-09); compared at load
MINE = {"SCR": SCR, "PARTS": PARTS, "BOOK_SCOPES": BOOK_SCOPES, "BATCHES": BATCHES, "LANE_TOKENS": LANE_TOKENS,
        "ATTEMPT_FMT": ATTEMPT_FMT, "LENS_MODEL": LENS_MODEL, "FABLE_CHECK_LANES": FABLE_CHECK_LANES}
_B = {}
for _n in ast.parse((HERE / "build_review_launch.py").read_text(encoding="utf-8")).body:
    if isinstance(_n, ast.Assign) and isinstance(_n.targets[0], ast.Name) and _n.targets[0].id in MINE:
        _B[_n.targets[0].id] = ast.literal_eval(_n.value)
_diff = sorted(k for k in MINE if _B.get(k) != MINE[k])
if _diff:
    raise SystemExit("REFUSED: this recorder's %s differ from build_review_launch.py's (E-92)" % ", ".join(_diff))
MODEL_ID = {"opus": "claude-opus-5-5", "fable": "claude-fable-5-2"}
OPUS_SENTENCE = "Every role runs on claude-opus-5-5, as a recorded grader_fallback (OW-25)."
FABLE_MARK = "This lane runs on claude-fable-5-2 as the BOSS, by the owner's answer of 2026-12-09"
FABLE_MARK_B = "owner_answers_2026-12-09b.md sha256 "     # R1: the Fable boss line cites the second answer file too
# R2: the FABLE_CHECK line (a lens on Fable, by the owner's third answer), the third answer file it cites, and the words
# every Fable line opens with.
FABLE_CHECK_MARK = "This lane runs on claude-fable-5-2 as a blind CHECKER (lens %s), by the owner's answer of 2026-12-09"
FABLE_MARK_C = "owner_answers_2026-12-09c.md sha256 "
FABLE_ANY = "This lane runs on claude-fable-5-2"
PRODUCER = {"OPUS": "claude-opus-5-5 on grader_fallback, OW-25",
            "FABLE_BOSS": "claude-fable-5-2 as the BOSS by the owner's answer of 2026-12-09",
            "FABLE_CHECK": "claude-fable-5-2 as a blind CHECKER by the owner's third answer of 2026-12-09"}
ROLE = {"L1": "Romans review lens L1, literary form (devices, argument moves and scenes first), blind, on part %s",
        "L2": "Romans review lens L2, original language (RP and its differences from SBLGNT first, then the lexical "
              "layer), blind, on part %s",
        "PB": "Romans BOSS ruling, round 1, on part %s: ACCEPT, ACCEPT_WITH_CORRECTIONS or FIXUP",
        "PB2": "Romans BOSS ruling, round 2, on part %s's FIXUP rows: ACCEPT or ACCEPT_WITH_CORRECTIONS",
        "FIXUP": "Romans writer re-execution on part %s under the BOSS's FIXUP orders (OW-40: the part's only one)",
        "RC": "Romans blind confirm of an orchestrator byte fix on part %s (OW-40)",
        "BB": "Romans whole-book BOSS on scope %s, before the close: RULED or OWNER per question",
        "TB": "Romans class BOSS on scope %s: class-level rulings on recurring questions, never row by row or per part",
        "PBB": "Romans batched part BOSS, round 1, on batch %s: one ACCEPT, ACCEPT_WITH_CORRECTIONS or FIXUP ruling "
               "per part"}
CATCHER = {"L1": "the BOSS lane PB, which rules on every finding; Fable at the campaign-end review (OW-28)",
           "L2": "the BOSS lane PB, which rules on every finding; Fable at the campaign-end review (OW-28)",
           "PB": "the orchestrator's applier (exact match and digest) and the writer validator; Fable at the campaign end",
           "PB2": "the orchestrator's applier (exact match and digest) and the writer validator; Fable at the campaign end",
           "FIXUP": "the BOSS lane PB2 on the FIXUP rows; the orchestrator's re-run of the part validator and suite",
           "RC": "the orchestrator's landing check; Fable at the campaign-end review (OW-28)",
           "BB": "the owner for every OWNER verdict; the orchestrator's close gate; Fable at the campaign-end review",
           "TB": "the batched part BOSSes (PBB), which apply its class rulings to the rows; the owner for every OWNER "
                 "tooling ruling; Fable at the campaign-end review (OW-28)",
           "PBB": "the orchestrator's applier (exact match and digest) and the writer validator, per part; Fable at the "
                  "campaign end"}
sha = lambda b: hashlib.sha256(b).hexdigest()      # noqa: E731
ap = argparse.ArgumentParser()
ap.add_argument("--lane", required=True, choices=LANE_TOKENS)
ap.add_argument("--part", choices=PARTS + list(BATCHES))
ap.add_argument("--agent-id", required=True)
ap.add_argument("--brief-sha", required=True)
ap.add_argument("--message-sha", required=True)
ap.add_argument("--expect-before", required=True)
ap.add_argument("--launched-at", required=True)
ap.add_argument("--execution", type=int, default=1)
ap.add_argument("--retry-reason")
a = ap.parse_args()
if a.lane in ("BB", "TB"):
    if a.part:
        raise SystemExit("REFUSED: %s takes no --part" % a.lane)
    scope = "BOOK"
elif not a.part:
    raise SystemExit("REFUSED: %s takes --part" % a.lane)
elif (a.lane == "PBB") != (a.part in BATCHES):
    raise SystemExit("REFUSED: PBB takes --part %s and every other lane a part W1..W9" % "|".join(BATCHES))
else:
    scope = a.part
if a.execution < 1 or (a.execution > 1) != bool(a.retry_reason):
    raise SystemExit("REFUSED: --execution must be >= 1, and --retry-reason is required exactly when it is > 1")
if a.lane == "FIXUP" and a.execution > 1:
    raise SystemExit("REFUSED: OW-40 allows one FIXUP execution per part")
att = ATTEMPT_FMT % (a.lane.lower(), scope.lower())
eid = "%s#e%d" % (att, a.execution)
prev = "%s#e%d" % (att, a.execution - 1) if a.execution > 1 else None
tag = "" if a.execution == 1 else "_e%d" % a.execution
brief = HERE / ("BRIEF_%s_%s%s.md" % (a.lane, scope, tag))
msg = HERE / ("launch_message_%s_%s%s.txt" % (a.lane, scope, tag))
_now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
_floor = datetime.fromtimestamp(msg.stat().st_mtime, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
if not re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", a.launched_at) or not _floor <= a.launched_at <= _now:
    raise SystemExit("REFUSED: --launched-at %s is not a measured time in [%s, %s]" % (a.launched_at, _floor, _now))
if sha(brief.read_bytes()) != a.brief_sha:
    raise SystemExit("REFUSED: the brief is not at --brief-sha")
mb = msg.read_bytes()
if sha(mb) != a.message_sha:
    raise SystemExit("REFUSED: the launch message is not at --message-sha")
model = LENS_MODEL[a.lane]
kind = "OPUS" if model == "opus" else ("FABLE_CHECK" if a.lane in FABLE_CHECK_LANES else "FABLE_BOSS")   # R2
mt = mb.decode("utf-8")
_have = (mt.count(OPUS_SENTENCE), mt.count(FABLE_MARK), mt.count(FABLE_CHECK_MARK % a.lane), mt.count(FABLE_ANY))
_want = {"OPUS": (1, 0, 0, 0), "FABLE_BOSS": (0, 1, 0, 1), "FABLE_CHECK": (0, 0, 1, 1)}[kind]
if _have != _want:
    raise SystemExit("REFUSED: the launch message's model sentence does not name %s as its %s line (counts of the OW-25 "
                     "sentence, the BOSS line, the FABLE_CHECK line of %s and any Fable line: %s; need %s)"
                     % (MODEL_ID[model], kind, a.lane, _have, _want))
if kind == "OPUS" and "claude-fable-5-2" in mt:   # R2C1: no Fable model name of any wording on an Opus lane
    raise SystemExit("REFUSED: the launch message of Opus lane %s names claude-fable-5-2" % a.lane)
if model == "fable" and FABLE_MARK_B not in mt:
    raise SystemExit("REFUSED: the launch message's Fable boss line does not cite owner_answers_2026-12-09b.md (R1)")
if kind == "FABLE_CHECK" and FABLE_MARK_C not in mt:
    raise SystemExit("REFUSED: the launch message's FABLE_CHECK line does not cite owner_answers_2026-12-09c.md (R2)")
env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
run = lambda *x: subprocess.run([sys.executable, "-B", *x], cwd=str(SP), capture_output=True, text=True,  # noqa: E731
                                encoding="utf-8", env=env)
lm = json.loads(run("campaign/_launch_message_check.py", "--book", "Rom", "--message", str(msg)).stdout)
if lm["verdict"] != "MATCH":
    raise SystemExit("REFUSED: the launch message no longer MATCHes: %s" % lm["gaps"])
g = json.loads(run("campaign/_inflight_pin_guard.py", "--book", "Rom", "--target", "Rom/" + REC.name).stdout)
if g["verdict"] != "CLEAR":
    raise SystemExit("REFUSED by pin guard: %s" % json.dumps(g)[-300:])
try:
    before = REC.read_bytes()        # opened by its exact path; no existence check (E-19)
except FileNotFoundError:
    before = None
if (a.expect_before == "ABSENT") != (before is None) or (before is not None and sha(before) != a.expect_before):
    raise SystemExit("REFUSED: receipts are at %s, not --expect-before"
                     % (sha(before)[:12] if before is not None else "ABSENT"))
before = before or b""
if b"\r" in before:
    raise SystemExit("REFUSED: CR bytes in the receipts")
rows = [json.loads(x) for x in before.decode("utf-8").splitlines() if x.strip()]
launched = {r.get("execution_id") for r in rows if r.get("record_kind") == "launch"}
landed = {x for r in rows if lands(r) for x in (r.get("execution_id"), r.get("amends_execution_id")) if x}
if eid in launched:
    raise SystemExit("REFUSED: %s already has a launch row" % eid)
if a.lane == "FIXUP" and any(att in (r.get("attempt_id"), str(r.get("execution_id") or "").split("#")[0],
                                     str(r.get("amends_execution_id") or "").split("#")[0]) for r in rows):
    raise SystemExit("REFUSED: %s already has a receipt row; OW-40 allows one FIXUP execution per part" % att)
if prev and not (prev in launched and prev in landed):
    raise SystemExit("REFUSED: %s needs a launch row and a landing row before %s may launch" % (prev, eid))
row = {"schema": "m8_attempt_receipt.v1", "record_kind": "launch", "attempt_id": att, "execution_id": eid,
       "execution_of": att, "execution_ordinal": a.execution, "previous_execution_id": prev, "retry_of": prev,
       "retry_reason": a.retry_reason, "book": "Rom", "lane": "review_%s_%s" % (a.lane, scope),
       "role": ROLE[a.lane] % scope + ". Writes in OUT only",
       "producer": "this lane (%s, %s)" % (a.lane, PRODUCER[kind]),
       "catcher": CATCHER[a.lane],
       "agent": "general-purpose subagent", "agent_id": a.agent_id, "parent_agent_id": "orchestrator",
       "model": MODEL_ID[model],
       "model_actual": "PENDING - read from the completion usage block", "effort": "inherited",
       "orders": "launch message file (E-62): verify the brief sha, read it whole, execute; OW-36 grant; model "
                 "sentence per the owner's answer of 2026-12-09; E-13 (NT preamble); E-19; M8-EFFICIENCY-V1",
       "launch_message": str(msg), "launch_message_sha256": a.message_sha,
       "brief": "sp_durable/Rom/review/" + brief.name, "brief_sha256": a.brief_sha,
       "launched_at": a.launched_at, "recorded_at": _now, "outcome": "RUNNING",
       "output_dir": SCR + "\\lane_%s_%s%s" % (a.lane, scope, tag),
       "tokens_unit_note": "at landing record BOTH units: notification (the ceiling unit, OW-28) and spend (usage "
                           "fields, E-55)"}
after = (before + (b"" if not before or before.endswith(b"\n") else b"\n")
         + (json.dumps(row, ensure_ascii=False) + "\n").encode("utf-8"))
lock = REC.with_suffix(REC.suffix + ".lock")
fd = os.open(str(lock), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
try:
    try:
        now_b = REC.read_bytes()
    except FileNotFoundError:
        now_b = b""
    if now_b != before:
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
print(json.dumps({"appended": eid, "model": row["model"], "receipts": [sha(before), sha(after)]}))
