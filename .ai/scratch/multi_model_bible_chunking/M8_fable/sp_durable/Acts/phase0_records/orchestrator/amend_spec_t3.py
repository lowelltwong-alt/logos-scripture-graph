"""Orchestrator amendment of T3F's spec_t3.py (fix-up round 2 of T3, by the orchestrator, OW-40): append the block in
spec_t3_amend_block.txt (two CRLF write sites get newline="\\n", E-73). Create-only output, LF only.
usage: amend_spec_t3.py SRC SHA BLOCK DST"""
import hashlib
import sys
from pathlib import Path

src, want, blk, dst = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3]), Path(sys.argv[4])
b = src.read_bytes()
assert hashlib.sha256(b).hexdigest() == want, "source spec is not at the expected sha"
block = blk.read_bytes()
assert b"\r" not in b and b"\r" not in block
text = (b + block).decode("utf-8")
ns = {}
exec(compile(text, str(dst), "exec", dont_inherit=True), ns)  # the spec is data the adapter execs too
new_rvs = ns["SUBS"]["run_validator_suite.py"][-1][1]
new_tm = ns["SUBS"]["_test_marks_tools_acts.py"][-1][1]
assert new_rvs.endswith('newline="\\n")') and new_tm.endswith('newline="\\n")'), (new_rvs[-20:], new_tm[-20:])
if dst.exists():
    raise SystemExit("REFUSED: %s exists" % dst)
dst.parent.mkdir(parents=True, exist_ok=True)
dst.write_bytes(text.encode("utf-8"))
print(dst, hashlib.sha256(dst.read_bytes()).hexdigest())
