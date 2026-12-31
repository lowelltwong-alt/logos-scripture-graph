import sys
sys.path.insert(0, sys.argv[1])
import build_launch as b
for k, v in b.ZONE_TEXT.items():
    print(k); print(v)
print(b.FACE)
for rel, use, what in b.ACTS_FACE: print("-", rel, "|", what)
