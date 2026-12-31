"""Line counts of named pinned files (by key)."""
import sys
from k2paths import P, lines, out_utf8
out_utf8()
keys = sys.argv[1].split(",") if len(sys.argv) > 1 else list(P)
print(" ".join("%s=%d" % (k, len(lines(k))) for k in keys))
