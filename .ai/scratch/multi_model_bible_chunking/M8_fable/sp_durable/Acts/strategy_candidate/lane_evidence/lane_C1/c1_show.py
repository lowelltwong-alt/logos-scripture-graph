import sys
sys.dont_write_bytecode = True
from c1_common import *
# usage: c1_show.py KEY START END  (1-based inclusive line numbers)
k, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
lines = rt(k).split("\n")
for i in range(a, min(b, len(lines)) + 1):
    print(i, lines[i - 1])
