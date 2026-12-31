#!/usr/bin/env python3
"""Generate the Acts writer-lane receipt scripts from Romans' pinned ones by counted replacement (M8_fable, OW-48).

  python -B gen_receipt_scripts.py --src-dir SP/Rom/writer_lanes --plan SP/Acts/strategy_plan_Acts.json --out DIR

Ported 2026-12-10 from Rom/writer_lanes/gen_receipt_scripts.py (lane acts_writer_tooling_w0_a1#e2, claude-opus-5-5,
grader_fallback (OW-25)). It reads Rom/writer_lanes/append_launch_row.py and append_landing_row.py, refuses unless each
is at its pinned sha256 with no CR byte, applies each replacement below and refuses unless every one matched exactly its
stated count, then refuses if any Romans token is left (the LEFT pattern: Rom or rom as a word or prefix, Romans,
Romans' session scratchpad id, OW-36, the Romans book end 16:24). The SPANS line is rebuilt from the plan's parts.

WRITE SITES (E-67): exactly two files, --out/append_launch_row.py and --out/append_landing_row.py, each written only
when absent or byte-identical (create-only). Nothing else.
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

SRC = {"append_launch_row.py": "3f380fdfa86a70c29e25e069c6db70d4a7ea4f6069d394aafe5c8a7f625bd6e4",
       "append_landing_row.py": "731ea029e7d7f462d9f7ab61fa691df82be005ab51030df294676889ec350578"}
COMMON = [("Ported 2026-12-09", "Ported 2026-12-10", 1),
          ("SP/Rom/rom_writer_attempt_receipts.jsonl", "SP/Acts/acts_writer_attempt_receipts.jsonl", 1),
          ('SP / "Rom" / "rom_writer_attempt_receipts.jsonl"', 'SP / "Acts" / "acts_writer_attempt_receipts.jsonl"', 1),
          ('"Rom/" + REC.name', '"Acts/" + REC.name', 1)]
REPS = {"append_launch_row.py": COMMON + [
    ("one Romans writer part", "one Acts writer part", 1),
    ("OW-36", "OW-48", 2),
    ("`_launch_message_check.py --book Rom`", "`_launch_message_check.py --book Acts`", 1),
    ("--part W1..W9", "--part W01..W12", 1),
    (r"\765481833964\scratchpad\rom_w", r"\390119292798\scratchpad\acts_w", 1),
    ('"rom_writer_%s_a1"', '"acts_writer_%s_a1"', 1),
    ('"Romans writer part %s (WEB %s)', '"Acts writer part %s (WEB %s)', 1),
    ("this lane (Romans writer part %s", "this lane (Acts writer part %s", 1),
    ("_validate_writer_part_rom", "_validate_writer_part_acts", 1),
    ('"--book", "Rom"', '"--book", "Acts"', 2),
    ('"book": "Rom"', '"book": "Acts"', 1),
    ('"sp_durable/Rom/writer_lanes/"', '"sp_durable/Acts/writer_lanes/"', 1)],
    "append_landing_row.py": COMMON + [
    ("one Romans writer execution", "one Acts writer execution", 1),
    ('book "Rom"', 'book "Acts"', 1),
    ('"book": "Rom"', '"book": "Acts"', 1),
    ('"--book", "Rom"', '"--book", "Acts"', 1)]}
SPANS_LINE = re.compile(r'^SPANS = \{"W1": [^\n]*$', re.M)
LEFT = re.compile(r"(?<![A-Za-z])(?:Rom|rom)(?![a-z])|Romans|765481833964|OW-36|16:24")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src-dir", required=True)
    ap.add_argument("--plan", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    plan = json.loads(Path(a.plan).read_text(encoding="utf-8"))
    spans = {p["id"]: "%s-%s" % (p["start"], p["end"]) for p in plan["parts"]}
    if sorted(spans) != ["W%02d" % i for i in range(1, 13)]:
        raise SystemExit("REFUSED: the plan's parts are not W01..W12")
    new_spans = "SPANS = %s   # strategy_plan_Acts.json parts, W01-W12" % json.dumps(spans)
    report = {}
    for name, digest in SRC.items():
        b = (Path(a.src_dir) / name).read_bytes()
        if hashlib.sha256(b).hexdigest() != digest or b"\r" in b:
            raise SystemExit("REFUSED: %s is not at its pinned digest, or holds CR bytes" % name)
        t = b.decode("utf-8")
        counts = []
        for old, new, n in REPS[name]:
            got = t.count(old)
            if got != n:
                raise SystemExit("REFUSED: %s: %r occurs %d times, expected %d" % (name, old, got, n))
            t = t.replace(old, new)
            counts.append([old, n])
        if name == "append_launch_row.py":
            t, n = SPANS_LINE.subn(lambda m: new_spans, t)
            if n != 1:
                raise SystemExit("REFUSED: the SPANS line occurs %d times, expected 1" % n)
            counts.append(["SPANS line", 1])
        left = sorted({m.group(0) for m in LEFT.finditer(t)})
        if left:
            raise SystemExit("REFUSED: %s keeps Romans tokens %s" % (name, left))
        out = Path(a.out) / name
        data = t.encode("utf-8")
        if out.exists() and out.read_bytes() != data:
            raise SystemExit("REFUSED: %s exists and differs" % out)
        out.write_bytes(data)
        report[name] = {"src_sha256": digest, "out_sha256": hashlib.sha256(data).hexdigest(), "replacements": counts}
    print(json.dumps(report, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
