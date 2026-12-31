"""Scan lane views for lane material: lane folders, attempt ids, verdict words, and every digest of the two lanes' a3 files. usage: scan_views.py VIEW_DIR LANE_A_DIR LANE_B_DIR"""
import hashlib, json, re, sys
from pathlib import Path
V = Path(sys.argv[1]); digs = {}
for d in sys.argv[2:]:
    for f in Path(d).iterdir(): digs[hashlib.sha256(f.read_bytes()).hexdigest()] = "%s/%s" % (Path(d).name, f.name)
pat = re.compile(r"lane_[ab]_e\d|MERGED_[AB]\d?|rev_merged_close_lane_[ab]|not_fit|fit_to_close|fit_to_accept|fit_to_assemble|landing_manifest|attempt_receipts", re.I)
for f in sorted(V.iterdir()):
    s = f.read_text(encoding="utf-8"); hits = sorted(set(m.group(0) for m in pat.finditer(s)))
    dh = [n for h, n in digs.items() if h in s or h[:12] in s]
    print(f.name, "| words:", hits, "| lane file digests:", dh)
    for m in list(pat.finditer(s))[:6]: print("    ...", s[max(0, m.start() - 120):m.end() + 60].replace("\n", " "))
