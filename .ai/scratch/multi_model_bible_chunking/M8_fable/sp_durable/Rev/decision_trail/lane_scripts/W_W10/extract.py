import json, sys
from pathlib import Path
sys.dont_write_bytecode = True
BK = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev")
sys.path.insert(0, str(BK / "tools"))
import rev_lib as R
OUT = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_w\lane_W10\work")

W = R.load_witnesses()
rp, sbl, web = W["rp"], W["sbl"], W["web"]
pm = R.load_pmarks()
order = [(c, v) for c in sorted(R.LAST_VERSE) for v in range(1, R.LAST_VERSE[c] + 1)]
rng = [x for x in order if (21, 1) <= x <= (22, 21)]
def k(r):
    return tuple(int(n) for n in r.split(".")[1:])
starts = {k(r) for r in pm["rp_paragraph_starts"]}
mids = {k(r): v for r, v in pm["rp_paragraph_midverse_offsets"].items()} if isinstance(pm["rp_paragraph_midverse_offsets"], dict) else {k(r): None for r in pm["rp_paragraph_midverse_offsets"]}
webst = pm.get("web_paragraph_starts")
webs = {k(r) for r in webst} if isinstance(webst, list) else set()
signs = {k(r) for r in pm["sbl_variant_sites"]}
diff = {k(r) for r in pm["rp_sbl_differences"]}
fnv = pm.get("web_footnote_verses")
fns = {k(r) for r in fnv} if isinstance(fnv, list) else set()
dinv = json.loads((BK / "rev_device_inventory.json").read_text(encoding="utf-8"))
csc = dinv["citation_sweep_constants"]
role = csc["family_role"]
hits = {}
for f in role:
    for x in csc[f + "_PAIRS"]:
        x = tuple(x)
        if x in rng:
            hits.setdefault(x, []).append(f)
lines = []
for x in rng:
    tag = []
    if x in starts: tag.append("RPSTART")
    if x in mids: tag.append("RPMID=%s" % (mids[x],))
    if x in webs: tag.append("WEBPARA")
    if x in signs: tag.append("SIGN")
    if x in diff: tag.append("DIFF")
    if x in fns: tag.append("WEBFN")
    lines.append("=== %d:%d %s FAM=%s" % (x[0], x[1], " ".join(tag), ",".join(sorted(hits.get(x, [])))))
    lines.append("RP : " + rp[x])
    if x in diff or x in signs:
        lines.append("SBL: " + sbl[x])
    lines.append("WEB: " + web[x])
(OUT / "w10_text.txt").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
print("pm keys:", sorted(pm.keys()))
print("types:", type(pm["rp_paragraph_midverse_offsets"]).__name__, type(webst).__name__, type(fnv).__name__)
print("attribution:", json.dumps(dinv["attribution"], ensure_ascii=False))
print("families in range:", sorted({f for v in hits.values() for f in v}))
print("lines written", len(lines))
