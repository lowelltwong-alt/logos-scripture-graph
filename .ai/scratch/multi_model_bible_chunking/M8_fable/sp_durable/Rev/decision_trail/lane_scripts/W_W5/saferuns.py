"""saferuns.py: for RP verses, the maximal RP token runs that are contiguous in SBLGNT with no sign (index ranges only)."""
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, r"C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Rev/tools")
import rev_lib as R
W = R.load_witnesses(); RP, SBL = W["rp"], W["sbl"]
def ok(c, v, i, j):
    rs = [R.skeleton(t) for t in RP[(c, v)].split()[i:j + 1]]
    rs = [x for x in rs if x]
    st = SBL[(c, v)].split()
    idx = [(k, R.skeleton(t)) for k, t in enumerate(st) if R.skeleton(t)]
    seq = [x for _, x in idx]
    for a in range(len(seq) - len(rs) + 1):
        if seq[a:a + len(rs)] == rs:
            lo, hi = idx[a][0], idx[a + len(rs) - 1][0]
            return not any(ch in R.SIGLA for t in st[lo:hi + 1] for ch in t)
    return False
for s in sys.argv[1].split(","):
    c, v = map(int, s.split(":"))
    n = len(RP[(c, v)].split())
    runs, i = [], 0
    while i < n:
        j = i
        if not ok(c, v, i, i):
            i += 1; continue
        while j + 1 < n and ok(c, v, i, j + 1):
            j += 1
        runs.append("%d-%d" % (i, j)); i = j + 1
    print(s, "n=%d" % n, " ".join(runs))
