import sys
sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
sys.path.insert(0, SP + r"\Rev\tools")
import rev_lib as R
w = R.load_witnesses()
pm = R.load_pmarks()
K = lambda r: tuple(int(n) for n in r.split(".")[1:])
diff = {K(r) for r in pm["rp_sbl_differences"]}
signs = {K(r) for r in pm["sbl_variant_sites"]}
order = [(c, v) for c in sorted(R.LAST_VERSE) for v in range(1, R.LAST_VERSE[c] + 1)]
lo, hi = (19, 10), (21, 9)
for x in order:
    if not (lo <= x <= hi):
        continue
    for wit in ("rp", "sbl"):
        if wit == "sbl" and not (x in diff or x in signs):
            continue
        toks = w[wit][x].split(" ")
        print("%s %d.%d: %s" % (wit, x[0], x[1], " ".join("%d|%s" % (i, t) for i, t in enumerate(toks))))
