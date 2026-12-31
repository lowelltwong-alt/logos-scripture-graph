import json, re, sys, importlib.util, unicodedata
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1F_W10"
spec = importlib.util.spec_from_file_location("rev_lib", SP + r"\Rev\tools\rev_lib.py")
rev_lib = importlib.util.module_from_spec(spec); spec.loader.exec_module(rev_lib)
gl = sys.modules["greek_lib"]
skel = gl.skeleton
def tsv(p):
    d = {}
    for l in open(p, encoding="utf-8").read().split("\n"):
        if "\t" in l:
            r, t = l.split("\t", 1)
            m = re.match(r"Rev\.(\d+)\.(\d+)$", r)
            if m: d[(int(m.group(1)), int(m.group(2)))] = t
    return d
RP = tsv(SP + r"\Rev\Rev_rp.txt"); SBL = tsv(SP + r"\Rev\Rev_sbl.txt"); WEB = tsv(SP + r"\Rev\Rev_web_clean.txt")
print("verses rp/sbl/web", len(RP), len(SBL), len(WEB))
print("LAST_VERSE22", rev_lib.LAST_VERSE[22], rev_lib.GREEK_LAST_VERSE[22], rev_lib.SBL_LAST_VERSE[22], "WJ", len(rev_lib.WJ_SPACE_VERSES))
rows = [json.loads(l) for l in open(OUT + r"\work\W10_rows.jsonl", encoding="utf-8") if l.strip()]
dev = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
pm = json.load(open(SP + r"\Rev\pmarks_Rev.json", encoding="utf-8"))
plan = json.load(open(SP + r"\Rev\strategy_plan_Rev.json", encoding="utf-8"))
dep = json.load(open(SP + r"\Rev\rev_web_departures.v1.json", encoding="utf-8"))
def inrange(c, v, lo=(21, 8), hi=(22, 21)):
    return lo <= (c, v) <= hi
# ---- B devices
csc = dev["citation_sweep_constants"]
print("\n## family_role:", json.dumps(csc.get("family_role"), ensure_ascii=False)[:1500])
famv = {}
for k, v in csc.items():
    if k.endswith("_PAIRS") and isinstance(v, list):
        for p in v:
            if isinstance(p, list) and len(p) == 2 and inrange(p[0], p[1]):
                famv.setdefault((p[0], p[1]), []).append(k[:-6])
print("## families by verse 21:8-22:21 (PAIRS):")
for k in sorted(famv): print("  %d:%d" % k, famv[k])
fkv = {}
for k, e in dev["formulae"].items():
    if isinstance(e, dict):
        for kk, vv in e.items():
            if kk in ("rp_verses", "verses_rp", "rp"):
                pass
        s = json.dumps(e, ensure_ascii=False)
        for m in re.finditer(r"Rev\.(21|22)\.(\d+)", s):
            c, v = int(m.group(1)), int(m.group(2))
            if inrange(c, v): fkv.setdefault((c, v), set()).add(k)
print("## formula keys mentioning verse (any field):")
for k in sorted(fkv): print("  %d:%d" % k, sorted(fkv[k]))
print("## formula entry fields:", list(next(iter(dev["formulae"].values())).keys()))
# ---- C marks
def rng(lst): return [r for r in lst if (lambda m: inrange(int(m.group(1)), int(m.group(2)), (21, 9), (22, 21)))(re.match(r"Rev\.(\d+)\.(\d+)", r))]
print("\n## RP pilcrow starts 21:9-22:21:", rng(pm["rp_paragraph_starts"]))
print("## RP midverse:", rng(list(pm["rp_paragraph_midverse"].keys())))
signs = rng(list(pm["sbl_variant_sites"].keys())); diffs = rng(pm["rp_sbl_differences"])
print("## SBL sign verses:", signs)
print("## RP/SBL diff verses:", diffs)
print("## cal_no_onset has 21:9, 22:8, 22:6, 22:16:", [x in plan["cal_no_onset"]["verses_web"] for x in ("21:9", "22:8", "22:6", "22:16")], "sample", plan["cal_no_onset"]["verses_web"][-3:])
print("## departures in range:", [d["ref"] for d in dep["departure_list"] if rng([d["ref"]])], "all:", [d["ref"] for d in dep["departure_list"]])
for r in rows:
    m = re.match(r"Rev\.(\d+)\.(\d+)-Rev\.(\d+)\.(\d+)", r["span"]); a = (int(m.group(1)), int(m.group(2))); b = (int(m.group(3)), int(m.group(4)))
    f = lambda L: [x.replace("Rev.", "").replace(".", ":") for x in L if a <= tuple(int(t) for t in x[4:].split(".")) <= b]
    print("  ", r["decision_id"], r["span"], "| signs", f(signs), "| diffs", f(diffs))
# ---- A collation
GK = re.compile(r"[\u0370-\u03ff\u1f00-\u1fff][\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f\u2019\u02bc'’,.;·\u0387 \u2e00-\u2e05]*[\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f\u2019\u2e00-\u2e05]|[\u2e00-\u2e05][\u0370-\u03ff\u1f00-\u1fff][^()\[\]A-Za-z0-9]*[\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f\u2e00-\u2e05]")
TAG = re.compile(r"(rp|sbl):Rev\.(\d+)\.(\d+)")
tot = 0; bad = []; allruns = []
def chk(rid, field, s, head=None):
    global tot
    for m in GK.finditer(s):
        g = m.group(0).rstrip(" ,.;")
        nxt = TAG.search(s, m.end())
        tag = None
        if nxt and nxt.start() - m.end() <= 3: tag = (nxt.group(1), int(nxt.group(2)), int(nxt.group(3)))
        elif head: tag = head
        tot += 1
        src = None
        if tag:
            W = RP if tag[0] == "rp" else SBL
            if g in W.get((tag[1], tag[2]), ""): src = "%s:%d:%d" % tag
        if not src:
            hits = [("rp", k) for k, t in RP.items() if g in t] + [("sbl", k) for k, t in SBL.items() if g in t]
            bad.append((rid, field, g, tag, hits[:4]))
        allruns.append((rid, field, g, tag, src))
for r in rows:
    for f in ("boundary_rationale", "strongest_rejected_alternative", "device_notes", "literature_type_guess"):
        chk(r["decision_id"], f, r[f])
    for e in r["boundary_evidence_refs"]:
        h = TAG.match(e); chk(r["decision_id"], "boundary_evidence_refs", e, (h.group(1), int(h.group(2)), int(h.group(3))) if h else None)
    for e in r["observed_substrate_signals"]:
        chk(r["decision_id"], "observed_substrate_signals", e)
print("\n## Greek runs", tot, "not found at cited verse:", len(bad))
for b in bad: print("   ", b)
json.dump(allruns, open(OUT + r"\work\row_greek_runs.json", "w", encoding="utf-8", newline="\n"), ensure_ascii=False)
# rule 10: RP quotes at diff verses: contiguous in SBL (skeleton)?
print("## RP quotes at difference verses, skeleton-contiguous in SBL verse? and row has sbl disclosure at verse")
seen = set()
for rid, field, g, tag, src in allruns:
    if tag and tag[0] == "rp" and src and "Rev.%d.%d" % (tag[1], tag[2]) in pm["rp_sbl_differences"]:
        key = (rid, g, tag)
        if key in seen: continue
        seen.add(key)
        sb = SBL.get((tag[1], tag[2]), "")
        cont = (" " + skel(g) + " ") in (" " + skel(sb) + " ")
        row = [r for r in rows if r["decision_id"] == rid][0]
        disc = ("sbl:Rev.%d.%d" % (tag[1], tag[2])) in json.dumps(row, ensure_ascii=False)
        # sign inside the matching sbl stretch?
        if not cont or not disc:
            print("   ", rid, "%d:%d" % (tag[1], tag[2]), g, "| contiguous_in_sbl", cont, "| sbl disclosed in row", disc)
# ---- E measures
def lcr(a, b):
    A = skel(a).split(); B = skel(b).split(); best = (0, "")
    for i in range(len(A)):
        for j in range(len(B)):
            k = 0
            while i + k < len(A) and j + k < len(B) and A[i + k] == B[j + k]: k += 1
            if k > best[0]: best = (k, " ".join(A[i:i + k]))
    return best
print("\n## shared skeleton runs")
for x, y in (((21, 9), (17, 1)), ((22, 9), (19, 10)), ((22, 6), (1, 1)), ((22, 5), (21, 25)), ((22, 6), (19, 9))):
    print("  ", x, y, lcr(RP[x], RP[y]))
def vs_skel(q): return sorted(k for k, t in RP.items() if (" " + skel(q) + " ") in (" " + skel(t) + " "))
def vs_sub(q): return sorted(k for k, t in RP.items() if q in skel(t))
print("## skeleton 'εδειξεν μοι' verses:", vs_skel("ἔδειξέν μοι"), "| substring 'εδειξε':", vs_sub("εδειξε"))
print("## skeleton 'ερχομαι ταχυ':", vs_skel("ἔρχομαι ταχύ"))
print("## 'μαρτυρ' in 21:9-22:21:", [k for k in vs_sub("μαρτυρ") if inrange(k[0], k[1], (21, 9))])
print("## 22:11 count ἔτι:", RP[(22, 11)].count("ἔτι"))
print("## skeleton 'και λεγει μοι' verses:", vs_skel("Καὶ λέγει μοι"))
print("## skeleton 'ερχου':", vs_skel("ἔρχου"), "| 'αμην':", [k for k in vs_skel("Ἀμήν") if k[0] >= 19])
# ---- texts
print("\n## RP text")
for k in [(21, 8), (21, 9), (21, 10), (21, 11), (21, 14), (21, 15), (21, 21), (21, 22), (21, 27), (22, 1), (22, 5)] + [(22, v) for v in range(6, 22)]:
    t = RP[k]
    if k[0] == 21 and len(t) > 230: t = t[:150] + " ... " + t[-70:]
    print("  %d:%d" % k, t)
print("## SBL text 22:6-22:21 (diff verses only)")
for v in range(6, 22):
    if "Rev.22.%d" % v in pm["rp_sbl_differences"] or "Rev.22.%d" % v in pm["sbl_variant_sites"]:
        print("  22:%d" % v, SBL[(22, v)])
print("## WEB 22:14:", WEB[(22, 14)][:120])
# ---- register lexicon
LEX = ["sequel", "flashback", "recapitulat", "parallel account", "cycle", "preteri", "historicis", "futuris", "idealis", "millenni", "Rome", "Roman", "church", "papa", "Christ ", "Daniel", "Ezekiel", "Isaiah", "Genesis", "Zechariah", "Old Testament", "majuscule", "minuscule", "earlier", "later", "previous", "again", "then "]
print("\n## lexicon hits")
for r in rows:
    s = json.dumps(r, ensure_ascii=False)
    h = [(w, len(re.findall(re.escape(w), s))) for w in LEX if w in s]
    dec = re.findall(r"(?<!Rev\.)(?<![\d.])\b\d+\.\d+\b", s)
    cq = re.findall(r"[“”\"]", " ".join([r["boundary_rationale"], r["device_notes"], r["strongest_rejected_alternative"]]))
    print("  ", r["decision_id"], h, "decimals", dec[:5], "quote-marks", len(cq))
