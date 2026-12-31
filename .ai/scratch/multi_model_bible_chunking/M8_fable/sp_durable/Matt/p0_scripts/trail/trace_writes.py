"""Every file under SP/Matt changed at or after SINCE (UTC, ISO) must trace to a record of the tool that wrote it: a putl result (put*.out, its
relative path with its current sha12), a launch builder's own output (build_*.json naming the file or its full sha256), or the review receipts file. Anything else
is listed as UNTRACED (a write that skipped the write gate). .pre_ copies are left out (putl makes them). Read-only.
usage: trace_writes.py MATT_DIR SCRATCH_DIR SINCE [RECEIPTS_FILE]"""
import hashlib, os, re, sys
from datetime import datetime, timezone
from pathlib import Path
M, S, since = Path(sys.argv[1]), Path(sys.argv[2]), datetime.fromisoformat(sys.argv[3].replace("Z", "+00:00")).timestamp(); rec = Path(sys.argv[4]).resolve() if len(sys.argv) > 4 else None
puts, builds = set(), ""
for p in S.rglob("*.out"):
    if p.name.startswith("put"):
        t = p.read_text(encoding="utf-8", errors="replace"); puts |= {(a, b) for a, b in re.findall(r'"([^"]+)": \[(?:null|"[0-9a-f]+"), "([0-9a-f]{12})"\]', t)}
for p in S.rglob("build_*.json"): builds += p.read_text(encoding="utf-8", errors="replace").replace("\\\\", "/").replace("\\", "/")
ok = bad = 0; un = []
for p in M.rglob("*"):
    if not p.is_file() or ".pre_" in p.name or "__pycache__" in p.parts or p.stat().st_mtime < since: continue
    rel = p.relative_to(M).as_posix(); H = hashlib.sha256(p.read_bytes()).hexdigest(); h = H[:12]
    if (rel, h) in puts or rel in builds or H in builds or (rec and p.resolve() == rec): ok += 1
    else: un.append((datetime.fromtimestamp(p.stat().st_mtime, timezone.utc).strftime("%H:%M:%SZ"), rel, h))
print("traced", ok, "| UNTRACED", len(un)); [print(" ", *x) for x in sorted(un)]
