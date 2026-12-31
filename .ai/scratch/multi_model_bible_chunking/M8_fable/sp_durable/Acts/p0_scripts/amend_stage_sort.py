"""Amend SP/Acts/_stage_phase0_acts.py: compare the WEB empty markers as a sorted list. The script collects them in
document order (8.37, 15.34, 24.7) and greek_lib's list is sorted as strings (15.34, 24.7, 8.37), so the inherited
equality assert refused a correct staging. Invisible in Romans, which has one marker. usage: amend_stage_sort.py <out>"""
import hashlib, sys
from pathlib import Path
SRC = Path(__file__).resolve().parents[1] / "_stage_phase0_acts.py"
SRC_SHA = "ee8e10c0c940881fee586a3505b2940e68ce0eda4ff44062e0fa1cfe47be2acd"
b = SRC.read_bytes()
assert hashlib.sha256(b).hexdigest() == SRC_SHA
s = b.decode("utf-8")
old = "    assert WEB_EMPTY_MARKERS == lib_empty, "
new = ("    # amended 2026-12-09 (Acts staging): document order vs string order; compared sorted (Acts has 3 markers)\n"
       "    assert sorted(WEB_EMPTY_MARKERS) == lib_empty, ")
assert s.count(old) == 1
s = s.replace(old, new)
compile(s, "x", "exec")
Path(sys.argv[1]).write_bytes(s.encode("utf-8"))
print(hashlib.sha256(s.encode("utf-8")).hexdigest())
