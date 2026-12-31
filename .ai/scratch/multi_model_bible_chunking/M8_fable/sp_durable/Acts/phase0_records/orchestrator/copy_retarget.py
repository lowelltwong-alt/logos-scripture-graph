"""Copy a lane script to a fresh directory, changing ONLY its hardcoded OUT line to point at that directory.
usage: copy_retarget.py SRC_FILE DEST_DIR"""
import sys
from pathlib import Path

src, dest = Path(sys.argv[1]), Path(sys.argv[2])
s = src.read_text(encoding="utf-8")
old = 'OUT = Path(r"%s")\n' % str(src.parent)
assert s.count(old) == 1, "OUT line count %d" % s.count(old)
t = s.replace(old, 'OUT = Path(r"%s")\n' % str(dest))
(dest / src.name).write_text(t, encoding="utf-8", newline="\n")
changed = [i for i, (a, b) in enumerate(zip(s.splitlines(), t.splitlines()), 1) if a != b]
print(src.name, "lines changed:", changed)
