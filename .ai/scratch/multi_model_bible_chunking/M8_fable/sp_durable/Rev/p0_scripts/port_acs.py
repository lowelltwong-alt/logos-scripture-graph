"""Port Rom/p0_scripts/append_cycle_state.py -> Rev (paths; an absent receipts file reads as 0 lines)."""
import hashlib
import sys
from pathlib import Path

src = Path(sys.argv[1])
b = src.read_bytes()
src_sha = hashlib.sha256(b).hexdigest()
print("src", src_sha[:12])
s = b.decode("utf-8")
R = [('"""Append one section to Rom/freeze/CYCLE_STATE.md', '"""Append one section to Rev/freeze/CYCLE_STATE.md', 1),
     ('ROM = Path(r"C:\\wt', 'REV = Path(r"C:\\wt', 1),
     ('sp_durable\\Rom")', 'sp_durable\\Rev")', 1),
     ('    n = sum(1 for ln in receipts.read_bytes().split(b"\\n") if ln.strip())\n',
      '    # Rev port: a receipts file that does not exist yet has 0 lines (the log opens before the first launch row).\n'
      '    n = sum(1 for ln in receipts.read_bytes().split(b"\\n") if ln.strip()) if receipts.exists() else 0\n', 1),
     ('default=str(ROM / "freeze" / "CYCLE_STATE.md")', 'default=str(REV / "freeze" / "CYCLE_STATE.md")', 1),
     ('default=str(ROM / "rom_phase0_attempt_receipts.jsonl")',
      'default=str(REV / "rev_phase0_attempt_receipts.jsonl")', 1),
     ('usage: append_cycle_state.py --title',
      'Ported 2026-12-09 from Rom/p0_scripts/append_cycle_state.py %s (paths; an absent receipts file reads as 0 lines).\n'
      'usage: append_cycle_state.py --title' % src_sha[:12], 1)]
for o, n_, c in R:
    assert s.count(o) == c, (o, s.count(o))
    s = s.replace(o, n_)
assert "ROM" not in s and "rom_" not in s, [ln for ln in s.splitlines() if "ROM" in ln or "rom_" in ln]
compile(s, "x", "exec")
Path(__file__).with_name("append_cycle_state.py").write_bytes(s.encode("utf-8"))
print("out", hashlib.sha256(s.encode()).hexdigest()[:12])
