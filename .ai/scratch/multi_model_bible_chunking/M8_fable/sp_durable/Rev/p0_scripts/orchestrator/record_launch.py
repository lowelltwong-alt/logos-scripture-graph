"""Record a launch row with no typed digest or time (E-94; OW-43 a recurrence control).
Every digest and the launch time are read byte-for-byte from the prelaunch gate's own output file; the receipts'
expect-before is computed here. The installed recorder then re-checks the brief and message digests against the
files on disk. Any hex-looking argument is refused.
usage: record_launch.py --kind phase0|writer|review --lane L [--part P] --agent-id ID --gate-file GATE_OUTPUT [--dry-run]"""
import argparse
import hashlib
import re
import subprocess
import sys
from pathlib import Path

SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
KINDS = {
    "phase0": (SP / "Rev/phase0_lanes", "append_launch_row.py", SP / "Rev/rev_phase0_attempt_receipts.jsonl"),
    "writer": (SP / "Rev/writer_lanes", "append_launch_row.py", SP / "Rev/rev_writer_attempt_receipts.jsonl"),
    "review": (SP / "Rev/review", "append_review_launch_row.py", SP / "Rev/review/rev_review_attempt_receipts.jsonl"),
}
HEXISH = re.compile(r"[0-9a-fA-F]{8,}")
GATE_LINE = re.compile(r"GATE: PASS message sha256 ([0-9a-f]{64}) brief sha256 ([0-9a-f]{64})")
TIME_LINE = re.compile(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ")


def refuse(why):
    raise SystemExit("REFUSED: " + why)


def main(argv):
    if any(HEXISH.fullmatch(a) and not (i and argv[i - 1] == "--agent-id") for i, a in enumerate(argv)):
        refuse("a hex-looking argument; this tool takes no digest (E-94)")
    ap = argparse.ArgumentParser()
    ap.add_argument("--kind", required=True, choices=sorted(KINDS))
    ap.add_argument("--lane")
    ap.add_argument("--part")
    ap.add_argument("--agent-id", required=True)
    ap.add_argument("--gate-file", required=True)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)
    if not re.fullmatch(r"a[0-9a-f]{16}", a.agent_id):
        refuse("agent id is not the Agent tool's 17-character form")
    lines = Path(a.gate_file).read_text(encoding="utf-8").split("\n")
    if len(lines) < 3 or not TIME_LINE.fullmatch(lines[0]):
        refuse("gate file line 1 is not the gate's UTC time")
    m = GATE_LINE.fullmatch(lines[1])
    if not m:
        refuse("gate file line 2 is not a PASS line with two full 64-hex digests")
    if lines[2] != "=====SEND=====":
        refuse("gate file has no SEND block after the PASS line")
    msg_sha, brief_sha = m.group(1), m.group(2)
    send = "\n".join(lines[3:lines.index("=====END SEND=====")])
    bm = re.search(r"^BRIEF: (.+) sha256 ([0-9a-f]{64})$", send, re.M)
    if not bm or bm.group(2) != brief_sha:
        refuse("the SEND block's BRIEF line does not carry the gate's brief digest")
    if hashlib.sha256(Path(bm.group(1)).read_bytes()).hexdigest() != brief_sha:
        refuse("the brief on disk is not at the gate's digest")
    folder, script, receipts = KINDS[a.kind]
    before = hashlib.sha256(receipts.read_bytes()).hexdigest() if receipts.is_file() else "ABSENT"
    cmd = [sys.executable, "-B", script]
    if a.kind == "writer":
        cmd += ["--part", a.part]
    elif a.kind == "phase0":
        cmd += ["--lane", a.lane]
    else:
        cmd += ["--lane", a.lane, "--part", a.part]
    cmd += ["--agent-id", a.agent_id, "--brief-sha", brief_sha, "--message-sha", msg_sha,
            "--expect-before", before, "--launched-at", lines[0]]
    if a.dry_run:
        print({"would_run": cmd[2:], "cwd": str(folder)})
        return 0
    r = subprocess.run(cmd, cwd=folder, env={**__import__("os").environ, "PYTHONUTF8": "1"})
    return r.returncode


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
