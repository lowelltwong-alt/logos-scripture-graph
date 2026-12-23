#!/usr/bin/env python3
"""Port the two writer receipt scripts onto Hebrews by counted replacements.

Reads (never runs) the pinned SP/Rom/writer_lanes/append_launch_row.py and append_landing_row.py after checking their
sha256 against the W0 brief's pins, and the Hebrews plan for the part spans (W1..W8). Every replacement must match its
expected count exactly; the generator refuses if any token of the previous book (Rom, Romans, rom_, _rom, ROM, its
scratch session 765481833964) or of the book before it (john, John, JOHN, 1Cor, Corinth) survives, and refuses CR
bytes. Target receipts file of the generated scripts: SP/Heb/heb_writer_attempt_receipts.jsonl. WRITE SITES (E-67):
OUT/append_launch_row.py and OUT/append_landing_row.py only (OUT is this file's directory), each written LF-only.
Ported 2026-12-09 from Rom/writer_lanes/gen_receipt_scripts.py (lane heb_writer_tooling_w0_a1, claude-opus-5-5,
grader_fallback (OW-25)).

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
SRC = {"append_launch_row.py": "3f380fdfa86a70c29e25e069c6db70d4a7ea4f6069d394aafe5c8a7f625bd6e4",
       "append_landing_row.py": "731ea029e7d7f462d9f7ab61fa691df82be005ab51030df294676889ec350578"}
plan = json.loads(Path(a.plan or (SP / "Heb" / "strategy_plan_Heb.json")).read_text(encoding="utf-8"))
SPANS = {p["id"]: "%s-%s" % (p["start"], p["end"]) for p in plan["parts"]}
assert list(SPANS) == ["W%d" % i for i in range(1, 9)], SPANS
OLD_SCR = 'SCR = r"C:\\Users\\lowel\\AppData\\Local\\Temp\\claude\\s\\765481833964\\scratchpad\\rom_w"'
NEW_SCR = ('SCR = r"C:\\Users\\lowel\\AppData\\Local\\Temp\\claude\\s\\768519703158\\scratchpad\\heb_w"'
           '   # = build_writer_launch.SCR')
OLD_SPANS = ('SPANS = {"W1": "1:1-2:16", "W2": "2:17-3:31", "W3": "4:1-6:14", "W4": "6:15-8:17", "W5": "8:18-9:29", '
             '"W6": "9:30-11:32", "W7": "11:33-13:14", "W8": "14:1-15:21", "W9": "15:22-16:24"}   '
             '# strategy_plan_Rom.json parts')
NEW_SPANS = "SPANS = " + json.dumps(SPANS) + "   # strategy_plan_Heb.json parts"
COMMON_REPS = [
    ('REC = SP / "Rom" / "rom_writer_attempt_receipts.jsonl"',
     'REC = SP / "Heb" / "heb_writer_attempt_receipts.jsonl"', 1),
    ('"--book", "Rom"', '"--book", "Heb"', None),
    ('"Rom/" + REC.name', '"Heb/" + REC.name', 1),
]
REPS = {
    "append_launch_row.py": [
        ('"""Append the launch receipt of one Romans writer part to SP/Rom/rom_writer_attempt_receipts.jsonl.',
         '"""Append the launch receipt of one Hebrews writer part to SP/Heb/heb_writer_attempt_receipts.jsonl.', 1),
        ("`_launch_message_check.py --book Rom`", "`_launch_message_check.py --book Heb`", 1),
        ("usage: append_launch_row.py --part W1..W9 ", "usage: append_launch_row.py --part W1..W8 ", 1),
        (OLD_SCR, NEW_SCR, 1),
        (OLD_SPANS, NEW_SPANS, 1),
        ('"rom_writer_%s_a1"', '"heb_writer_%s_a1"', 1),
        ('"Romans writer part %s (WEB %s)', '"Hebrews writer part %s (WEB %s)', 1),
        ('"this lane (Romans writer part %s,', '"this lane (Hebrews writer part %s,', 1),
        ("_validate_writer_part_rom", "_validate_writer_part_heb", 1),
        ('"retry_reason": a.retry_reason, "book": "Rom",', '"retry_reason": a.retry_reason, "book": "Heb",', 1),
        ('"brief": "sp_durable/Rom/writer_lanes/" + brief.name', '"brief": "sp_durable/Heb/writer_lanes/" + brief.name', 1),
    ] + [(o, n, {'"--book", "Rom"': 2}.get(o, c)) for o, n, c in COMMON_REPS],
    "append_landing_row.py": [
        ('"""Append the landing receipt of one Romans writer execution to SP/Rom/rom_writer_attempt_receipts.jsonl.',
         '"""Append the landing receipt of one Hebrews writer execution to SP/Heb/heb_writer_attempt_receipts.jsonl.', 1),
        ('record_kind "completion", book "Rom", an', 'record_kind "completion", book "Heb", an', 1),
        ('need = {"schema": "m8_attempt_receipt.v1", "record_kind": "completion", "book": "Rom"}',
         'need = {"schema": "m8_attempt_receipt.v1", "record_kind": "completion", "book": "Heb"}', 1),
    ] + [(o, n, {'"--book", "Rom"': 1}.get(o, c)) for o, n, c in COMMON_REPS],
}
LEFT = re.compile(r"\b[Rr]om(?:ans)?\b|\bROM\b|\brom_|_rom\b|765481833964|john|John|JOHN|1Cor|Corinth")
report = {}
for name, digest in SRC.items():
    raw = (SP / "Rom" / "writer_lanes" / name).read_bytes()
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
