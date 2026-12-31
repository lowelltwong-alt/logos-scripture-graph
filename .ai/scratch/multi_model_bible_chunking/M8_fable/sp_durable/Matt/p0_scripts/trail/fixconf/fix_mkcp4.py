"""mk_confirm_packets.py fourth version: each sitting is written as part files of at most PARTCHARS characters (whole items only), sitting_N_part_M.md, so that each fits one Read call. usage: fix_mkcp4.py IN OUT (create-only)"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
def rep(old, new):
    global t; assert t.count(old) == 1, (old[:70], t.count(old)); t = t.replace(old, new)
rep('usage: mk_confirm_packets.py SP_MATT FACTS DISPOSE OPEN_TESTS OUTDIR MAXCHARS   (OUTDIR create-only)"""', 'usage: mk_confirm_packets.py SP_MATT FACTS DISPOSE OPEN_TESTS OUTDIR MAXCHARS PARTCHARS   (OUTDIR create-only)"""')
rep('O = Path(sys.argv[5]); MX = int(sys.argv[6])', 'O = Path(sys.argv[5]); MX = int(sys.argv[6]); PX = int(sys.argv[7])')
rep('''for i, s in enumerate(sits, 1): (O / ("sitting_%d.md" % i)).open("x", encoding="utf-8", newline="\\n").write("".join(s))''',
    '''parts = {}
for i, s in enumerate(sits, 1):
    m, cur2 = 1, ""
    for t_ in s:
        assert len(t_) <= PX, ("an item longer than a part", len(t_))
        if cur2 and len(cur2) + len(t_) > PX: (O / ("sitting_%d_part_%d.md" % (i, m))).open("x", encoding="utf-8", newline="\\n").write(cur2); parts.setdefault(i, []).append(len(cur2)); m, cur2 = m + 1, ""
        cur2 += t_
    (O / ("sitting_%d_part_%d.md" % (i, m))).open("x", encoding="utf-8", newline="\\n").write(cur2); parts.setdefault(i, []).append(len(cur2))
print("parts per sitting:", {k: len(v) for k, v in parts.items()}, "largest part", max(max(v) for v in parts.values()))''')
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t); print("ok")
