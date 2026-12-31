"""Proof for rc_view.v5: for the given decisions and every layer, v4 and v5 print the same bytes (v5 must sit beside v4 in p0_scripts/trail, as the viewer finds its files from its own place).
usage: proof_v5.py V4 V5 OUT.json ID...  (create-only)"""
import hashlib, json, subprocess, sys
from pathlib import Path
V4, V5 = Path(sys.argv[1]), Path(sys.argv[2]); M = V4.parents[2]; res, same = [], True
for d in sys.argv[4:]:
    for c in ("text", "reasons", "readers", "changes", "endreview", "entry", "story"):
        o = [subprocess.run([sys.executable, "-B", str(v), c, d], cwd=str(M.parent), capture_output=True, text=True, encoding="utf-8") for v in (V4, V5)]
        h = [hashlib.sha256(x.stdout.encode("utf-8")).hexdigest() for x in o]; ok = h[0] == h[1] and not o[0].returncode and not o[1].returncode and o[0].stdout.strip() != ""
        same &= ok; res.append({"decision": d, "layer": c, "v4": h[0], "v5": h[1], "same": ok})
rep = {"schema": "m8_matt_rc_view_v5_proof.v1", "v4": {"path": V4.name, "sha256": hashlib.sha256(V4.read_bytes()).hexdigest()}, "v5": {"path": V5.name, "sha256": hashlib.sha256(V5.read_bytes()).hexdigest()}, "all_same": same, "runs": res}
Path(sys.argv[3]).open("x", encoding="utf-8", newline="\n").write(json.dumps(rep, ensure_ascii=False, indent=1) + "\n"); print("all_same", same, len(res), "runs")
