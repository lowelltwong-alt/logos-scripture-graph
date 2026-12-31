import sys, json
sys.dont_write_bytecode = True
SPREV = r"C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Rev"
sys.path.insert(0, SPREV + "/tools")
import rev_lib as R
W = R.load_witnesses(); rp, sbl, web = W["rp"], W["sbl"], W["web"]
pm = R.load_pmarks()
order = [(c, v) for c in sorted(R.LAST_VERSE) for v in range(1, R.LAST_VERSE[c] + 1)]
pos = {x: i for i, x in enumerate(order)}
lo, hi = pos[(8,1)], pos[(11,19)]
k = lambda r: tuple(int(n) for n in r.split(".")[1:])
starts = {k(r) for r in pm["rp_paragraph_starts"]}
mids = pm["rp_paragraph_midverse_offsets"]
signs = {k(r) for r in pm["sbl_variant_sites"]}
diff = {k(r) for r in pm["rp_sbl_differences"]}
webp = pm.get("web_paragraph_starts")
fn = pm.get("web_footnote_verses")
print("pmarks keys:", list(pm.keys()))
out = []
for x in order[lo:hi+1]:
    flags = []
    if x in starts: flags.append("RP_PIL")
    if "Rev.%d.%d" % x in mids: flags.append("RP_MID")
    if x in signs: flags.append("SIGN")
    if x in diff: flags.append("DIFF")
    out.append("== %d:%d %s" % (x[0], x[1], " ".join(flags)))
    out.append("RP : " + rp[x])
    if x in diff or x in signs:
        out.append("SBL: " + sbl[x])
    out.append("WEB: " + web[x])
open(r"C:/Users/lowel/AppData/Local/Temp/claude/s/436798171448/scratchpad/rev_w/lane_W5/work/w5_text.txt", "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
print("written", len(out))
