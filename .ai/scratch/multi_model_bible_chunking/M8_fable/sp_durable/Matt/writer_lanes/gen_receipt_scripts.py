#!/usr/bin/env python3
"""Port the two writer receipt scripts onto Matthew by counted replacements.

Ported 2026-12-09 from Rom/writer_lanes/gen_receipt_scripts.py (lane matt_writer_tooling_w0_a1, claude-opus-5-5,
grader_fallback (OW-25)). It reads Romans' append_launch_row.py and append_landing_row.py, checks each against the
sha256 the Matthew W0 brief pins, and the Matthew plan for the part spans. Every replacement must match its expected
count exactly, or nothing is written. After the replacements, any Romans token left (Rom, Romans, ROM, rom_, _rom,
the Romans session id 765481833964, the Romans part range W1..W9) refuses the port, and so does a CR byte in a source.
The refusal rules of both scripts are unchanged: only the book, the receipts path, the scratch root, the part table and
the docstrings move.

WRITE SITES (E-67): exactly two files, <out-dir>/append_launch_row.py and <out-dir>/append_landing_row.py (out-dir
defaults to this file's directory), written LF-only after every check has passed. It reads the two Romans scripts and
the Matthew plan and writes nothing else.

usage: gen_receipt_scripts.py [--sp SP] [--src-dir DIR] [--plan FILE] [--out-dir DIR]
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
ap = argparse.ArgumentParser()
ap.add_argument("--sp", help="sp_durable (default: this file's parent's parent's parent)")
ap.add_argument("--src-dir", help="the Romans writer_lanes directory (default: SP/Rom/writer_lanes)")
ap.add_argument("--plan", help="strategy_plan_Matt.json (default: SP/Matt/strategy_plan_Matt.json)")
ap.add_argument("--out-dir", help="where the two scripts are written (default: this file's directory)")
a = ap.parse_args()
SP = Path(a.sp).resolve() if a.sp else HERE.parents[1]
SRC = Path(a.src_dir) if a.src_dir else SP / "Rom" / "writer_lanes"
OUTD = Path(a.out_dir) if a.out_dir else HERE
PINNED = {"append_launch_row.py": "3f380fdfa86a70c29e25e069c6db70d4a7ea4f6069d394aafe5c8a7f625bd6e4",
          "append_landing_row.py": "731ea029e7d7f462d9f7ab61fa691df82be005ab51030df294676889ec350578"}
plan = json.loads(Path(a.plan or (SP / "Matt" / "strategy_plan_Matt.json")).read_text(encoding="utf-8"))
spans = {p["id"]: "%s-%s" % (p["start"], p["end"]) for p in plan["parts"]}
if list(spans) != ["W%02d" % i for i in range(1, 13)]:
    raise SystemExit("REFUSED: the Matthew plan's parts are not W01..W12")
OLD_SPANS = ('SPANS = {"W1": "1:1-2:16", "W2": "2:17-3:31", "W3": "4:1-6:14", "W4": "6:15-8:17", "W5": "8:18-9:29", '
             '"W6": "9:30-11:32", "W7": "11:33-13:14", "W8": "14:1-15:21", "W9": "15:22-16:24"}   '
             '# strategy_plan_Rom.json parts')
NEW_SPANS = "SPANS = %s   # strategy_plan_Matt.json parts" % json.dumps(spans, ensure_ascii=False)
OLD_SCR = r'SCR = r"C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_w"'
NEW_SCR = r'SCR = r"C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_w"'
COMMON_REPS = [
    ('REC = SP / "Rom" / "rom_writer_attempt_receipts.jsonl"',
     'REC = SP / "Matt" / "matt_writer_attempt_receipts.jsonl"', 1),
    ('"Rom/" + REC.name', '"Matt/" + REC.name', 1),
]
REPS = {
    "append_launch_row.py": COMMON_REPS + [
        ('"""Append the launch receipt of one Romans writer part to SP/Rom/rom_writer_attempt_receipts.jsonl.',
         '"""Append the launch receipt of one Matthew writer part to SP/Matt/matt_writer_attempt_receipts.jsonl.', 1),
        ("`_launch_message_check.py --book Rom`", "`_launch_message_check.py --book Matt`", 1),
        ("usage: append_launch_row.py --part W1..W9 ", "usage: append_launch_row.py --part W01..W12 ", 1),
        (OLD_SCR, NEW_SCR, 1),
        (OLD_SPANS, NEW_SPANS, 1),
        ('"rom_writer_%s_a1"', '"matt_writer_%s_a1"', 1),
        ('"Romans writer part %s (WEB %s)', '"Matthew writer part %s (WEB %s)', 1),
        ('"this lane (Romans writer part %s,', '"this lane (Matthew writer part %s,', 1),
        ("_validate_writer_part_rom", "_validate_writer_part_matt", 1),
        ('"--book", "Rom"', '"--book", "Matt"', 2),
        ('"retry_reason": a.retry_reason, "book": "Rom",', '"retry_reason": a.retry_reason, "book": "Matt",', 1),
        ('"brief": "sp_durable/Rom/writer_lanes/" + brief.name', '"brief": "sp_durable/Matt/writer_lanes/" + brief.name',
         1),
    ],
    "append_landing_row.py": COMMON_REPS + [
        ('"""Append the landing receipt of one Romans writer execution to SP/Rom/rom_writer_attempt_receipts.jsonl.',
         '"""Append the landing receipt of one Matthew writer execution to SP/Matt/matt_writer_attempt_receipts.jsonl.',
         1),
        ('record_kind "completion", book "Rom", an', 'record_kind "completion", book "Matt", an', 1),
        ('need = {"schema": "m8_attempt_receipt.v1", "record_kind": "completion", "book": "Rom"}',
         'need = {"schema": "m8_attempt_receipt.v1", "record_kind": "completion", "book": "Matt"}', 1),
        ('"--book", "Rom"', '"--book", "Matt"', 1),
    ],
}
LEFT = re.compile(r"\bRom\b|Romans|\bROM\b|\brom_|_rom\b|765481833964|W1\.\.W9")
outs, report = {}, {}
for name, reps in REPS.items():
    raw = (SRC / name).read_bytes()
    got = hashlib.sha256(raw).hexdigest()
    if got != PINNED[name]:
        raise SystemExit("REFUSED: %s is at %s, not the pinned %s" % (name, got, PINNED[name]))
    if b"\r" in raw:
        raise SystemExit("REFUSED: %s carries a CR byte" % name)
    text = raw.decode("utf-8")
    counts = []
    for old, new, want in reps:
        n = text.count(old)
        if n != want:
            raise SystemExit("REFUSED: %s: %r matches %d times, expected %d" % (name, old[:60], n, want))
        text = text.replace(old, new)
        counts.append(n)
    left = sorted({m.group(0) for m in LEFT.finditer(text)})
    if left:
        raise SystemExit("REFUSED: %s keeps Romans tokens after the replacements: %s" % (name, left))
    outs[name] = text.encode("utf-8")
    report[name] = {"source_sha256": got, "replacements": len(reps), "matched": sum(counts),
                    "output_sha256": hashlib.sha256(outs[name]).hexdigest()}
for name, b in outs.items():
    (OUTD / name).write_bytes(b)
    if (OUTD / name).read_bytes() != b:
        raise SystemExit("REFUSED: post-write check failed on %s" % name)
print(json.dumps({"written": [str(OUTD / n) for n in outs], "files": report}, ensure_ascii=False, indent=1))
