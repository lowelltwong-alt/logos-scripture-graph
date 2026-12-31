"""Read-only check of the T2 install: the spec and each of the 14 lane-staged tools must be in Acts/tools, byte-equal
to the lane's files, CR-free, and must compile (in memory, builtin compile(); nothing is written). Also re-checks that
the scratch stage2 the installed adapter produced is byte-equal to the lane stage.
usage: verify_t2_install.py STAGE2_DIR"""
import hashlib
import json
import sys
from pathlib import Path

SP = Path(__file__).resolve().parents[2]
TOOLS = SP / "Acts" / "tools"
LANE = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_p0\lane_T2")
stage2 = Path(sys.argv[1])
names = sorted(p.name for p in (LANE / "stage").iterdir() if p.is_file() and p.suffix == ".py")
res = {"tools": len(names), "missing": [], "differ_from_lane": [], "differ_stage2": [], "cr": [], "compile_errors": []}
for n in names:
    p = TOOLS / n
    if not p.is_file():
        res["missing"].append(n)
        continue
    b = p.read_bytes()
    if b != (LANE / "stage" / n).read_bytes():
        res["differ_from_lane"].append(n)
    if not (stage2 / n).is_file() or (stage2 / n).read_bytes() != b:
        res["differ_stage2"].append(n)
    if b"\r" in b:
        res["cr"].append(n)
    try:
        compile(b.decode("utf-8"), str(p), "exec", dont_inherit=True)
    except SyntaxError as e:
        res["compile_errors"].append("%s: %s" % (n, e))
spec = TOOLS / "_adapt_tools_acts_spec.py"
res["spec_sha256"] = hashlib.sha256(spec.read_bytes()).hexdigest() if spec.is_file() else None
res["installed_sha12"] = {n: hashlib.sha256((TOOLS / n).read_bytes()).hexdigest()[:12] for n in names
                          if (TOOLS / n).is_file()}
ok = not (res["missing"] or res["differ_from_lane"] or res["differ_stage2"] or res["cr"] or res["compile_errors"])
res["verdict"] = "INSTALL_VERIFIED" if ok else "INSTALL_DEFECT"
print(json.dumps(res, ensure_ascii=False))
raise SystemExit(0 if ok else 1)
