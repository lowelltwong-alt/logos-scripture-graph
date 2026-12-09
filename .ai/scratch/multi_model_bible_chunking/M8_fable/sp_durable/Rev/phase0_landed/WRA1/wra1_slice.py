# print word ranges of a verse: python -B wra1_slice.py C.V sp a b [C.V sp a b ...]  (token index a..b, sp in web/rp/sbl)
import sys, wra1_signal as S
a = sys.argv[1:]
for i in range(0, len(a), 4):
    r, sp, x, y = a[i], a[i+1], int(a[i+2]), int(a[i+3])
    c, v = (int(t) for t in r.split("."))
    t = S.W[sp][(c, v)].split()
    print("%s %s [%d:%d of %d]: %s" % (r, sp, x, y, len(t), " ".join(t[x:y])))
