import json, re, sys, importlib.util
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W2"
spec = importlib.util.spec_from_file_location("rev_lib", SP + r"\Rev\tools\rev_lib.py")
rev_lib = importlib.util.module_from_spec(spec); sys.modules["rev_lib"] = rev_lib; spec.loader.exec_module(rev_lib)
skel = getattr(rev_lib, "skeleton", None) or sys.modules["greek_lib"].skeleton
W = rev_lib.load_witnesses()
RP, SBL = W["rp"], W["sbl"]
lines = []
def P(*a):
    lines.append(" ".join(str(x) for x in a))
def short(v, n=300):
    s = json.dumps(v, ensure_ascii=False)
    return s if len(s) <= n else s[:n] + "...(%d)" % len(s)
P("witness keys", list(W.keys()), "rp", len(RP), "sbl", len(SBL), "skeleton fn", skel.__module__)
rows = [json.loads(l) for l in open(OUT + r"\work\W2_rows.jsonl", encoding="utf-8").read().split("\n") if l.strip()]
pm = json.load(open(SP + r"\Rev\pmarks_Rev.json", encoding="utf-8"))
dev = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
dep = json.load(open(SP + r"\Rev\rev_web_departures.v1.json", encoding="utf-8"))
plan = json.load(open(SP + r"\Rev\strategy_plan_Rev.json", encoding="utf-8"))
def k(r):
    m = re.match(r"Rev\.(\d+)\.(\d+)$", r); return (int(m.group(1)), int(m.group(2)))
ORDER = sorted(RP.keys())
def span_verses(sp):
    a, b = sp.split("-"); a, b = k(a), k(b)
    return [v for v in ORDER if a <= v <= b]
G = "[\u2e00-\u2e05]?[\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f\u2019\u02bc]*[\u0370-\u03ff\u1f00-\u1fff][\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f\u2019\u02bc]*"
RUN = re.compile(G + "(?:[,\u00b7.;]? " + G + ")*")
REFP = re.compile(r"\s*\((rp|sbl|web):Rev\.(\d+)\.(\d+)\)")
LEAD = re.compile(r"^(rp|sbl|web):Rev\.(\d+)\.(\d+)(?:-Rev\.(\d+)\.(\d+))?")
SIG = "\u2e00\u2e01\u2e02\u2e03\u2e04\u2e05"
def sbl_tokens(text):
    out = []; inside = False
    for t in text.split(" "):
        has = any(c in SIG for c in t)
        opens = ("\u2e02" in t) or ("\u2e04" in t)
        closes = ("\u2e03" in t) or ("\u2e05" in t)
        st = inside or has
        if opens: inside = True
        if closes: inside = False
        out.append((t, skel(t).strip(), st))
    return out
def disclose_test(q, c, v):
    qs = skel(q).split()
    toks = [(t, s, f) for (t, s, f) in sbl_tokens(SBL[(c, v)]) if s]
    flat = []
    for t, s, f in toks:
        for part in s.split():
            flat.append((part, f, t))
    n = len(qs)
    for i in range(len(flat) - n + 1):
        if [x[0] for x in flat[i:i + n]] == qs:
            signed = [x[2] for x in flat[i:i + n] if x[1]]
            return True, signed
    return False, []
DIFF = set(k(r) for r in pm["rp_sbl_differences"])
SIGNV = set(k(r) for r in pm["sbl_variant_sites"] if r != "Rev.12.18")
STARTS = set(k(r) for r in pm["rp_paragraph_starts"])
MID = {k(r): o for r, o in pm["rp_paragraph_midverse_offsets"].items()}
FN = {k(r): n for r, n in pm["web_footnote_verses"].items()}
WEBP = set(k(r) for r in pm["web_paragraph_starts"])
total_runs = 0; bad = 0
for r in rows:
    rid = r["decision_id"]; sv = span_verses(r["span"])
    P("=====", rid, r["span"], "verses", len(sv))
    nxt = ORDER[ORDER.index(sv[-1]) + 1]; prv = ORDER[ORDER.index(sv[0]) - 1]
    P(" MARKS rp starts in span:", [v for v in sv if v in STARTS], "next", nxt, nxt in STARTS, "prev", prv, prv in STARTS, "| mid:", {v: MID[v] for v in sv if v in MID})
    for v in sv:
        if v in MID:
            body = RP[v]
            for o in MID[v]:
                P("   mid", v, o, "before=[" + body[max(0, o - 14):o] + "] after=[" + body[o:o + 14] + "]")
    P(" SIGN verses in span:", [v for v in sv if v in SIGNV])
    P(" DIFF verses in span:", [v for v in sv if v in DIFF])
    P(" WEB fn in span:", {v: FN[v] for v in sv if v in FN}, "| WEB para starts:", [v for v in sv if v in WEBP])
    P(" row sign sentence:", [l for l in r["device_notes"].split("\n") if "SBLGNT sign" in l])
    P(" row fn sentence:", [l for l in r["device_notes"].split("\n") if "footnote markers" in l])
    # greek runs
    fields = []
    for f, val in r.items():
        if isinstance(val, str):
            fields.append((f, None, val))
        elif isinstance(val, list):
            for i, x in enumerate(val):
                if isinstance(x, str):
                    fields.append((f, i, x))
    seen = {}
    for f, i, s in fields:
        lead = LEAD.match(s) if f == "boundary_evidence_refs" else None
        for m in RUN.finditer(s):
            q = m.group(0); total_runs += 1
            rm = REFP.match(s, m.end())
            if rm:
                wit, c, v = rm.group(1), int(rm.group(2)), int(rm.group(3)); vs = [(c, v)]
            elif lead:
                wit = lead.group(1); a = (int(lead.group(2)), int(lead.group(3)))
                b = (int(lead.group(4)), int(lead.group(5))) if lead.group(4) else a
                vs = [x for x in ORDER if a <= x <= b]
            else:
                wit, vs = None, []
            src = SBL if wit == "sbl" else RP
            ok = any(q in src.get(x, "") for x in vs)
            if not ok:
                bad += 1
                P("  !! RUN NOT FOUND", rid, f, i, repr(q), "cited", wit, vs, "| rp verses with it:", [x for x in ORDER if q in RP[x]][:5], "sbl:", [x for x in SBL if q in SBL[x]][:5])
                continue
            if wit == "rp":
                c, v = vs[0] if len(vs) == 1 else [x for x in vs if q in RP[x]][0]
                key = (q, c, v)
                if key in seen:
                    continue
                cont, signed = disclose_test(q, c, v)
                hasdisc = ("sbl:Rev.%d.%d" % (c, v)) in json.dumps(r, ensure_ascii=False)
                seen[key] = 1
                flag = ""
                if (c, v) in DIFF and (not cont or signed):
                    flag = "  <<< DUTY" + ("" if hasdisc else " NO sbl: token in row")
                if (not cont or signed) or (c, v) in DIFF:
                    P("  q", (c, v), repr(q), "diffverse", (c, v) in DIFF, "contig_in_sbl", cont, "signed_tokens", signed, flag)
    # device signals
    csc = dev["citation_sweep_constants"]
    for sig in r["observed_substrate_signals"]:
        m = re.match(r"([A-Z_]+) (\d+):(\d+)", sig)
        if m and (m.group(1) + "_PAIRS") in csc:
            if [int(m.group(2)), int(m.group(3))] not in csc[m.group(1) + "_PAIRS"]:
                P("  !! device signal not in pairs:", sig)
        elif m:
            P("  ?? no pairs set for", sig)
    for fam, prs in csc.items():
        if fam.endswith("_PAIRS") and not fam.endswith("SBL_ONLY_PAIRS") and isinstance(prs, list):
            for c, v in prs:
                if (c, v) in sv and not any(s.startswith(fam[:-6] + " %d:%d" % (c, v)) for s in r["observed_substrate_signals"]):
                    P("  -- inventory pair not in row signals:", fam[:-6], (c, v))
P("TOTAL greek runs", total_runs, "not found", bad)
# formulae disagreements in part
f0 = next(iter(dev["formulae"].values()))
P("FORMULA entry keys:", list(f0.keys()))
for name, fe in dev["formulae"].items():
    s = json.dumps(fe, ensure_ascii=False)
    if re.search(r"Rev\.[23]\.\d", s) or re.search(r'"[23]:\d', s):
        wd = None
        for kk in fe:
            if "disagree" in kk:
                wd = fe[kk]
        js = json.dumps(wd, ensure_ascii=False)
        if wd and (re.search(r"Rev\.[23]\.\d", js) or re.search(r'[\[" ][23]:\d', js)):
            P("FORM", name, "disagreements:", short(wd, 700))
# departures
for d in dep["departure_list"]:
    if re.match(r"Rev\.[23]\.", d["ref"]):
        P("DEPARTURE", json.dumps(d, ensure_ascii=False))
for r in rows:
    for d in dep["departure_list"]:
        if d["ref"] == "Rev.2.27":
            P("dep line copied in", r["decision_id"], d["disclosure_line"] in r["device_notes"])
# plan
P("PLAN keys", list(plan.keys()))
for kk, v in plan.items():
    js = json.dumps(v, ensure_ascii=False)
    if isinstance(v, list):
        for x in v:
            jx = json.dumps(x, ensure_ascii=False)
            if re.search(r'"P(04|05|06|07|08|09|10)"', jx) or '"W2"' in jx or "1:20" in jx or "3:22" in jx:
                P(" plan", kk, short(x, 900))
    elif isinstance(v, dict):
        for k2, x in v.items():
            jx = json.dumps(x, ensure_ascii=False)
            if k2 in ("P04", "P05", "P06", "P07", "P08", "P09", "P10", "W2") or "1:20/2:1" in jx or "3:22/4:1" in jx:
                P(" plan", kk, k2, short(x, 900))
# seam texts
def show(c, v, full=False):
    for nm, src in (("rp", RP), ("sbl", SBL)):
        t = src[(c, v)]; w = t.split(" ")
        if full or len(w) <= 22:
            P("  ", nm, (c, v), t)
        else:
            P("  ", nm, (c, v), " ".join(w[:9]), " [...] ", " ".join(w[-9:]))
P("SEAM TEXTS")
for c, v in [(1, 19), (1, 20), (2, 1), (2, 7), (2, 8), (2, 11), (2, 12), (2, 17), (2, 18), (2, 29), (3, 1), (3, 6), (3, 7), (3, 13), (3, 14), (3, 22), (4, 1)]:
    show(c, v)
for c, v in [(2, 5), (2, 10), (2, 16), (2, 23), (2, 24), (2, 25), (2, 26), (2, 27), (2, 28), (3, 3), (3, 4), (3, 11), (3, 19), (3, 20)]:
    show(c, v, True)
with open(OUT + r"\work\analysis.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(lines) + "\n")
print("lines", len(lines), "runs", total_runs, "bad", bad)
