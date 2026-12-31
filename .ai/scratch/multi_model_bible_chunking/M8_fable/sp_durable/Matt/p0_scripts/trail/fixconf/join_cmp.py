"""Do the part files of P4 join, per sitting, to the sitting files of P3 byte for byte? usage: join_cmp.py P3 P4"""
import sys
from pathlib import Path
a, b = Path(sys.argv[1]), Path(sys.argv[2])
for s in sorted(a.glob("sitting_*.md")):
    n = s.stem.split("_")[1]; parts = sorted(b.glob("sitting_%s_part_*.md" % n), key=lambda p: int(p.stem.split("_")[-1]))
    print(s.name, len(parts), "SAME" if b"".join(p.read_bytes() for p in parts) == s.read_bytes() else "DIFFERENT")
print("items.json", "SAME" if (a / "items.json").read_bytes() == (b / "items.json").read_bytes() else "DIFFERENT")
