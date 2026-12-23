"""wi.py 11.1 11.2 ...: words of each verse with 1-based positions, both editions."""
import sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Mark" + "\\"
T = {}
for w, f in (("R", "Mark_rp.txt"), ("S", "Mark_sbl.txt")):
    for ln in open(SP + f, encoding="utf-8", newline="").read().split("\n"):
        if "\t" in ln:
            k, t = ln.split("\t", 1); T[w, k[5:]] = t
if __name__ == "__main__":
    for v in sys.argv[1:]:
        for w in "RS":
            print(w + v, " ".join("%d=%s" % (i + 1, x) for i, x in enumerate(T.get((w, v), "ABSENT").split(" "))))
