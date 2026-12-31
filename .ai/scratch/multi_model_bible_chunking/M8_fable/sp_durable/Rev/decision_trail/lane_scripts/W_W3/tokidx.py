import re, sys
from pathlib import Path
sys.dont_write_bytecode = True
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
sys.path.insert(0, str(SP / "Rev" / "tools"))
import rev_lib as R
w = R.load_witnesses()
out = Path(sys.argv[1])
L = []
verses = [(3, 22)] + [(4, v) for v in range(1, 12)] + [(5, v) for v in range(1, 15)] + [(6, 1)]
leg = []
for x in verses:
    for wit in ("rp", "sbl"):
        t = w[wit][x]
        toks = [m.group(0) for m in re.finditer(r"\S+", t)]
        L.append("%s %d:%d | " % (wit, *x) + " ".join("%d=%s" % (i, k) for i, k in enumerate(toks)))
        if "  " in t:
            L.append("  DOUBLE SPACE in %s %d:%d" % (wit, *x))
    if any(k.startswith(("λεγοντ", "λεγουσ")) or k == "λεγων" for k in R.skeleton(w["rp"][x]).split()):
        leg.append("%d:%d" % x)
L.append("legein-pattern verses (RP skeleton) in 3:22-6:1: " + " ".join(leg))
# signs/diffs in RP vs SBL 5:13 amen
L.append("SBL 5:13 has amen skeleton: %s" % ("αμην" in R.skeleton(w["sbl"][(5, 13)]).split()))
L.append("RP 5:13 has amen skeleton: %s" % ("αμην" in R.skeleton(w["rp"][(5, 13)]).split()))
# first-person narrative verbs eidon/ekousa/egenomen in 4:3-4:11
for x in [(4, v) for v in range(1, 12)] + [(5, v) for v in range(1, 15)]:
    sk = R.skeleton(w["rp"][x]).split()
    hits = [k for k in sk if k in ("ειδον", "ηκουσα", "εγενομην")]
    if hits:
        L.append("first-person seeing/hearing/becoming tokens at %d:%d: %s" % (*x, hits))
out.write_text("\n".join(L) + "\n", encoding="utf-8")
print("ok", len(L))
