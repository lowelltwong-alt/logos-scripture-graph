"""Rebuild gen_disputes.v_k14.py from the filed v_k13 with the final makers alone, in order, in a new folder, and compare bytes with a given generator.
usage: replay_chain.py MAKERS_DIR V_K13 NEW_DIR TARGET"""
import hashlib, subprocess, sys
from pathlib import Path
M, src, out, tgt = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4]); out.mkdir()
chain = ["mk_gen_disputes_vk14"] + ["mk_vk14" + c for c in "bcdefghijklmno"]; cur = src
for i, m in enumerate(chain):
    nxt = out / ("step%02d_%s.py" % (i, m)); r = subprocess.run(["py", str(M / (m + ".py")), str(cur), str(nxt)], capture_output=True, text=True)
    print(m, r.returncode, (r.stdout + r.stderr).strip()[-160:]);
    if r.returncode: sys.exit(1)
    cur = nxt
h = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()[:12]; print("replay", h(cur), "target", h(tgt), "SAME" if cur.read_bytes() == tgt.read_bytes() else "DIFFERENT")
