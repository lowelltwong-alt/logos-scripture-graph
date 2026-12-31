import json, sys
from pathlib import Path
sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
sys.path.insert(0, str(SP / "Rev" / "tools"))
import rev_lib as R

W = Path(__file__).resolve().parent
wit = R.load_witnesses()
rp, sbl, web = wit["rp"], wit["sbl"], wit["web"]
pm = R.load_pmarks()

def k(r):
    _, c, v = r.split(".")
    return (int(c), int(v))

order = [(c, v) for c in sorted(R.LAST_VERSE) for v in range(1, R.LAST_VERSE[c] + 1)]
ctx = [x for x in order if (x[0] == 1 and x[1] >= 17) or x[0] in (2, 3) or (x[0] == 4 and x[1] <= 2)]
starts = {k(r) for r in pm["rp_paragraph_starts"]}
mids = pm["rp_paragraph_midverse_offsets"]
signs = {k(r) for r in pm["sbl_variant_sites"]}
diff = {k(r) for r in pm["rp_sbl_differences"]}
webp = {k(r) for r in pm.get("web_paragraph_starts", [])}
fnv = pm.get("web_footnote_verses", pm.get("web_footnotes"))
out = []
for x in ctx:
    out.append("=== %d:%d  RPstart=%s mid=%s sign=%s diff=%s webpara=%s" % (
        *x, x in starts, mids.get("Rev.%d.%d" % x), x in signs, x in diff, x in webp))
    out.append("RP : " + rp[x])
    out.append("SBL: " + sbl[x])
    out.append("WEB: " + web[x])
(W / "dump_text.txt").write_text("\n".join(out), encoding="utf-8")
print("pmarks keys:", list(pm.keys()))
print("mid sample:", {kk: mids[kk] for kk in list(mids)[:3]})
print("fn type", type(fnv).__name__)
