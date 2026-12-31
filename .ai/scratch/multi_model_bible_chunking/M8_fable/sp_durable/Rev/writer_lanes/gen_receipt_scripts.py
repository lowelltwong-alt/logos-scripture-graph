#!/usr/bin/env python3
"""Generate Revelation's writer-lane receipt scripts from Romans' by counted replacements.

  python -B gen_receipt_scripts.py --src-dir SP/Rom/writer_lanes --plan SP/Rev/strategy_plan_Rev.json --out-dir DIR

WRITE SITES (E-67): exactly two files, DIR/append_launch_row.py and DIR/append_landing_row.py (LF only). It reads the two
Romans scripts (refusing unless each is at its pinned sha256) and the Revelation plan, and writes nothing else.

Every replacement names the exact text it replaces and the exact number of times that text must occur; a count that
differs is a refusal, and so is any Romans token left in the output (Rom, Romans, rom_, _rom, rom_w, the Romans
session id, W1..W9). Two edits add behaviour, both disclosed in the scripts' docstrings: each script refuses when its
attempt ids, its parts or its OUT root differ from build_writer_launch.py's (read beside it by ast, never run), and the
launch script's SPANS line is regenerated from strategy_plan_Rev.json's parts.
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
SRC_SHA = {"append_launch_row.py": "3f380fdfa86a70c29e25e069c6db70d4a7ea4f6069d394aafe5c8a7f625bd6e4",
           "append_landing_row.py": "731ea029e7d7f462d9f7ab61fa691df82be005ab51030df294676889ec350578"}
ROMANS_LEFT = re.compile(r"\bRom\b|\bRomans\b|\brom_|_rom\b|\brom_w\b|765481833964|W1\.\.W9")
SCR_REV = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_w"
GUARD = '''# Added for Revelation (gen_receipt_scripts.py): the recorder's attempt ids, parts and writer OUT root must equal the
# builder's, read from build_writer_launch.py beside this file by ast (never run).
import ast  # noqa: E402
_B = {}
for _n in ast.parse((HERE / "build_writer_launch.py").read_text(encoding="utf-8")).body:
    if isinstance(_n, ast.Assign) and isinstance(_n.targets[0], ast.Name) and _n.targets[0].id in ("ATTEMPT_FMT", "PARTS",
                                                                                                    "SCR"):
        _B[_n.targets[0].id] = ast.literal_eval(_n.value.args[0] if isinstance(_n.value, ast.Call) else _n.value)
if sorted(_B) != ["ATTEMPT_FMT", "PARTS", "SCR"]:
    raise SystemExit("REFUSED: build_writer_launch.py no longer defines ATTEMPT_FMT, PARTS and SCR as literals")
'''
WRITE_SITES = ("WRITE SITES (E-67): the receipts file, and beside it <receipts file>.lock (created exclusively, "
               "removed at exit) and\n<receipts file>.tmp (written, then replaced into the receipts file). It writes "
               "no other file itself.\n")
LAUNCH_GUARD_CHECK = '''if (sorted(PARTS) != sorted(_B["PARTS"]) or any(PARTS[p][0] != _B["ATTEMPT_FMT"] % p for p in PARTS)
        or _B["SCR"] != SCR):
    raise SystemExit("REFUSED: this recorder's attempt ids, parts or OUT root differ from build_writer_launch.py's")
'''
LANDING_GUARD_CHECK = '''if row.get("attempt_id") not in {_B["ATTEMPT_FMT"] % p for p in _B["PARTS"]}:
    raise SystemExit("REFUSED: attempt_id %r is not one build_writer_launch.py builds" % row.get("attempt_id"))
'''


def spans_line(plan):
    parts = plan["parts"]
    return ("SPANS = {%s}   # strategy_plan_Rev.json parts"
            % ", ".join('"%s": "%s-%s"' % (p["id"], p["start"], p["end"]) for p in parts))


def launch_edits(spans):
    return [
        ("Append the launch receipt of one Romans writer part to SP/Rom/rom_writer_attempt_receipts.jsonl.",
         "Append the launch receipt of one Revelation writer part to SP/Rev/rev_writer_attempt_receipts.jsonl.", 1),
        ("  - the execution has no launch row yet;\n",
         "  - the execution has no launch row yet;\n  - its attempt ids, parts and OUT root equal build_writer_launch.py's "
         "(read by ast; added for Revelation);\n", 1),
        ("`_launch_message_check.py --book Rom`", "`_launch_message_check.py --book Rev`", 1),
        ("It appends under an exclusive lock with an atomic replace and a post-write check.\n",
         "It appends under an exclusive lock with an atomic replace and a post-write check.\n" + WRITE_SITES, 1),
        ("--part W1..W9", "--part W1..W10", 1),
        ('REC = SP / "Rom" / "rom_writer_attempt_receipts.jsonl"',
         'REC = SP / "Rev" / "rev_writer_attempt_receipts.jsonl"', 1),
        (r'SCR = r"C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_w"', 'SCR = r"%s"' % SCR_REV, 1),
        (None, spans, 1),   # the SPANS line, matched by its prefix below
        ('PARTS = {p: ("rom_writer_%s_a1" % p,', 'PARTS = {p: ("rev_writer_%s_a1" % p,', 1),
        ('"Romans writer part %s (WEB %s)', '"Revelation writer part %s (WEB %s)', 1),
        ("(Romans writer part %s, claude-opus-5-5 on grader_fallback, OW-25)",
         "(Revelation writer part %s, claude-opus-5-5 as bounded build work checked by Fable, OW-42)", 1),
        ("_validate_writer_part_rom and the suite; the \"\n               \"two blind row-review lanes (OW-19)",
         "_validate_writer_part_rev and the suite; the \"\n               \"two blind Fable row-review lanes (OW-19, OW-42)", 1),
        ('    raise SystemExit("REFUSED: every part needs an explicit PRODUCER and CATCHER entry")\n',
         '    raise SystemExit("REFUSED: every part needs an explicit PRODUCER and CATCHER entry")\n' + GUARD
         + LAUNCH_GUARD_CHECK, 1),
        ('"--book", "Rom"', '"--book", "Rev"', 2),
        ('"Rom/" + REC.name', '"Rev/" + REC.name', 1),
        ('"book": "Rom"', '"book": "Rev"', 1),
        ('"sp_durable/Rom/writer_lanes/"', '"sp_durable/Rev/writer_lanes/"', 1),
    ]


LANDING_EDITS = [
    ("Append the landing receipt of one Romans writer execution to SP/Rom/rom_writer_attempt_receipts.jsonl.",
     "Append the landing receipt of one Revelation writer execution to SP/Rev/rev_writer_attempt_receipts.jsonl.", 1),
    ('book "Rom", an\n    amends_execution_id, an attempt_id matching that execution,',
     'book "Rev", an\n    amends_execution_id, an attempt_id matching that execution and built by build_writer_launch.py '
     '(read by ast;\n    added for Revelation),', 1),
    ('REC = SP / "Rom" / "rom_writer_attempt_receipts.jsonl"\n',
     'REC = SP / "Rev" / "rev_writer_attempt_receipts.jsonl"\n' + GUARD, 1),
    ('"book": "Rom"}', '"book": "Rev"}', 1),
    ("It stamps recorded_at, then appends under an exclusive lock with an atomic replace and a post-write check.\n",
     "It stamps recorded_at, then appends under an exclusive lock with an atomic replace and a post-write check.\n"
     + WRITE_SITES, 1),
    ('    raise SystemExit("REFUSED: the row is malformed (%s)" % (bad or "amends_execution_id/attempt_id/outcome"))\n',
     '    raise SystemExit("REFUSED: the row is malformed (%s)" % (bad or "amends_execution_id/attempt_id/outcome"))\n'
     + LANDING_GUARD_CHECK, 1),
    ('"--book", "Rom"', '"--book", "Rev"', 1),
    ('"Rom/" + REC.name', '"Rev/" + REC.name', 1),
]


def apply(name, text, edits):
    counts = []
    for old, new, n in edits:
        if old is None:   # the SPANS line: exactly one line opening "SPANS = {"
            lines = [x for x in text.split("\n") if x.startswith("SPANS = {")]
            if len(lines) != n:
                raise SystemExit("REFUSED: %s: the SPANS line occurs %d times, not %d" % (name, len(lines), n))
            old = lines[0]
        got = text.count(old)
        if got != n:
            raise SystemExit("REFUSED: %s: %r occurs %d times, not %d" % (name, old[:60], got, n))
        text = text.replace(old, new)
        counts.append({"old": old[:70], "expected": n, "found": got})
    left = sorted(set(m.group(0) for m in ROMANS_LEFT.finditer(text)))
    if left:
        raise SystemExit("REFUSED: %s: Romans tokens left after the replacements: %s" % (name, left))
    return text, counts


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src-dir", required=True)
    ap.add_argument("--plan", required=True)
    ap.add_argument("--out-dir", required=True)
    a = ap.parse_args()
    src = Path(a.src_dir)
    plan = json.loads(Path(a.plan).read_text(encoding="utf-8"))
    if [p["id"] for p in plan["parts"]] != ["W%d" % i for i in range(1, 11)]:
        raise SystemExit("REFUSED: the plan's parts are not W1..W10")
    report = {}
    for name, edits in (("append_launch_row.py", launch_edits(spans_line(plan))), ("append_landing_row.py", LANDING_EDITS)):
        b = (src / name).read_bytes()
        if hashlib.sha256(b).hexdigest() != SRC_SHA[name]:
            raise SystemExit("REFUSED: %s is not at its pinned sha256" % name)
        text, counts = apply(name, b.decode("utf-8"), edits)
        out = Path(a.out_dir) / name
        data = text.encode("utf-8")
        if b"\r" in data:
            raise SystemExit("REFUSED: %s would carry a CR" % name)
        compile(text, name, "exec")
        out.write_bytes(data)
        report[name] = {"replacements": len(counts), "all_counts_match": True, "sha256": hashlib.sha256(data).hexdigest(),
                        "romans_tokens_left": 0, "counts": counts}
    print(json.dumps(report, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
