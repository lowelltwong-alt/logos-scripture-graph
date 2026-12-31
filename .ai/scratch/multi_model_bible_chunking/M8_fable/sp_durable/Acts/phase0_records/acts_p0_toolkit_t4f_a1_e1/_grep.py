"""Exact-file grep over the mirror's Acts/tools (no listing): _grep.py MAX NAME REGEX [NAME REGEX ...]"""
import re, sys
from pathlib import Path

T = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_p0\lane_T4F\mirror\M8\sp_durable\Acts\tools")
mx = int(sys.argv[1])
a = sys.argv[2:]
for name, rx in zip(a[::2], a[1::2]):
    k = 0
    for i, l in enumerate((T / name).read_text(encoding="utf-8").split("\n"), 1):
        if re.search(rx, l) and k < mx:
            print("%s:%d: %s" % (name, i, l.strip()[:190]))
            k += 1
