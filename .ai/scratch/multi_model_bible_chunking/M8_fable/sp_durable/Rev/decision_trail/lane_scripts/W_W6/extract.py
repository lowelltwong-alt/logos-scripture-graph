import sys, json
sys.dont_write_bytecode = True
SPREV = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev"
sys.path.insert(0, SPREV + r"\tools")
import rev_lib as R

wit = R.load_witnesses()
rp, sbl, web = wit["rp"], wit["sbl"], wit["web"]
pm = R.load_pmarks()
order = [(c, v) for c in sorted(R.LAST_VERSE) for v in range(1, R.LAST_VERSE[c] + 1)]
pos = {x: i for i, x in enumerate(order)}
lo, hi = pos[(11, 11)], pos[(14, 5)]
ctx = order[lo:hi + 1]
key = lambda x: "Rev.%d.%d" % x
k2 = lambda r: tuple(int(n) for n in r.split(".")[1:])
starts = {k2(r) for r in pm["rp_paragraph_starts"]}
mids = pm["rp_paragraph_midverse_offsets"]
webp = {k2(r) for r in pm["web_paragraph_starts"]} if isinstance(pm["web_paragraph_starts"], list) else pm["web_paragraph_starts"]
signs = {k2(r) for r in pm["sbl_variant_sites"]}
diff = {k2(r) for r in pm["rp_sbl_differences"]}
out = []
out.append("pmarks keys: %s" % list(pm.keys()))
for x in ctx:
    flags = []
    if x in starts: flags.append("RP_PIL")
    if key(x) in mids: flags.append("RP_MID%s" % (mids[key(x)],))
    if x in webp: flags.append("WEB_P")
    if x in signs: flags.append("SIGN")
    if x in diff: flags.append("DIFF")
    out.append("== %d:%d %s" % (x[0], x[1], " ".join(flags)))
    out.append("RP : " + rp[x])
    if x in diff or x in signs:
        out.append("SBL: " + sbl[x])
    out.append("WEB: " + web[x])
    if x == (12, 17):
        out.append("SBL 12:18: " + sbl[(12, 18)])
open(r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_w\lane_W6\work\span_text.txt", "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")

# device families with pairs in 11:14..14:1
dinv = json.loads(open(SPREV + r"\rev_device_inventory.json", encoding="utf-8").read())
csc = dinv["citation_sweep_constants"]
role = csc["family_role"]
dv = []
w = set(order[pos[(11, 14)]:pos[(14, 1)] + 1])
for f in sorted(role):
    ps = sorted(tuple(p) for p in csc[f + "_PAIRS"])
    hit = [p for p in ps if p in w]
    if hit:
        dv.append("%s [%s]: %s" % (f, role[f], " ".join("%d:%d" % p for p in hit)))
    so = csc.get(f + "_SBL_ONLY_PAIRS")
    if so:
        sh = [tuple(p) for p in so if tuple(p) in w or tuple(p) == (12, 18)]
        if sh:
            dv.append("  %s SBL_ONLY in window: %s" % (f, sh))
dv.append("attribution: " + json.dumps(dinv["attribution"], ensure_ascii=False))
dv.append("family_members keys sample: " + json.dumps({f: csc["family_members"][f] for f in ("VISION", "TRUMPET", "SIGN_OPHTHE", "HEARING", "DOXOLOGY", "THEOPHANY_CATALOGUE", "WOE", "WOE_DEPARTED", "KAI_EDOTHE", "NATIONS_LIST", "PANTOKRATOR_TITLE", "AUDITION", "KAI_IDOU")}, ensure_ascii=False))
open(r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_w\lane_W6\work\span_devices.txt", "w", encoding="utf-8", newline="\n").write("\n".join(dv) + "\n")
print("ok", len(out), len(dv))
