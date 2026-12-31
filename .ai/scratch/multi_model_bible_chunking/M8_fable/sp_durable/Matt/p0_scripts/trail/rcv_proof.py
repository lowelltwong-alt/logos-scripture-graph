"""Proof for rc_view.v4 against v3: run both on every final decision for the layers reasons, changes, endreview, text, readers, entry, story; write per layer the decisions whose output differs, with a short reason class. usage: rcv_proof.py V3 V4 OUT.json (create-only)"""
import json, re, subprocess, sys
from pathlib import Path
v3, v4 = sys.argv[1], sys.argv[2]
run = lambda v, *a: subprocess.run(["py", v, *a], capture_output=True).stdout
ids = re.findall(rb"M8-Matt-(\d{3})", run(v4, "list")); ids = sorted(set(i.decode() for i in ids)); o = {"decisions": len(ids), "layers": {}}
for lay in ("reasons", "changes", "endreview", "text", "readers", "entry", "story"):
    d = []
    for i in ids:
        a, b = run(v3, lay, i), run(v4, lay, i)
        if a != b:
            new = set(re.findall(rb"\b[A-Z]+-\d+\b", b)) - set(re.findall(rb"\b[A-Z]+-\d+\b", a)); gone = set(re.findall(rb"\b[A-Z]+-\d+\b", a)) - set(re.findall(rb"\b[A-Z]+-\d+\b", b))
            d.append({"id": i, "bytes": [len(a), len(b)], "ids_new": sorted(x.decode() for x in new), "ids_gone": sorted(x.decode() for x in gone)})
    o["layers"][lay] = {"differ": len(d), "list": d}; print(lay, len(d), flush=True)
Path(sys.argv[3]).open("x", encoding="utf-8", newline="\n").write(json.dumps(o, indent=1) + "\n")
