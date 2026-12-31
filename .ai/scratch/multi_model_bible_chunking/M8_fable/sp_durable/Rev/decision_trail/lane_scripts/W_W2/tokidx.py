import sys, re
from pathlib import Path
sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
sys.path.insert(0, str(SP / "Rev" / "tools"))
import rev_lib as R
W = Path(__file__).resolve().parent
wit = R.load_witnesses()
want = [(1, 17), (1, 19), (1, 20)] + [(2, v) for v in range(1, 30)] + [(3, v) for v in range(1, 23)] + [(4, 1)]
out = []
for x in want:
    for face in ("rp", "sbl", "web"):
        if face == "sbl" and x not in [(2, 4), (2, 7), (2, 14), (2, 20), (2, 27), (2, 28), (3, 2), (3, 3), (3, 4), (3, 7), (3, 16), (3, 17), (3, 19), (2, 13), (2, 9), (2, 10), (3, 5), (3, 12), (3, 8), (3, 9), (2, 23), (2, 2), (2, 3), (2, 5), (2, 15), (3, 18), (1, 20)]:
            continue
        toks = wit[face][x].split()
        out.append("%s %d:%d  " % (face, *x) + " ".join("%d=%s" % (i, t) for i, t in enumerate(toks)))
(W / "tokidx.txt").write_text("\n".join(out), encoding="utf-8")
print(len(out))
