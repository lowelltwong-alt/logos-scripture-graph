import importlib.util, json, os, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1_W5\work"
spec = importlib.util.spec_from_file_location("rev_lib", os.path.join(SP, r"Rev\tools\rev_lib.py"))
rl = importlib.util.module_from_spec(spec); sys.modules["rev_lib"] = rl; spec.loader.exec_module(rl)
W = rl.load_witnesses()
GR = rl.GREEK_RUN
rows = [json.loads(l) for l in open(os.path.join(WORK, "W5_rows.jsonl"), encoding="utf-8") if l.strip()]
out = []; P = out.append
REFRX = re.compile(r"\((rp|sbl|web):Rev\.(\d+)\.(\d+)\)")
def verse(face, c, v): return W[face].get((int(c), int(v)))
# ---- C: Greek runs bound to refs
gtot = 0; gbad = []
def greek_runs(s):
    return [m for m in GR.finditer(s) if re.search(r"[\u0370-\u03FF\u1F00-\u1FFF]", m.group(0)) and len(m.group(0).strip(" ’,.;·")) > 0]
for r in rows:
    fields = [("boundary_rationale", r["boundary_rationale"]), ("strongest_rejected_alternative", r["strongest_rejected_alternative"]), ("device_notes", r["device_notes"])]
    for f, s in fields:
        for m in greek_runs(s):
            q = m.group(0).strip()
            if not re.search(r"[\u0370-\u03FF\u1F00-\u1FFF]", q): continue
            nxt = REFRX.search(s, m.end())
            if not nxt or nxt.start() - m.end() > 4:
                gbad.append((r["decision_id"], f, q, "UNBOUND")); continue
            face, c, v = nxt.groups(); t = verse(face, c, v); gtot += 1
            if t is None or q not in t: gbad.append((r["decision_id"], f, q, "%s:%s.%s %s" % (face, c, v, rl.collate(q, t or ""))))
    for e in r["boundary_evidence_refs"]:
        m0 = re.match(r"(rp|sbl|web):Rev\.(\d+)\.(\d+)", e)
        for m in greek_runs(e):
            q = m.group(0).strip()
            if not re.search(r"[\u0370-\u03FF\u1F00-\u1FFF]", q): continue
            face, c, v = m0.groups(); t = verse(face, c, v); gtot += 1
            if t is None or q not in t: gbad.append((r["decision_id"], "refs", q, "%s:%s.%s %s" % (face, c, v, rl.collate(q, t or ""))))
P("GREEK runs checked %d, not byte-found %d" % (gtot, len(gbad)))
for b in gbad: P("  GBAD " + json.dumps(b, ensure_ascii=False))
# ---- D: WEB quotes
for r in rows:
    for f in ("boundary_rationale", "strongest_rejected_alternative", "device_notes"):
        s = r[f]
        for m in re.finditer(r"“([^”]+)”|(?<![A-Za-z])'([^']+)'", s):
            q = m.group(1) or m.group(2)
            vs = [W["web"].get(k) for k in [(int(c), int(v)) for c, v in re.findall(r"Rev\.(\d+)\.(\d+)", r["span"])]]
            c1, v1 = [int(x) for x in re.findall(r"Rev\.(\d+)\.(\d+)", r["span"])[0]]
            c2, v2 = [int(x) for x in re.findall(r"Rev\.(\d+)\.(\d+)", r["span"])[-1]]
            texts = [t for (c, v), t in W["web"].items() if (c1, v1) <= (c, v) <= (c2, v2)]
            P("WEBQ %s %s %r found_in_span=%s" % (r["decision_id"], f, q, rl.web_quote_found(q, texts)))
# ---- E: TRUMPET noun after ordinal
for c, v in ((8, 7), (8, 8), (8, 10), (8, 12), (9, 1), (9, 13), (11, 15)):
    for face in ("rp", "sbl"):
        t = W[face][(c, v)]
        i = t.find("ἐσάλπισ")
        P("TRUMP %s %d:%d head=%r angelos_before_verb=%s" % (face, c, v, t[:i + 10], "ἄγγελος" in t[:i]))
# ---- F: phrases
for c, v, q in ((9, 5, "μῆνας πέντε"), (9, 10, "μῆνας πέντε"), (9, 20, "οὐ μετενόησαν"), (9, 20, "μετενόησαν"), (10, 6, "ὤμοσεν ἐν τῷ ζῶντι"), (10, 6, "εἰς τοὺς αἰῶνας τῶν αἰώνων"), (10, 2, "βιβλίον ἀνεῳγμένον"), (10, 11, "λαοῖς καὶ ἔθνεσιν καὶ γλώσσαις καὶ βασιλεῦσιν πολλοῖς"), (11, 12, "Καὶ ἤκουσα"), (9, 12, "ἰδού, ἔρχεται ἔτι δύο οὐαὶ μετὰ ταῦτα"), (8, 13, "ἀετοῦ")):
    P("PHRASE rp %d:%d %r byte=%s | sbl collate=%s" % (c, v, q, q in W["rp"][(c, v)], rl.collate(q, W["sbl"][(c, v)])))
P("RP 9:20 head: " + W["rp"][(9, 20)][:110])
P("SBL 9:20 head: " + W["sbl"][(9, 20)][:110])
P("RP 10:7 head: " + W["rp"][(10, 7)][:60])
P("RP 10:6 tail: " + W["rp"][(10, 6)][:70])
P("WEB 8:7: " + W["web"][(8, 7)][:160])
P("WEB 11:12 head: " + W["web"][(11, 12)][:60])
mp = sum(1 for k, t in W["rp"].items() if "μῆνας πέντε" in t)
P("RP verses with μῆνας πέντε: %d %s" % (mp, [k for k, t in W["rp"].items() if "μῆνας πέντε" in t]))
# ---- G: strategy sentences
st = open(os.path.join(SP, r"Rev\book_strategy_Rev.md"), encoding="utf-8").read()
for kw in ("one-verse", "both sides of it", "acts on both", "seer acts"):
    for m in re.finditer(re.escape(kw), st):
        a = st.rfind("\n", 0, m.start()); a = max(a, m.start() - 350)
        P("STRAT[%s] ...%s..." % (kw, st[a:m.end() + 250].replace("\n", " / ")))
# ---- H: cal_no_onset
plan = json.load(open(os.path.join(SP, r"Rev\strategy_plan_Rev.json"), encoding="utf-8"))
cno = plan["cal_no_onset"]
cs = json.dumps(cno, ensure_ascii=False)
for r in rows:
    fv = re.findall(r"Rev\.(\d+)\.(\d+)", r["span"])[0]
    P("CAL %s first=%s:%s in_cal_no_onset=%s" % (r["decision_id"], fv[0], fv[1], ('"%s:%s"' % fv) in cs))
# ---- I: lexicons
LEX = {"rule4": r"\b(sequel|flashback|recapitulat\w*|parallel account|cycle restart|interlude|meanwhile|simultaneous\w*|earlier|later|beforehand|afterward\w*|during)\b",
       "rule5": r"\b(preterist|historicist|futurist|idealist|premillennial|amillennial|postmillennial|Rome|Roman|Nero|church|Church|Israel|Jerusalem|Antichrist|Moses|Elijah|Pharaoh|Christ|Messiah)\b",
       "books": r"\b(Genesis|Exodus|Leviticus|Numbers|Deuteronomy|Joshua|Judges|Kings|Psalm\w*|Isaiah|Jeremiah|Ezekiel|Daniel|Joel|Amos|Zechariah|Zephaniah|Hosea|Matthew|Mark|Luke|John|Romans|Hebrews)\b",
       "event_order": r"\b(before|after|then|again|once more|next)\b"}
for r in rows:
    blob = " ".join([r["boundary_rationale"], r["strongest_rejected_alternative"], r["device_notes"], r["literature_type_guess"]] + r["boundary_evidence_refs"])
    for k, rx in LEX.items():
        hits = [blob[max(0, m.start() - 50):m.end() + 40] for m in re.finditer(rx, blob)]
        if hits: P("LEX %s %s %d :: %s" % (r["decision_id"], k, len(hits), " || ".join(hits)))
# ---- J: tier scan
TIER = re.compile(r"\((MEASURED|EXTRACTED|TRANSCRIBED|REPORTED|INFERRED|ASSUMED|UNAVAILABLE)\)")
GRAM = re.compile(r"\b(aorists?|future|present|first[- ]person|third[- ]person|plural|singular|passive|3sg|nominative|dative|genitive|accusative|imperative|participle|relative clause|deictic|temporal clause)\b")
ATTR = (json.load(open(os.path.join(SP, r"Rev\rev_device_inventory.json"), encoding="utf-8"))["attribution"])
for r in rows:
    for f in ("boundary_rationale", "strongest_rejected_alternative", "device_notes"):
        s = r[f]
        for a in ATTR.values(): s = s.replace(a, "")
        sents = re.split(r"(?<=\))\. |(?<=[a-z’'])\. (?=[A-Z0-9])", s)
        for x in sents:
            x = x.strip()
            if not x: continue
            tiers = TIER.findall(x)
            g = GRAM.findall(x)
            if not tiers: P("NOTIER %s %s :: %s" % (r["decision_id"], f, x[:220]))
            elif g and "INFERRED" not in tiers: P("GRAMTIER %s %s %s %s :: %s" % (r["decision_id"], f, tiers, g, x[:260]))
# ---- K: device inventory checks
dev = json.load(open(os.path.join(SP, r"Rev\rev_device_inventory.json"), encoding="utf-8"))
for line in dev["how_these_are_used"]:
    if "nations" in line or "storm" in line: P("HOW " + line)
for fk in ("nations_list_three_of_four", "fourfold_list_any_order", "eis_tous_aionas_ton_aionon", "kai_ekousa", "kai_edothe", "meta_tauta_any", "eidon_any"):
    fe = dev["formulae"][fk]
    qr = fe.get("quotes_rp"); dis = fe.get("witness_disagreements")
    def pick(o):
        if isinstance(o, dict): return {k: o[k] for k in o if any(t in k for t in ("Rev.9.", "Rev.10.", "Rev.11.", "Rev.8."))}
        if isinstance(o, list): return [x for x in o if any(t in json.dumps(x, ensure_ascii=False) for t in ("Rev.9.", "Rev.10.", "Rev.11.", "Rev.8."))]
        return o
    P("FORM %s fam=%s sbl_verses_in=%s quotes=%s dis=%s pos=%s" % (fk, fe["family"], [x for x in fe["verses_sbl"] if any(x.startswith(t) for t in ("Rev.8.", "Rev.9.", "Rev.10.", "Rev.11."))], json.dumps(pick(qr), ensure_ascii=False)[:300], json.dumps(pick(dis), ensure_ascii=False)[:200], json.dumps(pick(fe.get("positions_rp")), ensure_ascii=False)[:200]))
dep = json.load(open(os.path.join(SP, r"Rev\rev_web_departures.v1.json"), encoding="utf-8"))
for e in dep["departure_list"]:
    if str(e.get("ref", "")).startswith(("Rev.8.", "Rev.9.", "Rev.10.", "Rev.11.")): P("DEP " + json.dumps(e, ensure_ascii=False)[:600])
# ---- L: RP quotes at difference verses not contiguous in SBL (counts only)
pm = rl.load_pmarks(); diff = set(pm["rp_sbl_differences"])
nc = []
for r in rows:
    blob = r["boundary_rationale"] + " " + r["strongest_rejected_alternative"] + " " + r["device_notes"]
    for m in greek_runs(blob):
        q = m.group(0).strip(); nxt = REFRX.search(blob, m.end())
        if not nxt or nxt.start() - m.end() > 4 or nxt.group(1) != "rp": continue
        ref = "Rev.%s.%s" % (nxt.group(2), nxt.group(3))
        if ref in diff:
            cs2 = rl.collate(q, W["sbl"][(int(nxt.group(2)), int(nxt.group(3)))])
            if cs2 not in ("byte",): nc.append((r["decision_id"], ref, q, cs2, ("sbl:" + ref) in blob or any(e.startswith("sbl:" + ref) for e in r["boundary_evidence_refs"])))
P("RP quotes at diff verses not byte in SBL: %d" % len(nc))
for x in nc: P("  NC " + json.dumps(x, ensure_ascii=False))
open(os.path.join(WORK, "verify.txt"), "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
print("lines", len(out), "greek", gtot, "gbad", len(gbad))
