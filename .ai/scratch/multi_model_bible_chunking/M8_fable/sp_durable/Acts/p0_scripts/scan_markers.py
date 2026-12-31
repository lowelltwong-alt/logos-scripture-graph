"""Scan for the next free OW and E numbers, keyed on EVERY mention (memory: a scan once offered a taken number because
it keyed on phrasing). Reports: the ledger's highest OW/E heading, the highest OW/E mention anywhere in the ledger, and
every mention at or above a floor across M8 text files (.md .json .jsonl .py .txt), grouped by number with the files
that carry it. Read-only. usage: python -B scan_markers.py [--ow-floor N] [--e-floor N]"""
import argparse
import re
from collections import defaultdict
from pathlib import Path

M8 = Path(__file__).resolve().parents[3]
LEDGER = M8 / "ERROR_PATTERN_LEDGER.v1.md"
ap = argparse.ArgumentParser()
ap.add_argument("--ow-floor", type=int, default=45)
ap.add_argument("--e-floor", type=int, default=94)
a = ap.parse_args()
OW, E = re.compile(r"\bOW-(\d+)\b"), re.compile(r"(?<![A-Za-z0-9-])E-(\d+)\b")
led = LEDGER.read_text(encoding="utf-8")
heads = [ln for ln in led.splitlines() if ln.startswith("## ")]
print("ledger lines", led.count("\n"), "headings", len(heads))
print("max OW heading", max(int(m.group(1)) for h in heads for m in OW.finditer(h)))
print("max E heading", max((int(m.group(1)) for h in heads for m in E.finditer(h)), default=None))
print("max OW mention in ledger", max(int(m.group(1)) for m in OW.finditer(led)))
print("max E mention in ledger", max(int(m.group(1)) for m in E.finditer(led)))
hits = {"OW": defaultdict(set), "E": defaultdict(set)}
skip = ("transcripts", "shell_outputs", "lexical_substrate", "greek_substrate", ".git")
for p in M8.rglob("*"):
    if not p.is_file() or p.suffix not in (".md", ".json", ".jsonl", ".py", ".txt") or any(s in p.parts for s in skip):
        continue
    try:
        t = p.read_text(encoding="utf-8")
    except (UnicodeDecodeError, OSError):
        continue
    for k, rx, floor in (("OW", OW, a.ow_floor), ("E", E, a.e_floor)):
        for m in rx.finditer(t):
            n = int(m.group(1))
            if n >= floor:
                hits[k][n].add(str(p.relative_to(M8)))
for k in ("OW", "E"):
    for n in sorted(hits[k]):
        fs = sorted(hits[k][n])
        print("%s-%d: %d files, e.g. %s" % (k, n, len(fs), "; ".join(fs[:4])))
