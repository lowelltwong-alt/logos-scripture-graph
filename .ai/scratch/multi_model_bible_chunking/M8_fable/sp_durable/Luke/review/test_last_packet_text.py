"""Regression test for the fault of two last-reader packets (018, 072): every verse printed must carry RP and WEB text, and SBLGNT text except at 23:17. It checks the packets built; the builder's refusal of a missing text is not tested here. usage, from SP: test_last_packet_text.py BUILDER WORK"""
import json, subprocess, sys
from pathlib import Path
B, W = sys.argv[1], Path(sys.argv[2]); W.mkdir(parents=True, exist_ok=True); n = 0; R = "Luke/close/rows_final.v6.jsonl"
for ID, a, z, d in (("M8-Luke-072", "11.33", "12.1", "t072"), ("M8-Luke-018", "3.21", "4.13", "t018"), ("M8-Luke-138", "23.8", "23.31", "t138")):
    r = subprocess.run([sys.executable, "-B", B, R, str(W / d), ID, "L9", a, z], capture_output=True, text=True, encoding="utf-8"); t = (W / d / "L09.md").read_text(encoding="utf-8") if r.returncode == 0 else ""
    web = [l for l in t.split("\n") if l.startswith("WEB: ")]; bad = [l for l in t.split("\n") if "no such verse" in l and l.startswith(("RP: ", "WEB: "))] + [l for l in t.split("\n") if l.startswith("SBL: ") and "no such verse" in l and ID != "M8-Luke-138"]
    g = r.returncode == 0 and web and not bad and all(len(l) > 12 for l in web); n += g; print("ok " if g else "BAD", ID, r.returncode, len(web), "WEB lines,", len(bad), "empty", r.stderr[-200:])
print(n, "of 3"); sys.exit(0 if n == 3 else 1)
