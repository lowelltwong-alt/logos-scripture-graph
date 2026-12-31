import json, re, sys, unicodedata
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_PBRW2\work"
rid = sys.argv[1]
def lines(f):
    d = {}
    for ln in open(SP + "\\Rev\\" + f, encoding="utf-8", newline="").read().split("\n"):
        if "\t" in ln:
            k, v = ln.split("\t", 1)
            d[k] = v
    return d
RP, SBL = lines("Rev_rp.txt"), lines("Rev_sbl.txt")
rows = [json.loads(x) for x in open(OUT + r"\W2_rows.jsonl", encoding="utf-8", newline="").read().split("\n") if x.strip()]
row = [r for r in rows if r["decision_id"] == rid][0]
print("rows in part", len(rows), [(r["decision_id"], r["span"]) for r in rows])
m = re.match(r"Rev\.(\d+)\.(\d+)-Rev\.(\d+)\.(\d+)", row["span"])
c1, v1, c2, v2 = map(int, m.groups())
order = list(RP.keys())
i1, i2 = order.index("Rev.%d.%d" % (c1, v1)), order.index("Rev.%d.%d" % (c2, v2))
span = order[i1:i2 + 1]
ctx = order[i1 - 1:i2 + 2]
print("span", span, "ctx-edges", ctx[0], ctx[-1])
def clip(s, n=230):
    return s if len(s) <= 2 * n else s[:n] + " [...] " + s[-n:]
for r in (ctx[0], span[0], span[-1], ctx[-1]):
    print("RP ", r, clip(RP[r]))
    print("SBL", r, clip(SBL[r]))
pm = json.load(open(SP + r"\Rev\pmarks_Rev.json", encoding="utf-8"))
print("rp_starts", [r for r in ctx if r in pm["rp_paragraph_starts"]])
print("rp_mid", {r: pm["rp_paragraph_midverse_offsets"][r] for r in ctx if r in pm["rp_paragraph_midverse_offsets"]})
for r, offs in pm["rp_paragraph_midverse_offsets"].items():
    if r in ctx:
        for o in offs:
            print("  mid", r, o, repr(RP[r][max(0, o - 30):o]), "|", repr(RP[r][o:o + 30]))
print("web_starts", [r for r in ctx if r in pm["web_paragraph_starts"]], "web_mid", [r for r in ctx if r in pm["web_paragraph_midverse"]])
print("sbl_sites", {r: pm["sbl_variant_sites"][r] for r in ctx if r in pm["sbl_variant_sites"]})
print("rp_sbl_diff", [r for r in ctx if r in pm["rp_sbl_differences"]])
print("web_fn", {r: pm["web_footnote_verses"][r] for r in ctx if r in pm["web_footnote_verses"]})
dv = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
f0 = next(iter(dv["formulae"].values()))
print("formula entry keys", list(f0.keys()))
def refs_in(o, path=""):
    if isinstance(o, dict):
        for k, v in o.items():
            yield from refs_in(v, path + "/" + str(k))
            if isinstance(k, str) and re.fullmatch(r"Rev\.\d+\.\d+", k):
                yield path, k
    elif isinstance(o, list):
        for v in o:
            yield from refs_in(v, path)
    elif isinstance(o, str) and re.fullmatch(r"Rev\.\d+\.\d+", o):
        yield path, o
hits = {}
for name, ent in dv["formulae"].items():
    for p, r in refs_in(ent):
        if r in ctx:
            hits.setdefault(r, set()).add(name)
for r in ctx:
    print("DEV", r, sorted(hits.get(r, [])))
dep = json.load(open(SP + r"\Rev\rev_web_departures.v1.json", encoding="utf-8"))
print("departures in ctx", [d["ref"] for d in dep["departure_list"] if d["ref"] in ctx])
# Greek runs
GR = re.compile(r"[\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f][\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f \u2019',.;\u00b7\u0387\u2e00-\u2e2f]*[\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f.;\u2019]")
def strings(o, path=""):
    if isinstance(o, dict):
        for k, v in o.items():
            yield from strings(v, path + "/" + str(k))
    elif isinstance(o, list):
        for i, v in enumerate(o):
            yield from strings(v, path + "[%d]" % i)
    elif isinstance(o, str):
        yield path, o
n = ok = 0
for p, s in strings(row):
    for g in GR.findall(s):
        g2 = g.rstrip(" ,.;")
        n += 1
        inrp = [r for r in order if g2 in RP[r]]
        insb = [r for r in SBL if g2 in SBL[r]]
        if (inrp and any(r in ctx for r in inrp)) or (insb and any(r in ctx for r in insb)):
            ok += 1
            tag = "rp" if any(r in ctx for r in inrp) else "SBL-only"
            if tag != "rp":
                print("  GREEK sbl-only", p, g2, [r for r in insb if r in ctx])
        else:
            print("  GREEK FAIL", p, repr(g2), inrp[:3], insb[:3])
print("greek runs", n, "collate in ctx", ok)
print("field lens", {k: (len(v) if isinstance(v, (str, list)) else v) for k, v in row.items()})
