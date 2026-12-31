"""L1 W3 lens checks: quotation collation, device hits, marks, lexicons, departures, plan, rulings.
Reads pinned files by exact path; writes only into OUT\\work."""
import importlib.util, json, re, sys, unicodedata

SP = "C:\\wt\\logos-t423-m8-fable\\.ai\\scratch\\multi_model_bible_chunking\\M8_fable\\sp_durable\\"
REV = SP + "Rev\\"
W = "C:\\Users\\lowel\\AppData\\Local\\Temp\\claude\\s\\436798171448\\scratchpad\\rev_r\\lane_L1_W3\\work\\"

spec = importlib.util.spec_from_file_location("rev_lib", REV + "tools\\rev_lib.py")
rl = importlib.util.module_from_spec(spec)
sys.modules["rev_lib"] = rl
spec.loader.exec_module(rl)

wit = rl.load_witnesses()
rows = [json.loads(l) for l in open(W + "W3_rows.jsonl", encoding="utf-8") if l.strip()]
out = {}

GR = re.compile(r"[\u2E00-\u2E05]?[\u0370-\u03FF\u1F00-\u1FFF](?:[\u0370-\u03FF\u1F00-\u1FFF\u0300-\u036F\u2E00-\u2E05\u0387\u00B7 ,.;:\u2019]*[\u0370-\u03FF\u1F00-\u1FFF\u0300-\u036F])?")
REFT = re.compile(r"(web|rp|sbl):Rev\.(\d+)\.(\d+)")
WEBQ = re.compile(r"\u201c([^\u201d]*)\u201d\s*\(web:Rev\.(\d+)\.(\d+)\)")


def strip_acc(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn").lower()


# ---- A. Greek quotation collation (each run bound to the next ref token after it) ----
greek = {"checked": 0, "byte_ok": 0, "fails": [], "per_row": {}}
webq = {"checked": 0, "ok": 0, "fails": [], "per_row": {}}
all_greek_strings = []
for r in rows:
    rid = r["decision_id"]
    n_g = n_w = 0
    texts = [("boundary_rationale", r["boundary_rationale"]), ("strongest_rejected_alternative", r["strongest_rejected_alternative"]),
             ("device_notes", r["device_notes"]), ("literature_type_guess", r["literature_type_guess"])]
    for i, e in enumerate(r["boundary_evidence_refs"]):
        texts.append(("refs[%d]" % i, e))
    for i, e in enumerate(r["observed_substrate_signals"]):
        texts.append(("signals[%d]" % i, e))
    for fld, t in texts:
        for m in GR.finditer(t):
            run = m.group(0).strip(" ,.;:\u00B7\u0387")
            if not run or not re.search(r"[\u0370-\u03FF\u1F00-\u1FFF]", run):
                continue
            if fld.startswith("refs["):
                rm = REFT.match(t)
            else:
                rm = REFT.search(t, m.end())
            if not rm:
                greek["fails"].append([rid, fld, run, "no ref after run"])
                continue
            sp, c, v = rm.group(1), int(rm.group(2)), int(rm.group(3))
            src = wit["rp" if sp == "web" else sp].get((c, v), "")
            greek["checked"] += 1
            n_g += 1
            all_greek_strings.append((rid, fld, run, sp, c, v))
            if run in src:
                greek["byte_ok"] += 1
            else:
                tier = rl.collate(run, src)
                # also try the other Greek witness, to see if bound to the wrong one
                other = "sbl" if sp in ("rp", "web") else "rp"
                greek["fails"].append([rid, fld, run, "%s:%d:%d" % (sp, c, v), tier, "in_%s=%s" % (other, run in wit[other].get((c, v), ""))])
        for m in WEBQ.finditer(t):
            q, c, v = m.group(1), int(m.group(2)), int(m.group(3))
            webq["checked"] += 1
            n_w += 1
            ok = rl.web_quote_found(q, [wit["web"].get((c, v), "")])
            raw = q in wit["web"].get((c, v), "")
            if ok:
                webq["ok"] += 1
            else:
                webq["fails"].append([rid, fld, q, c, v])
            if ok and not raw:
                webq.setdefault("norm_only", []).append([rid, q])
    greek["per_row"][rid] = n_g
    webq["per_row"][rid] = n_w
out["greek_collation"] = greek
out["web_quotes"] = webq

# ---- B. Device hits per verse 3:22..6:1 (RP pairs, and SBLGNT-only pairs) ----
inv = json.load(open(REV + "rev_device_inventory.json", encoding="utf-8"))
csc = inv.get("citation_sweep_constants", {})
lo, hi = (3, 22), (6, 1)
inr = lambda cv: lo <= cv <= hi
dev = {}
dev_sbl = {}
for k, val in csc.items():
    if not k.endswith("_PAIRS"):
        continue
    pairs = set()
    for x in (val if isinstance(val, list) else []):
        mm = re.findall(r"(\d+)\D+(\d+)", json.dumps(x))
        for a, b in mm:
            pairs.add((int(a), int(b)))
    fam = k[: -len("_SBL_ONLY_PAIRS")] if k.endswith("_SBL_ONLY_PAIRS") else k[: -len("_PAIRS")]
    tgt = dev_sbl if k.endswith("_SBL_ONLY_PAIRS") else dev
    for p in pairs:
        if inr(p):
            tgt.setdefault("%d:%d" % p, []).append(fam)
out["device_hits_rp"] = {k: sorted(v) for k, v in sorted(dev.items(), key=lambda kv: tuple(map(int, kv[0].split(":"))))}
out["device_hits_sbl_only"] = dev_sbl
roles = csc.get("family_role", {})
out["onset_candidate_families"] = sorted(f for f, rr in roles.items() if rr == "onset_candidate") if isinstance(roles, dict) else str(type(roles))
out["csc_keys_nonpairs"] = sorted(k for k in csc if not k.endswith("_PAIRS"))

# ---- C. pmarks refs in range, per key ----
pm = rl.load_pmarks()
pmo = {}
for k, val in pm.items():
    s = json.dumps(val, ensure_ascii=False)
    hits = sorted({(int(a), int(b)) for a, b in re.findall(r"Rev\.(\d+)\.(\d+)", s)} | {(int(a), int(b)) for a, b in re.findall(r"\"(\d+):(\d+)\"", s)})
    hits = [h for h in hits if inr(h)]
    if hits:
        pmo[k] = ["%d:%d" % h for h in hits]
out["pmarks_in_range"] = pmo
out["pmarks_keys"] = sorted(pm.keys())

# ---- D. specific byte facts ----
fx = {}
for (c, v) in [(4, 8)]:
    fx["rp_4_8_hagios_count"] = len(re.findall(r"\b\w*", "")) if False else strip_acc(wit["rp"][(c, v)]).count("αγιος")
    fx["sbl_4_8_hagios_count"] = strip_acc(wit["sbl"][(c, v)]).count("αγιος")
    fx["web_4_8_holy_count"] = wit["web"][(c, v)].lower().count("holy")
fx["rp_4_8"] = wit["rp"][(4, 8)]
fx["sbl_4_8"] = wit["sbl"][(4, 8)]
fx["web_4_8"] = wit["web"][(4, 8)]
leg = {}
for c in (4, 5):
    for v in range(1, rl.LAST_VERSE[c] + 1):
        toks = [strip_acc(t).strip(",.;:\u00B7\u0387") for t in wit["rp"][(c, v)].split()]
        h = [t for t in toks if t.startswith("λεγοντ") or t.startswith("λεγουσ") or t == "λεγων"]
        if h:
            leg["%d:%d" % (c, v)] = h
fx["legein_forms_rp_4_5"] = leg
fx["rp_4_9_head"] = wit["rp"][(4, 9)][:40]
fx["rp_5_11"] = wit["rp"][(5, 11)]
fx["rp_5_13_tail"] = wit["rp"][(5, 13)][-40:]
fx["sbl_5_13_tail"] = wit["sbl"][(5, 13)][-40:]
fx["rp_5_14"] = wit["rp"][(5, 14)]
fx["rp_6_1_head"] = wit["rp"][(6, 1)][:60]
fx["web_5_9"] = wit["web"][(5, 9)]
fx["web_5_10"] = wit["web"][(5, 10)]
out["byte_facts"] = fx

# ---- E. lexicons over authored prose (WEB curly quotes and Greek runs masked) ----
def prose_of(t):
    t = re.sub(r"\u201c[^\u201d]*\u201d", " ", t)
    t = GR.sub(" ", t)
    return t
order_words = ["before", "after", "during", "again", "return", "sequel", "flashback", "recapitul", "parallel", "cycle", "earlier", "later", "previous", "meanwhile", "afterward", "subsequent", "first time"]
recep = ["preterist", "historicist", "futurist", "idealist", "millennial", "church", "christ", "messiah", "israel", "rome", "roman", "nero", "pope", "antichrist", "jesus", "holy spirit"]
books = ["genesis", "exodus", "leviticus", "numbers", "deuteronomy", "joshua", "judges", "samuel", "kings", "chronicles", "psalm", "proverbs", "isaiah", "jeremiah", "lamentations", "ezekiel", "daniel", "hosea", "joel", "amos", "zechariah", "malachi", "matthew", "mark ", "luke", "john's gospel", "gospel", "romans", "hebrews", "septuagint", "lxx", "old testament", " ot "]
lex = []
for r in rows:
    for fld in ("boundary_rationale", "strongest_rejected_alternative", "device_notes", "literature_type_guess"):
        p = prose_of(r[fld]).lower()
        for lst, name in ((order_words, "order"), (recep, "reception"), (books, "book")):
            for w in lst:
                for m in re.finditer(re.escape(w), p):
                    lex.append([r["decision_id"], fld, name, w, p[max(0, m.start() - 60): m.end() + 40].replace("\n", " ")])
    for i, e in enumerate(r["boundary_evidence_refs"]):
        p = prose_of(e).lower()
        for lst, name in ((order_words, "order"), (books, "book")):
            for w in lst:
                if w in p:
                    lex.append([r["decision_id"], "refs[%d]" % i, name, w, p[:120]])
out["lexicon_hits"] = lex

# ---- F. departures ----
dep = json.load(open(REV + "rev_web_departures.v1.json", encoding="utf-8"))
ds = json.dumps(dep, ensure_ascii=False)
w3sent = "RP has a 3pl object pronoun and a 3pl verb where the WEB has 'us' and 'we'; SBLGNT agrees with RP in person (signs at the noun and at the verb mark other wording). Quote RP and argue from the third person."
out["departures_sentence_verbatim_in_file"] = w3sent in ds
dep_hits = []
def walk(o, path=""):
    if isinstance(o, dict):
        txt = json.dumps(o, ensure_ascii=False)
        if re.search(r"\b(4|5)[:.](\d+)\b", txt) and len(txt) < 1500 and any(k in o for k in ("ref", "verse", "web_ref", "rp_ref", "where")):
            dep_hits.append(txt[:700])
            return
        for k, v in o.items():
            walk(v, path + "/" + k)
    elif isinstance(o, list):
        for i, v in enumerate(o):
            walk(v, path + "[%d]" % i)
walk(dep)
out["departures_entries_ch4_5"] = [h for h in dep_hits if re.search(r"Rev\.(4|5)\.|\"(4|5):\d+\"|\b(4|5):\d+", h)]
out["departures_top_keys"] = list(dep.keys()) if isinstance(dep, dict) else str(type(dep))

# ---- G. plan: parents P11-P13, seams, cal_no_onset ----
plan = json.load(open(REV + "strategy_plan_Rev.json", encoding="utf-8"))
out["plan_top_keys"] = list(plan.keys())
ps = json.dumps(plan, ensure_ascii=False)
par = []
def walk2(o):
    if isinstance(o, dict):
        if o.get("id") in ("P10", "P11", "P12", "P13") or o.get("parent_id") in ("P10", "P11", "P12", "P13"):
            par.append({k: (v if len(json.dumps(v, ensure_ascii=False)) < 400 else json.dumps(v, ensure_ascii=False)[:400]) for k, v in o.items()})
            return
        for v in o.values():
            walk2(v)
    elif isinstance(o, list):
        for v in o:
            walk2(v)
walk2(plan)
out["plan_parents"] = par
cal = None
def walk3(o):
    global cal
    if isinstance(o, dict):
        if "verses_web" in o:
            cal = o
            return
        for v in o.values():
            walk3(v)
    elif isinstance(o, list):
        for v in o:
            walk3(v)
walk3(plan)
if cal:
    vw = json.dumps(cal["verses_web"])
    out["cal_no_onset_has"] = {x: bool(re.search(r"(?<![\d.])" + re.escape(x) + r"(?!\d)", vw)) or (("[%s]" % x.replace(":", ", ")) in vw) for x in ("4:1", "4:9", "4:10", "5:1", "5:2", "5:6", "5:11", "5:14", "6:1")}
    out["cal_sample"] = vw[:120]

# ---- H. rulings: dump binding keys to a work file ----
with open(W + "rulings.txt", "w", encoding="utf-8", newline="\n") as f:
    for name, key in (("Rev\\phase0_landed\\T1B\\t1_ruling_t1b.json", "writer_brief_rules"),
                      ("Rev\\phase0_landed\\T3B\\t3_ruling_t3b.json", "writer_brief_bindings"),
                      ("Rev\\phase0_landed\\FXB\\fx_ruling_fxb.json", "writer_brief_bindings")):
        d = json.load(open(SP + name, encoding="utf-8"))
        f.write("##### " + name + " :: " + key + "\n")
        f.write(json.dumps(d.get(key), ensure_ascii=False, indent=1) + "\n")

json.dump({"strings": [list(x) for x in all_greek_strings]}, open(W + "greek_strings.json", "w", encoding="utf-8", newline="\n"), ensure_ascii=False)
with open(W + "check_report.json", "w", encoding="utf-8", newline="\n") as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
print("greek checked", greek["checked"], "byte_ok", greek["byte_ok"], "fails", len(greek["fails"]), greek["per_row"])
print("web checked", webq["checked"], "ok", webq["ok"], "fails", len(webq["fails"]), webq["per_row"])
print("lexicon hits", len(lex), "departure sentence verbatim:", out["departures_sentence_verbatim_in_file"])
