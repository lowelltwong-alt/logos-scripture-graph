"""Print the non-ASCII code points of named lines of pinned files (key:line ...), read-only."""
import sys
from k2paths import lines, out_utf8
out_utf8()
for a in sys.argv[1:]:
    k, n = a.split(":")
    l = lines(k)[int(n) - 1]
    print(a, " ".join("U+%04X" % ord(c) for c in l if ord(c) > 127 or c == ";"))
