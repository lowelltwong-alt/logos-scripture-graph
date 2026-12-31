# -*- coding: utf-8 -*-
"""Re-measure the byte facts the PB W2 ruling relies on. Prints a compact summary; writes nothing outside work."""
import json, os, re, unicodedata

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB_W2\work"
GR = "\u0370-\u03FF\u1F00-\u1FFF\u0300-\u036F\u2E00-\u2E0F\u2019\u02BC"
RUN = re.compile("[%s]+(?:[ ,\u00B7;.]+[%s]+)*" % (GR, GR))


def load(name):
    d = {}
    for line in open(SP + "\\Rev\\" + name, encoding="utf-8").read().split("\n"):
        if "\t" in line:
            k, v = line.split("\t", 1)
            d[k] = v
    return d


def skel(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c)).lower()


RP, SBL, WEB = load("Rev_rp.txt"), load("Rev_sbl.txt"), load("Rev_web_clean.txt")
rows = [json.loads(l) for l in open(os.path.join(WORK, "W2_rows.jsonl"), encoding="utf-8").read().split("\n") if l.strip()]
R = {r["decision_id"]: r for r in rows}
L = {}
for ln in ("L1", "L1F", "L2", "L2O"):
    L[ln] = json.load(open(SP + "\\Rev\\review\\landed\\lens_%s_W2.json" % ln, encoding="utf-8"))
F = {f["id"]: f for ln in L for f in L[ln]["findings"]}
print("findings", {ln: len(L[ln]["findings"]) for ln in L}, "total", len(F))


def runs(s):
    return [m.group(0).strip(" ,.;\u00B7") for m in RUN.finditer(s)]


# 1 tier sentences
for fid, v in (("L1-W2-001", "Rev.2.4"), ("L1-W2-016", "Rev.3.11")):
    old = F[fid]["exact_correction"]["old"]
    g = runs(old)
    print("1", fid, "greek runs", len(g), "all in RP", v, all(x in RP[v] for x in g), "old count in row", R[F[fid]["row_id"]][F[fid]["field"]].count(old))

# 2 inventory
inv = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
csc = inv["citation_sweep_constants"]
pairs = {k[:-6]: [tuple(x) for x in v] for k, v in csc.items() if k.endswith("_PAIRS")}
print("2 pair sets", len(pairs))


def fam(c, v):
    return sorted(k for k, ps in pairs.items() if (c, v) in ps)


for cv in ((2, 5), (2, 10), (2, 16), (2, 23), (2, 24), (3, 11), (4, 1), (1, 20), (1, 19)):
    print("2 families at", cv, fam(*cv))
cs = inv["formulae"]["coming_soon_any"]
print("2 coming_soon_any keys", sorted(cs.keys()))
wd = cs.get("witness_disagreements")
print("2 witness_disagreements", json.dumps(wd, ensure_ascii=False)[:400])
for d in (wd or []):
    if d.get("verse") == "Rev.2.5":
        q = d["rp_quote"]
        last = q.split()[-1]
        print("2 rp_quote in RP 2:5", q in RP["Rev.2.5"], "| last word in SBL 2:5", last in SBL["Rev.2.5"], "| in SBL 2:16", last in SBL["Rev.2.16"], "| rp_quote in RP 2:16", q in RP["Rev.2.16"])
h = inv.get("how_these_are_used")
hs = json.dumps(h, ensure_ascii=False)
i = hs.find("disagree")
print("2 how_these_are_used:", hs[max(0, i - 60):i + 120])
mt = json.dumps(inv["formulae"].get("meta_tauta_eidon"), ensure_ascii=False)
print("2 meta_tauta_eidon entry chars", len(mt), "has 'first'", "first" in mt.lower(), "has '1st'", "1st" in mt.lower(), "has '1sg'", "1sg" in mt.lower())
# every inventory pair in each span vs signals
miss = []
tot = 0
for r in rows:
    a, b = r["span"].split("-")
    c1, v1 = int(a.split(".")[1]), int(a.split(".")[2])
    c2, v2 = int(b.split(".")[1]), int(b.split(".")[2])
    sig = " | ".join(r["observed_substrate_signals"])
    for k, ps in pairs.items():
        for (c, v) in ps:
            if (c1, v1) <= (c, v) <= (c2, v2):
                tot += 1
                if ("%s %d:%d" % (k, c, v)) not in sig:
                    miss.append((r["decision_id"], k, "%d:%d" % (c, v)))
print("2 inventory pairs in spans", tot, "not in signals", miss)
# C14
lo, he = set(pairs["LETTER_OPENING"]), set(pairs["HEARING"])
plan = json.load(open(SP + r"\Rev\strategy_plan_Rev.json", encoding="utf-8"))
firsts, lasts = {}, {}
for r in rows:
    a, b = r["span"].split("-")
    p = r["parent_collection"][:3]
    fa = (int(a.split(".")[1]), int(a.split(".")[2]))
    lb = (int(b.split(".")[1]), int(b.split(".")[2]))
    firsts.setdefault(p, fa)
    lasts[p] = lb
print("2 C14", {p: (firsts[p] in lo, lasts[p] in he) for p in firsts})
print("2 VICTOR", sorted(x for x in pairs["VICTOR"] if x[0] in (2, 3)), "HEARING", sorted(x for x in he if x[0] in (2, 3)))

# 3 L2O-001: order of words in RP 1:17
ev = F["L2O-W2-001"]["evidence"][0]
g = runs(ev)
v = RP["Rev.1.17"]
g2 = runs(R["W2-001"]["boundary_rationale"])
lw = [x for x in g2 if x in v]
print("3 runs from L2O-001 ev[0]:", len(g), "positions in RP 1:17", [v.find(x) for x in g], "| row's 1:17 quote position", [(v.find(x)) for x in lw], "| verse length", len(v))
print("3 same verbs in SBL 1:17", [x in SBL["Rev.1.17"] for x in g])
# 4 L2O-002: stars and lampstands
new = F["L2O-W2-002"]["exact_correction"]["new"]
g = runs(new)
print("4 runs in L2O-002 new", len(g), "in RP 2:1", [x in RP["Rev.2.1"] for x in g])
stems = [skel(x.split()[-1])[:5] for x in g]
for vv in ("Rev.1.17", "Rev.1.18", "Rev.1.19", "Rev.1.20", "Rev.2.1"):
    print("4 stems", [len(s) for s in stems], "in", vv, "rp", [s in skel(RP[vv]) for s in stems], "sbl", [s in skel(SBL[vv]) for s in stems])
# 5 L2O-005
new = F["L2O-W2-005"]["exact_correction"]["new"]
g = runs(new)
print("5 runs", len(g), "first in RP 2:9", g[0] in RP["Rev.2.9"], "second in RP 2:10", g[1] in RP["Rev.2.10"], "equal", g[0] == g[1])

# 6 extract
W = {}
LEM = {}
with open(SP + r"\Rev\review\extracts\W2_word_study.v1.jsonl", encoding="utf-8") as f:
    for i, line in enumerate(f):
        if i == 0:
            continue
        o = json.loads(line)
        if "id" in o:
            W[o["id"]] = o
        else:
            LEM[o["key"]] = o
print("6 word rows", len(W), "lemma rows", len(LEM))


def pc(i):
    o = W.get(i)
    if not o:
        return "%s:ABSENT" % i
    dec = o["parse_decoded"]
    dv = dec.get("value") if isinstance(dec, dict) else dec
    if isinstance(dv, dict):
        dv = "/".join(str(x) for x in dv.values())
    return "%s=%s[%s|%s|%s] twin=%s" % (i, o["parse_code"]["value"], dv, o["parse_code"]["tier"], dec.get("src") if isinstance(dec, dict) else "", (o.get("twin") or {}).get("value"))


for i in ("rp:Rev.2.23:22", "sbl:Rev.2.23:22", "rp:Rev.2.23:27", "sbl:Rev.2.23:27", "rp:Rev.2.24:0", "sbl:Rev.2.24:0", "rp:Rev.2.24:1", "rp:Rev.2.24:2", "sbl:Rev.2.24:2", "rp:Rev.2.24:4", "rp:Rev.2.20:3",
          "rp:Rev.2.9:12", "rp:Rev.2.10:1", "rp:Rev.2.10:3", "rp:Rev.2.10:22",
          "rp:Rev.2.27:8", "rp:Rev.2.27:11", "sbl:Rev.2.27:11", "rp:Rev.2.27:14", "sbl:Rev.2.28:2", "rp:Rev.3.14:11", "sbl:Rev.3.14:11"):
    print("6", pc(i))
sec = []
for i, o in W.items():
    if o["witness"] != "rp":
        continue
    m = re.match(r"rp:Rev\.(\d+)\.(\d+):(\d+)", i)
    c, v, n = int(m.group(1)), int(m.group(2)), int(m.group(3))
    if c == 2 and 18 <= v <= 24:
        code = o["parse_code"]["value"]
        if re.match(r"P-2", code) or re.search(r"-2[SP]$", code):
            sec.append((v, n, code))
sec.sort()
print("6 second-person RP tokens 2:18-2:24:", " ".join("%d:%d=%s" % x for x in sec))
# end_review tokens of both Greek lenses
er = {}
for ln in ("L2", "L2O"):
    for e in L[ln].get("end_review", []):
        for t in e["tokens"]:
            er.setdefault(t, set()).add(ln)
for t in sorted(er):
    print("6 ER", sorted(er[t]), pc(t))
# all twin pairs: gender/number/case disagreement on decoded values (both dict decodes only if available)
o = W["rp:Rev.3.4:11"]
print("6 sample parse_decoded 3:4:11 rp", json.dumps(o["parse_decoded"], ensure_ascii=False)[:260])
print("6 sample parse_decoded 3:4:11 sbl", json.dumps(W["sbl:Rev.3.4:11"]["parse_decoded"], ensure_ascii=False)[:260])
# Abbott-Smith unnumbered keys cited by the lenses?
for ln in ("L2", "L2O"):
    s = json.dumps(L[ln], ensure_ascii=False)
    print("6", ln, "mentions K_AS_LEMMA_UNNUMBERED", s.count("K_AS_LEMMA_UNNUMBERED"), "abbott", s.lower().count("abbott"))

# 7 strategy
st = open(SP + r"\Rev\book_strategy_Rev.md", encoding="utf-8").read()
for pat in ("may take three", "Length and balance are never reasons", "license nothing", "narrative verb", "Texture signals", "a row onset only"):
    for m in re.finditer(re.escape(pat), st):
        ls = st.rfind("\n", 0, m.start()) + 1
        le = st.find("\n", m.end())
        line = st[ls:le]
        k = m.start() - ls
        print("7 [%s] line %d: ...%s..." % (pat, st.count("\n", 0, m.start()) + 1, line[max(0, k - 230):k + 200]))
print("7 'ceiling' count in strategy", st.lower().count("ceiling"))

# 8 pmarks
pm = json.load(open(SP + r"\Rev\pmarks_Rev.json", encoding="utf-8"))
print("8 pmarks keys", list(pm.keys()))


def walk(o, path, hits, targets):
    if isinstance(o, dict):
        for k, v in o.items():
            if k in targets:
                hits.append(path + "/" + k)
            walk(v, path + "/" + k, hits, targets)
    elif isinstance(o, list):
        if o in ([2, 24], [3, 1], [2, 1], [4, 1], [1, 20]):
            hits.append(path + "=" + json.dumps(o))
        for x in o:
            if isinstance(x, str) and x in targets:
                hits.append(path + "~" + x)
            elif isinstance(x, (dict, list)):
                walk(x, path, hits, targets)
    elif isinstance(o, str) and o in targets:
        hits.append(path + "~" + o)


hits = []
walk(pm, "", hits, {"Rev.2.24", "Rev.3.1", "Rev.2.1", "Rev.4.1", "Rev.1.20", "Rev.2.23", "Rev.2.5"})
print("8 pmarks hits", sorted(set(hits)))

# 9 departures
dp = json.load(open(SP + r"\Rev\rev_web_departures.v1.json", encoding="utf-8"))
ds = json.dumps(dp, ensure_ascii=False)
line = [x for x in R["W2-005"]["device_notes"].split("\n") if x.startswith("RP has a 3sg")][0]
print("9 departure line verbatim in departures file", line in ds, "| entries naming chapter 2 or 3:", sorted(set(re.findall(r"Rev\.[23]\.\d+", ds))))
# 10 web quotes
for rid in R:
    for fld in ("boundary_rationale", "strongest_rejected_alternative", "device_notes"):
        for m in re.finditer("\u201c([^\u201d]+)\u201d \\(web:(Rev\\.\\d+\\.\\d+)\\)", R[rid][fld]):
            print("10 web quote", rid, m.group(2), m.group(1) in WEB[m.group(2)])
# 11 Greek runs of the rows: each in some cited verse of the row's string
bad = 0
n = 0
for r in rows:
    strs = [r["boundary_rationale"], r["strongest_rejected_alternative"], r["device_notes"]] + r["boundary_evidence_refs"]
    for s in strs:
        for g in runs(s):
            n += 1
            if not any(g in t for t in RP.values()) and not any(g in t for t in SBL.values()):
                bad += 1
print("11 greek runs in rows", n, "found in no verse of either witness", bad)
# 12 phase0 rule keys
for nm, key in ((r"\Rev\phase0_landed\T1B\t1_ruling_t1b.json", "writer_brief_rules"), (r"\Rev\phase0_landed\T3B\t3_ruling_t3b.json", "writer_brief_bindings"), (r"\Rev\phase0_landed\FXB\fx_ruling_fxb.json", "writer_brief_bindings")):
    v = json.load(open(SP + nm, encoding="utf-8")).get(key)
    s = json.dumps(v, ensure_ascii=False, indent=1)
    open(os.path.join(WORK, "rules_" + nm.split("\\")[-1] + ".txt"), "w", encoding="utf-8", newline="\n").write(s)
    print("12", nm.split("\\")[-1], key, "chars", len(s), "items", len(v) if hasattr(v, "__len__") else "?")
