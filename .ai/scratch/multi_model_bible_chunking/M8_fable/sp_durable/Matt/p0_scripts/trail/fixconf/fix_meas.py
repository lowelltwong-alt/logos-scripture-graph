"""Fix the pin regex of measure_fixconf.py (one backslash after SP). usage: fix_meas.py FILE_IN FILE_OUT (create-only)"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8"); old = 'r"\\| `SP\\\\\\\\([^`]+)`'; new = 'r"\\| `SP\\\\([^`]+)`'
assert t.count(old) == 1, t.count(old); Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t.replace(old, new)); print("ok")
