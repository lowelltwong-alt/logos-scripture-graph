#!/usr/bin/env python3
"""Port the two writer receipt scripts onto Romans by counted replacements.

Reads (never runs) the pinned SP/John/writer_lanes/append_launch_row.py and append_landing_row.py after checking their
sha256 against the W0 brief's pins, and the Romans plan for the part spans. Every replacement must match its expected
count exactly; the generator refuses if any token of the previous book (john, John, JOHN, 1Cor, Corinth) or its scratch
path survives, and refuses CR bytes. WRITE SITES (E-67): OUT/append_launch_row.py and OUT/append_landing_row.py only
(OUT is this file's directory), each written LF-only.

usage: gen_receipt_scripts.py [--sp SP] [--plan PATH]
"""
import argparse
import hashlib
import json
import re
from pathlib import Path

OUT = Path(__file__).resolve().parent
ap = argparse.ArgumentParser()
ap.add_argument("--sp", default=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
ap.add_argument("--plan", default=None)
a = ap.parse_args()
SP = Path(a.sp)
SRC = {"append_launch_row.py": "ab00ac6c1cbc65c960068b4aab8feb07149098f091c7e928d207543f3d0f647c",
       "append_landing_row.py": "9fe37544407b542a37bb794dfee9db843cd25ed8080fee7e9c6440debabc0729"}
plan = json.loads(Path(a.plan or (SP / "Rom" / "strategy_plan_Rom.json")).read_text(encoding="utf-8"))
SPANS = {p["id"]: "%s-%s" % (p["start"], p["end"]) for p in plan["parts"]}
assert list(SPANS) == ["W%d" % i for i in range(1, 10)], SPANS
OLD_SCR = ('SCR = (r"C:\\Users\\lowel\\AppData\\Local\\Temp\\claude\\7d39b8f3c29da5d9"\n'
           '       r"\\26cf239a-a933-471d-b666-1c084000cf2e\\scratchpad\\john_w")')
NEW_SCR = 'SCR = r"C:\\Users\\lowel\\AppData\\Local\\Temp\\claude\\s\\765481833964\\scratchpad\\rom_w"'
OLD_SPANS = ('SPANS = {"W1": "1:1-1:51", "W2": "2:1-4:54", "W3": "5:1-6:71", "W4": "7:1-8:59",\n'
             '         "W5": "9:1-10:42", "W6": "11:1-12:50", "W7": "13:1-17:26", "W8": "18:1-19:42",\n'
             '         "W9": "20:1-21:25"}')
NEW_SPANS = "SPANS = " + json.dumps(SPANS) + "   # strategy_plan_Rom.json parts"
COMMON_REPS = [
    ('REC = SP / "John" / "john_writer_attempt_receipts.jsonl"',
     'REC = SP / "Rom" / "rom_writer_attempt_receipts.jsonl"', 1),
    ('"--book", "John"', '"--book", "Rom"', None),
    ('"John/" + REC.name', '"Rom/" + REC.name', None),
]
REPS = {
    "append_launch_row.py": [
        ('"""Append the launch receipt of one John writer part to SP/John/john_writer_attempt_receipts.jsonl.',
         '"""Append the launch receipt of one Romans writer part to SP/Rom/rom_writer_attempt_receipts.jsonl.', 1),
        ("Ported 2026-11-09 from 1Cor/writer_lanes/append_launch_row.py; refusal rules unchanged.",
         "Ported 2026-12-09 by gen_receipt_scripts.py (counted replacements) from the previous book's writer-lane "
         "script; refusal rules unchanged.", 1),
        ("the launch-message file and its sha256 (ledger E-62).",
         "the launch-message file (beside the brief, in writer_lanes/) and its sha256 (ledger E-62).", 1),
        ("`_launch_message_check.py --book John`", "`_launch_message_check.py --book Rom`", 1),
        (OLD_SCR, NEW_SCR, 1),
        (OLD_SPANS, NEW_SPANS, 1),
        ('"john_writer_%s_a1"', '"rom_writer_%s_a1"', 1),
        ('"John writer part %s (WEB %s)', '"Romans writer part %s (WEB %s)', 1),
        ('"this lane (John writer part %s,', '"this lane (Romans writer part %s,', 1),
        ("_validate_writer_part_john", "_validate_writer_part_rom", 1),
        ('msg = Path(SCR) / ("launch_message_%s%s.txt" % (a.part, tag))',
         'msg = HERE / ("launch_message_%s%s.txt" % (a.part, tag))', 1),
        ('"retry_reason": a.retry_reason, "book": "John",', '"retry_reason": a.retry_reason, "book": "Rom",', 1),
        ('"brief": "sp_durable/John/writer_lanes/" + brief.name', '"brief": "sp_durable/Rom/writer_lanes/" + brief.name', 1),
    ] + [(o, n, {'"--book", "John"': 2, '"John/" + REC.name': 1}.get(o, c)) for o, n, c in COMMON_REPS],
    "append_landing_row.py": [
        ('"""Append the landing receipt of one John writer execution to SP/John/john_writer_attempt_receipts.jsonl.',
         '"""Append the landing receipt of one Romans writer execution to SP/Rom/rom_writer_attempt_receipts.jsonl.', 1),
        ('record_kind "completion", book "John", an', 'record_kind "completion", book "Rom", an', 1),
        ("Ported 2026-11-09 from 1Cor/writer_lanes/append_landing_row.py; only the book and receipts path changed.",
         "Ported 2026-12-09 by gen_receipt_scripts.py (counted replacements) from the previous book's writer-lane "
         "script; only the book and receipts path changed.", 1),
        ('need = {"schema": "m8_attempt_receipt.v1", "record_kind": "completion", "book": "John"}',
         'need = {"schema": "m8_attempt_receipt.v1", "record_kind": "completion", "book": "Rom"}', 1),
    ] + [(o, n, {'"--book", "John"': 1, '"John/" + REC.name': 1}.get(o, c)) for o, n, c in COMMON_REPS],
}
LEFT = re.compile(r"john|John|JOHN|1Cor|Corinth|7d39b8f3c29da5d9")
report = {}
for name, digest in SRC.items():
    raw = (SP / "John" / "writer_lanes" / name).read_bytes()
    if hashlib.sha256(raw).hexdigest() != digest:
        raise SystemExit("REFUSED: %s is not at its pinned digest" % name)
    s = raw.decode("utf-8")
    counts = []
    for old, new, want in REPS[name]:
        got = s.count(old)
        if got != want:
            raise SystemExit("REFUSED: %s: %r matched %d times, expected %d" % (name, old[:60], got, want))
        s = s.replace(old, new)
        counts.append({"old": old[:70], "count": got})
    left = sorted(set(LEFT.findall(s)))
    if left:
        lines = [i + 1 for i, ln in enumerate(s.splitlines()) if LEFT.search(ln)]
        raise SystemExit("REFUSED: %s keeps previous-book tokens %s at lines %s" % (name, left, lines))
    data = s.encode("utf-8")
    if b"\r" in data:
        raise SystemExit("REFUSED: CR bytes in %s" % name)
    (OUT / name).write_bytes(data)
    report[name] = {"replacements": len(counts), "counts": counts, "sha256": hashlib.sha256(data).hexdigest()}
print(json.dumps(report, ensure_ascii=False, indent=1))
