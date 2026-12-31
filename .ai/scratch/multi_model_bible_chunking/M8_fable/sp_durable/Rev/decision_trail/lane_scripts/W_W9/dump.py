import sys, json
sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
sys.path.insert(0, SP + r"\Rev\tools")
import rev_lib as R

w = R.load_witnesses()
rp, sbl, web = w["rp"], w["sbl"], w["web"]
pm = R.load_pmarks()
print("PMARKS KEYS:", sorted(pm.keys()))
def K(r):
    return tuple(int(n) for n in r.split(".")[1:])
starts = {K(r) for r in pm["rp_paragraph_starts"]}
mids = pm["rp_paragraph_midverse_offsets"]
midk = {K(r): v for r, v in mids.items()} if isinstance(mids, dict) else {}
signs = {K(r) for r in pm["sbl_variant_sites"]}
diff = {K(r) for r in pm["rp_sbl_differences"]}
webp = {K(r) for r in pm.get("web_paragraph_starts", [])}
fns = pm.get("web_footnote_verses") or pm.get("web_footnotes") or []
try:
    fnk = {K(r) for r in fns}
except Exception:
    fnk = set()
order = [(c, v) for c in sorted(R.LAST_VERSE) for v in range(1, R.LAST_VERSE[c] + 1)]
lo, hi = (int(sys.argv[1]), int(sys.argv[2])), (int(sys.argv[3]), int(sys.argv[4]))
mode = sys.argv[5] if len(sys.argv) > 5 else "all"
for x in order:
    if not (lo <= x <= hi):
        continue
    flags = []
    if x in starts: flags.append("RPpil")
    if x in midk: flags.append("RPmid%s" % (midk[x],))
    if x in webp: flags.append("WEBpar")
    if x in signs: flags.append("SIGN")
    if x in diff: flags.append("DIFF")
    if x in fnk: flags.append("FN")
    print("== %d:%d [%s]" % (x[0], x[1], " ".join(flags)))
    if mode in ("all", "rp"):
        print(" RP:", rp[x])
    if mode == "all" and (x in diff or x in signs):
        print(" SB:", sbl[x])
    if mode in ("all", "web"):
        print(" WEB:", web[x])
