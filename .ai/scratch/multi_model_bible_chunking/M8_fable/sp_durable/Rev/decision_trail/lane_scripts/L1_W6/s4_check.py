import json, re, sys, importlib.util
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1_W6\work"
spec = importlib.util.spec_from_file_location("rev_lib", SP + r"\Rev\tools\rev_lib.py")
rl = importlib.util.module_from_spec(spec); spec.loader.exec_module(rl)
out = open(W + r"\s4_report.txt", "w", encoding="utf-8", newline="\n")
def P(*a): print(*a, file=out)

def read_tsv(p):
    d = {}
    for line in open(p, encoding="utf-8", newline=""):
        line = line.rstrip("\n")
        if not line: continue
        r, t = line.split("\t", 1)
        m = re.match(r"Rev\.(\d+)\.(\d+)$", r); d[(int(m[1]), int(m[2]))] = t
    return d
RP = read_tsv(SP + r"\Rev\Rev_rp.txt"); SBL = read_tsv(SP + r"\Rev\Rev_sbl.txt")
WEB = rl.load_web_clean()
WEBRAW = open(SP + r"\Rev\Rev_web_clean.txt", encoding="utf-8").read()
WIT = {"rp": RP, "sbl": SBL, "web": WEB}
order = sorted(SBL.keys())
def inr(k, a, b): return a <= k <= b
def kk(s):
    m = re.search(r"(\d+)[:.](\d+)$", str(s)); return (int(m[1]), int(m[2])) if m else None
rows = [json.loads(l) for l in open(W + r"\W6_rows.jsonl", encoding="utf-8") if l.strip()]

# ---- A. Greek quotation binding
GL = "\u0370-\u03FF\u1F00-\u1FFF"
RUN = re.compile("[" + GL + "\u2E00-\u2E05](?:[" + GL + "\u0300-\u036F\u2E00-\u2E05 ,.\u00B7\u0387;\u2019\u02BC]*[" + GL + "\u0300-\u036F\u2E00-\u2E05\u2019\u02BC])?")
PAREN = re.compile(r"^\s*\((rp|sbl|web):Rev\.(\d+)\.(\d+)\)")
LEAD = re.compile(r"^(rp|sbl|web):Rev\.(\d+)\.(\d+)(?:-Rev\.(\d+)\.(\d+))?")
def verses_of(sp, a, b):
    return [k for k in order if inr(k, a, b) and k in WIT[sp]]
tot = 0; fails = []; unbound = []
for r in rows:
    for f, v in r.items():
        vals = v if isinstance(v, list) else [v]
        for i, s in enumerate(vals):
            if not isinstance(s, str): continue
            lead = LEAD.match(s) if f == "boundary_evidence_refs" else None
            for m in RUN.finditer(s):
                run = m.group(0).rstrip(" ,.;\u00B7\u0387")
                if len(run) < 2: continue
                tot += 1
                pm = PAREN.match(s[m.end():])
                if pm: sp, ks = pm[1], [(int(pm[2]), int(pm[3]))]
                elif lead:
                    sp = lead[1]; a = (int(lead[2]), int(lead[3])); b = (int(lead[4]), int(lead[5])) if lead[4] else a
                    ks = verses_of(sp, a, b)
                else:
                    hits = [k for k in order if k in RP and run in RP[k]] + [("sbl",) + k for k in order if run in SBL.get(k, "")]
                    unbound.append((r["decision_id"], f, run[:50], hits[:4])); continue
                txts = [WIT[sp].get(k, "") for k in ks]
                if not any(run in t for t in txts) and run not in " ".join(txts):
                    fails.append((r["decision_id"], f, sp, ks[:3], run))
P("A greek_runs", tot, "fails", len(fails)); [P("  FAIL", x) for x in fails]
P("A unbound", len(unbound)); [P("  UNB", x) for x in unbound]

# ---- B. WEB quotes
WQ = re.compile("\u201c([^\u201d]+)\u201d\s*\(web:Rev\.(\d+)\.(\d+)\)")
for r in rows:
    for f, v in r.items():
        for s in (v if isinstance(v, list) else [v]):
            if isinstance(s, str):
                for m in WQ.finditer(s):
                    k = (int(m[2]), int(m[3])); P("B webquote", r["decision_id"], f, repr(m[1]), k, "found" if m[1] in WEB.get(k, "") else "NOT_IN_VERSE", "| verse:", WEB.get(k, "")[:200])

# ---- C. pmarks
pm = json.load(open(SP + r"\Rev\pmarks_Rev.json", encoding="utf-8"))
A, B = (11, 14), (14, 1)
P("C rp_starts in 11:14-14:1:", [s for s in pm["rp_paragraph_starts"] if kk(s) and inr(kk(s), A, B)])
P("C rp_midverse in range:", {k: v for k, v in pm["rp_paragraph_midverse"].items() if inr(kk(k), A, B)})
P("C sbl_sites 11:15-13:18:", [k for k in pm["sbl_variant_sites"] if inr(kk(k), (11, 15), (13, 18))])
P("C rp_sbl_diff 11:15-13:18:", [k for k in pm["rp_sbl_differences"] if kk(k) and inr(kk(k), (11, 15), (13, 18))])
P("C web_fn in range:", {k: v for k, v in pm["web_footnote_verses"].items() if inr(kk(k), A, B)})
P("C web_starts in range:", [s for s in pm["web_paragraph_starts"] if kk(s) and inr(kk(s), A, B)])
P("C sbl_only_note:", pm.get("sbl_only_note", "")[:300])

# ---- D. device inventory
dv = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
csc = dv["citation_sweep_constants"]
role = csc.get("family_role", {})
P("D attribution:", json.dumps(dv.get("attribution"), ensure_ascii=False)[:400])
for key, val in csc.items():
    if key.endswith("_PAIRS") and isinstance(val, list):
        vs = []
        for e in val:
            k = tuple(e[:2]) if isinstance(e, (list, tuple)) and len(e) >= 2 and isinstance(e[0], int) else kk(e if not isinstance(e, (list, tuple)) else e[0])
            if k and inr(k, A, B): vs.append(f"{k[0]}:{k[1]}")
        if vs: P("D", key, vs, "role:", role.get(key.replace("_SBL_ONLY_PAIRS", "").replace("_PAIRS", ""), "?"))
P("D DEVICE_NO_ONSET", csc.get("DEVICE_NO_ONSET"))
P("D sample pair repr", repr(csc.get("VISION_PAIRS", [])[:2]))
P("D family_members THEOPHANY/DOXOLOGY/WOE:", {k: csc.get("family_members", {}).get(k) for k in ["THEOPHANY_CATALOGUE", "DOXOLOGY", "WOE", "HYMN", "HEARING", "SIGN_OPHTHE"]})
P("D families named in rows exist?:", {k: (k in role) for k in ["TRUMPET", "DOXOLOGY", "PANTOKRATOR_TITLE", "THEOPHANY_CATALOGUE", "WOE_DEPARTED", "SIGN_OPHTHE", "KAI_IDOU", "AUDITION", "WOE", "KAI_EDOTHE", "NATIONS_LIST", "HEARING", "VISION"]})
P("D hymn-like roles:", {k: v for k, v in role.items() if "HYMN" in k or "AXIOS" in k or "ALLEL" in k or "TRISAG" in k})

# ---- E. departures
dp = json.load(open(SP + r"\Rev\rev_web_departures.v1.json", encoding="utf-8"))
alltext = {r["decision_id"]: json.dumps(r, ensure_ascii=False) for r in rows}
for e in dp["departure_list"]:
    s = json.dumps(e, ensure_ascii=False)
    k = None
    for kx in ("ref", "verse", "rp_ref", "web_ref"):
        if kx in e: k = kk(e[kx]); break
    if k and inr(k, (11, 15), (13, 18)):
        P("E departure", k, s[:700])
        for rid, rt in rows and [(r["decision_id"], r["device_notes"]) for r in rows]:
            for fld in ("note", "text", "line", "departure"):
                if fld in e and isinstance(e[fld], str) and e[fld] in rt: P("   verbatim in", rid, "field", fld)

# ---- F. token measures (RP)
def toks(t): return [re.sub(r"[,.\u00B7\u0387;\u2019\u02BC]+$", "", w) for w in t.split()]
def count(word, a, b, wit=RP):
    return {f"{k[0]}:{k[1]}": toks(wit[k]).count(word) for k in order if k in wit and inr(k, a, b) and word in toks(wit[k])}
for w, a, b in [("ὤφθη", (11, 15), (13, 18)), ("ἐβλήθη", (11, 15), (13, 18)), ("ἐδόθη", (13, 5), (13, 7)), ("ἐδόθη", (11, 15), (13, 18)), ("ποιεῖ", (11, 15), (13, 18))]:
    P("F", w, a, b, count(w, a, b))
P("F 'εἰς τὴν ἔρημον' RP 11:15-13:18:", [f"{k[0]}:{k[1]}" for k in order if k in RP and inr(k, (11, 15), (13, 18)) and "εἰς τὴν ἔρημον" in RP[k]])
P("F dragon forms RP 12:13-13:18:", {f"{k[0]}:{k[1]}": [w for w in toks(RP[k]) if w.startswith("δράκ")] for k in order if k in RP and inr(k, (12, 13), (13, 18)) if any(w.startswith("δράκ") for w in toks(RP[k]))})
P("F σεισμ in RP 11:19:", "σεισμ" in RP[(11, 19)], "| in SBL 11:19:", "σεισμ" in SBL[(11, 19)])
P("F ἐμοὺς in SBL 13:14:", "ἐμοὺς" in SBL[(13, 14)])
for k in [(11, 15), (11, 16), (11, 19), (12, 12), (13, 4), (13, 5), (13, 9), (13, 10), (13, 18), (14, 1)]:
    P("F RP", k, RP[k][:160])
P("F WEB 11:19:", WEB[(11, 19)][:300]); P("F WEB 12:8:", WEB[(12, 8)]); P("F WEB 13:8:", WEB[(13, 8)][:200])

# ---- G. plan
pl = json.load(open(SP + r"\Rev\strategy_plan_Rev.json", encoding="utf-8"))
for p in pl["parents"]:
    if p.get("id") in ("P20", "P21", "P22", "P23"): P("G parent", json.dumps(p, ensure_ascii=False)[:900])
for p in pl["parts"]:
    if p.get("id") == "W6" or p.get("part") == "W6": P("G part", json.dumps(p, ensure_ascii=False)[:600])
for it in pl.get("device_review_items", []):
    s = json.dumps(it, ensure_ascii=False)
    if re.search(r"1[123][:.]\d", s): P("G dri", s[:500])
for it in pl.get("for_fable_end_review", []):
    s = json.dumps(it, ensure_ascii=False)
    if re.search(r"\b1[123][:.]\d", s): P("G ffer", s[:400])

# ---- H. lexicons in rows (row voice; quotes stripped)
ban4 = r"\b(before|after|during|again|sequel|flashback|recapitulat\w*|parallel account|cycle|restart\w*|meanwhile|simultaneous\w*|earlier|later|then)\b"
ban5 = r"\b(preterist|historicist|futurist|idealist|\w*millennial|Rome|Roman|Nero|church|Israel|Satan|devil|antichrist|pope|Christ|Mary|Messiah)\b"
books = r"\b(Genesis|Exodus|Leviticus|Numbers|Deuteronomy|Joshua|Judges|Samuel|Kings|Chronicles|Psalms?|Isaiah|Jeremiah|Ezekiel|Daniel|Hosea|Joel|Amos|Zechariah|Malachi|Matthew|Mark|Luke|John|Romans|Hebrews|Job|Proverbs|Lamentations)\b"
for r in rows:
    for f in ("boundary_rationale", "strongest_rejected_alternative", "device_notes", "literature_type_guess", "boundary_evidence_refs"):
        s = r[f] if isinstance(r[f], str) else " || ".join(r[f])
        for nm, pat in (("R4", ban4), ("R5", ban5), ("BOOK", books)):
            for m in re.finditer(pat, s, re.I):
                P("H", nm, r["decision_id"], f, "…" + s[max(0, m.start() - 50): m.end() + 40].replace("\n", " ") + "…")

# ---- I. attribution + 12:18 tokens
g = "Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation"
e = "World English Bible (WEB); its attribution terms travel with any quotation"
for r in rows:
    s = json.dumps(r, ensure_ascii=False)
    P("I", r["decision_id"], "attrG", g in r["device_notes"], "attrE", e in r["device_notes"], "web/rp 12:18 tokens", re.findall(r"(?:web|rp):Rev\.12\.18|(?<![:\w])Rev\.12\.18", s), "conf", r["confidence"], "frontier", r["frontier_flag_considered"], "ut", r["unit_type"])
out.close(); print("done")
