"""Run the campaign's closing check on a record as it WOULD be after an install, before anything is installed (2026-12-29: an entry failed T6 only after it was in).
Every read of the target file inside the check is answered from the staged file; nothing is written. The check itself is the campaign's own, unchanged.
usage (from SP): check_staged_trail.py M8_ROOT BOOK FINAL_ROWS REL=STAGED [REL=STAGED ...]     (REL is relative to sp_durable; the other arguments go through as they are)
exit: the check's own code (0 = complete); 3 = a staged file was never read, so the run proves nothing about it"""
import io, os, pathlib, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
m8, book, final, *subs = sys.argv[1:]; SP = Path(m8) / "sp_durable"; key = lambda p: os.path.normcase(os.path.abspath(str(p)))  # noqa: E731
MAP = {key(SP / s.split("=", 1)[0]): Path(s.split("=", 1)[1]).read_bytes() for s in subs}; hit = dict.fromkeys(MAP, 0)
rb, rt, op = Path.read_bytes, Path.read_text, Path.open
def read_bytes(self):
    k = key(self)
    if k in MAP: hit[k] += 1; return MAP[k]
    return rb(self)
def read_text(self, encoding=None, errors=None, *a, **k):
    return read_bytes(self).decode(encoding or "utf-8", errors or "strict").replace("\r\n", "\n") if key(self) in MAP else rt(self, encoding, errors, *a, **k)
def open_(self, mode="r", *a, **k):
    if key(self) not in MAP: return op(self, mode, *a, **k)
    assert "r" in mode and "+" not in mode, "the check tried to write"; b = read_bytes(self)
    return io.BytesIO(b) if "b" in mode else io.StringIO(b.decode("utf-8"))
Path.read_bytes, Path.read_text, Path.open = read_bytes, read_text, open_
sys.path.insert(0, str(SP / "campaign/decision_index")); import check_minimum_trail as C  # noqa: E402
rc = C.main(["--m8", m8, "--book", book, "--final", final, "--lean"]); print("staged reads:", list(hit.values()))
sys.exit(3 if not all(hit.values()) else rc or 0)
