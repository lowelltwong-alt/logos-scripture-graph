import sys, json
sys.dont_write_bytecode = True
SPR = r"C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Rom"
sys.path.insert(0, SPR + "/tools")
import rom_lib as R
w = R.load_witnesses(); pm = R.load_pmarks()
d = json.load(open(SPR + "/rom_device_inventory.json", encoding="utf-8"))
order = [(c, v) for c in sorted(R.LAST_VERSE) for v in range(1, R.LAST_VERSE[c] + 1)]
i0, i1 = order.index((6, 14)), order.index((8, 18))
rng = order[i0:i1 + 1]
k = lambda r: tuple(int(n) for n in r.split(".")[1:]) if r.startswith("Rom.") else tuple(int(n) for n in r.split(":"))
def S(lst): return {k(x) if isinstance(x, str) else tuple(x) for x in lst}
rpp = S(pm["rp_paragraph_starts"]); wp = S(pm["web_paragraph_starts"]); sg = S(pm["sbl_variant_sites"]); df = S(pm["rp_sbl_differences"]); fn = S(pm["web_footnote_verses"])
# device hits per verse
fam = d["citation_sweep_constants"]
hits = {}
for key, val in fam.items():
    if key.endswith("_PAIRS") and not key.endswith("_SBL_ONLY_PAIRS"):
        for p in val:
            hits.setdefault(tuple(p), []).append(key[:-6])
fhits = {}
for fk, fv in d["formulae"].items():
    for x in fv.get("verses_rp", []) or []:
        fhits.setdefault(k(x) if isinstance(x, str) else tuple(x), []).append(fk)
cal = S(json.load(open(SPR + "/strategy_plan_Rom.json", encoding="utf-8"))["cal_no_onset"]["verses_web"])
out = open("dump.txt", "w", encoding="utf-8")
for x in rng:
    flags = []
    if x in rpp: flags.append("RP_PILCROW")
    if x in wp: flags.append("WEB_PARA")
    if x in sg: flags.append("SBL_SIGN")
    if x in df: flags.append("DIFF")
    if x in fn: flags.append("WEB_FN")
    if x in cal: flags.append("CAL")
    out.write("== %d:%d %s FAM=%s FORM=%s\n" % (x + (flags, hits.get(x, []), fhits.get(x, []))))
    out.write("RP : %s\nSBL: %s\nWEB: %s\n" % (w["rp"][x], w["sbl"].get(x), w["web"][x]))
out.close()
print(len(rng), "verses dumped")
print(type(d["formulae"]), list(d["formulae"].items())[0][1].keys() if isinstance(d["formulae"], dict) else d["formulae"][0].keys())
