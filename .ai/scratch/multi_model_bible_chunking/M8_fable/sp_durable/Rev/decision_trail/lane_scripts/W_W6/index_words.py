import sys
sys.dont_write_bytecode = True
SPREV = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev"
sys.path.insert(0, SPREV + r"\tools")
import rev_lib as R
wit = R.load_witnesses()
spec = sys.argv[1]   # e.g. rp:11.14,11.15 or web:...
face, refs = spec.split(":")
out = []
for r in refs.split(","):
    c, v = (int(x) for x in r.split("."))
    t = wit[face][(c, v)]
    out.append("%d:%d| " % (c, v) + " ".join("%d %s" % (i, w) for i, w in enumerate(t.split(" "))))
open(sys.argv[2], "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
print("ok", len(out))
