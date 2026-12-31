import sys
B = r"C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Rom/"
def load(n):
    d = {}
    for l in open(B+n, encoding="utf-8").read().splitlines():
        k, t = l.split("\t", 1); _, c, v = k.split("."); d[(int(c), int(v))] = t
    return d
w = {"rp": load("Rom_rp.txt"), "sbl": load("Rom_sbl.txt")}
for a in sys.argv[1:]:
    s, cv = a.split("@"); c, v = map(int, cv.split(":"))
    print(s, cv, " ".join("%d=%s" % (i, t) for i, t in enumerate(w[s][(c, v)].split(" "))))
