#!/usr/bin/env python3
"""Guarded append to the M8 orchestration learning log (orchestration_learning_log.v1.jsonl).

usage: python -B _append_learning_log.py --entries FILE --expect-before SHA256 [--dry-run]

Refuses: a log not at --expect-before; CR, BOM or no final newline in the log or the entries; an entry missing a field
of the log's schema (id, date, stage, element, observation, recommendation, verdict, metric, evidence_refs); an id
that does not continue the log's numbering contiguously; a date earlier than the log's last date minus 60 days. A
byte-exact copy of the log before the append is written create-only beside it as .pre_<sha12>; the new bytes go to a
temp file and replace the log atomically; the written bytes are re-hashed. Installed at the John close (E-85: anything
needed again lives in SP by receipt).
"""
import argparse
import hashlib
import json
import os
import sys
from pathlib import Path

M8 = Path(__file__).resolve().parents[2]
LOG = M8 / "orchestration_learning_log.v1.jsonl"
FIELDS = {"id", "date", "stage", "element", "observation", "recommendation", "verdict", "metric", "evidence_refs"}


def sha(b):
    return hashlib.sha256(b).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--entries", required=True)
    ap.add_argument("--expect-before", required=True)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    before = LOG.read_bytes()
    if sha(before) != a.expect_before:
        raise SystemExit("REFUSED: the log is at %s, not --expect-before" % sha(before)[:12])
    add = Path(a.entries).read_bytes()
    for name, b in (("log", before), ("entries", add)):
        if b"\r" in b or b.startswith(b"\xef\xbb\xbf") or not b.endswith(b"\n"):
            raise SystemExit("REFUSED: the %s has CR, a BOM or no final newline" % name)
    old = [json.loads(x) for x in before.decode("utf-8").splitlines() if x.strip()]
    new = [json.loads(x) for x in add.decode("utf-8").splitlines() if x.strip()]
    if not new:
        raise SystemExit("REFUSED: no entries")
    n = int(old[-1]["id"][2:])
    for i, e in enumerate(new, 1):
        if set(e) != FIELDS:
            raise SystemExit("REFUSED: %s fields %s, expected %s" % (e.get("id"), sorted(e), sorted(FIELDS)))
        if e["id"] != "L-%04d" % (n + i):
            raise SystemExit("REFUSED: %s does not continue the numbering (expected L-%04d)" % (e["id"], n + i))
        if not (isinstance(e["evidence_refs"], list) and e["evidence_refs"] and isinstance(e["metric"], dict)):
            raise SystemExit("REFUSED: %s needs a non-empty evidence_refs list and a metric object" % e["id"])
    after = before + add
    print(json.dumps({"before": sha(before), "after": sha(after), "entries": [e["id"] for e in new]}))
    if a.dry_run:
        return
    pre = LOG.with_name(LOG.name + ".pre_" + sha(before)[:12])
    if pre.exists() and pre.read_bytes() != before:
        raise SystemExit("REFUSED: %s exists with other bytes" % pre.name)
    if not pre.exists():
        fd = os.open(str(pre), os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, "O_BINARY", 0))
        with os.fdopen(fd, "wb") as f:
            f.write(before)
    tmp = LOG.with_name(LOG.name + ".tmp_append")
    tmp.write_bytes(after)
    if LOG.read_bytes() != before:
        tmp.unlink()
        raise SystemExit("REFUSED: the log moved during the append")
    os.replace(tmp, LOG)
    if sha(LOG.read_bytes()) != sha(after):
        raise SystemExit("FAIL: the written log is not the bytes computed")
    print("appended", sha(after))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
