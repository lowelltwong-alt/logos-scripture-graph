import sys
sys.dont_write_bytecode = True
sys.path.insert(0, r"C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Rev/tools")
import rev_lib as R
W = R.load_witnesses()
want = sys.argv[1].split(",")
for s in want:
    c, v = map(int, s.split(":"))
    for f in ("rp", "sbl"):
        toks = W[f][(c, v)].split()
        print("%s %d:%d " % (f.upper(), c, v) + " ".join("%d=%s" % (i, t) for i, t in enumerate(toks)))
