"""cnt.py <rp|sbl> <Rev.C.V> <i> <j> : slice whitespace tokens i..j (inclusive) of that verse line, strip edge
punctuation, and count the verses of RP and of SBLGNT holding it: exact, case-folded, and accent-stripped."""
import sys, unicodedata
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
def load(n):
    d = {}
    for l in open(SP + "\\Rev\\" + n, encoding="utf-8").read().split("\n"):
        if "\t" in l:
            r, t = l.split("\t", 1)
            d[r] = t
    return d
RP, SBL = load("Rev_rp.txt"), load("Rev_sbl.txt")
def strip(s):
    s = unicodedata.normalize("NFD", s)
    return "".join(c for c in s if not unicodedata.combining(c)).lower().replace("ς", "σ")
a = sys.argv[1:]
for k in range(0, len(a), 4):
    w, ref, i, j = a[k], a[k + 1], int(a[k + 2]), int(a[k + 3])
    src = RP if w == "rp" else SBL
    toks = src[ref].split()
    s = " ".join(toks[i:j + 1]).strip(".,;·:")
    assert s in src[ref]
    def refs(d, f):
        return [r[4:] for r, t in d.items() if f(s) in f(t)]
    idn = lambda x: x
    print("%s %s[%d:%d] = %s (of %d tokens)" % (w, ref, i, j, s, len(toks)))
    print("   RP exact", refs(RP, idn)[:14], "| folded", len(refs(RP, str.lower)), "| stripped", refs(RP, strip)[:14])
    print("   SBL exact", refs(SBL, idn)[:14], "| stripped", refs(SBL, strip)[:14])
