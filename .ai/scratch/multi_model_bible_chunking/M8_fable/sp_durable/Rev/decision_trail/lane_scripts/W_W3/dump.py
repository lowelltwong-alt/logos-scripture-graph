import json, sys
from pathlib import Path
sys.dont_write_bytecode = True
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
sys.path.insert(0, str(SP / "Rev" / "tools"))
import rev_lib as R
out = Path(sys.argv[1])
w = R.load_witnesses()
pm = R.load_pmarks()
order = [(c, v) for c in sorted(R.LAST_VERSE) for v in range(1, R.LAST_VERSE[c] + 1)]
lo, hi = order.index((3, 14)), order.index((6, 17))
rng = order[lo:hi + 1]
key = lambda x: "Rev.%d.%d" % x
L = []
starts = set(pm["rp_paragraph_starts"]); mids = pm["rp_paragraph_midverse_offsets"]
webp = set(pm.get("web_paragraph_starts", []))
signs = set(pm["sbl_variant_sites"]); diff = set(pm["rp_sbl_differences"])
fn = pm.get("web_footnote_verses", [])
L.append("pmarks keys: %s" % sorted(pm.keys()))
for x in rng:
    k = key(x)
    flags = []
    if k in starts: flags.append("RP_START")
    if k in mids: flags.append("RP_MID%s" % (mids[k],))
    if k in webp: flags.append("WEB_PARA")
    if k in signs: flags.append("SIGN")
    if k in diff: flags.append("DIFF")
    L.append("== %d:%d %s" % (x[0], x[1], " ".join(flags)))
    if (4, 1) <= x <= (5, 14) or x in [(3, 20), (3, 21), (3, 22), (6, 1), (6, 2)]:
        L.append("RP : " + w["rp"][x])
        L.append("SBL: " + w["sbl"][x])
        L.append("WEB: " + w["web"][x])
out.write_text("\n".join(L) + "\n", encoding="utf-8")
print("lines", len(L))
