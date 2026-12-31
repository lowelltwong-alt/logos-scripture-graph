import json, os, re, sys, importlib.util, unicodedata
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W6\work"
def P(rel): return os.path.join(SP, rel)
spec = importlib.util.spec_from_file_location("rev_lib", P(r"Rev\tools\rev_lib.py"))
rev_lib = importlib.util.module_from_spec(spec); sys.modules["rev_lib"] = rev_lib; spec.loader.exec_module(rev_lib)
gl = sys.modules.get("greek_lib")
skel = gl.skeleton
SIG = "⸀⸁⸂⸃⸄⸅"
def load(name):
    d = {}
    for l in open(P("Rev\\" + name), encoding="utf-8"):
        ref, _, t = l.rstrip("\n").partition("\t")
        if ref.startswith("Rev."): d[ref] = t
    return d
RP = load("Rev_rp.txt"); SBL = load("Rev_sbl.txt")
WIT = {"rp": RP, "sbl": SBL}
def k(r):
    a = r.split("."); return (int(a[1]), int(a[2]))
pm = json.load(open(P(r"Rev\pmarks_Rev.json"), encoding="utf-8"))
DIFF = set(pm["rp_sbl_differences"]); SIGNV = set(pm["sbl_variant_sites"])
rows = [json.loads(l) for l in open(os.path.join(W, "W6_rows.jsonl"), encoding="utf-8") if l.strip()]
GR = re.compile(r"[\u0370-\u03FF\u1F00-\u1FFF⸀-⸅](?:[\u0370-\u03FF\u1F00-\u1FFF⸀-⸅ ,·;.’ʼ\u0300-\u036F]*[\u0370-\u03FF\u1F00-\u1FFF⸀-⸅\u0300-\u036F])?")
CITE = re.compile(r"^\s*\((rp|sbl):Rev\.(\d+)\.(\d+)\)")
HEAD = re.compile(r"^(rp|sbl|web):Rev\.(\d+)\.(\d+)(?:-Rev\.(\d+)\.(\d+))?")
def sblwords(t):
    out = []; inspan = False
    for w in t.split():
        flag = inspan or any(c in w for c in SIG)
        if "⸂" in w or "⸄" in w: inspan = True
        if inspan: flag = True
        if "⸃" in w or "⸅" in w: inspan = False
        s = skel(w)
        if s: out.append((s, flag))
    return out
def c6(q, ref):
    qs = [skel(w) for w in q.split()]; qs = [x for x in qs if x]
    sw = sblwords(SBL.get(ref, ""))
    hits = []
    for i in range(len(sw) - len(qs) + 1):
        if [x[0] for x in sw[i:i + len(qs)]] == qs:
            hits.append(any(x[1] for x in sw[i:i + len(qs)]))
    return (len(hits) > 0, (any(hits) if hits else None))
mode = sys.argv[1]
if mode == "greek":
    total = 0; bad = []
    for r in rows:
        rid = r["decision_id"]; n = 0
        sblq = set()
        items = []
        for f in ("boundary_rationale", "strongest_rejected_alternative", "device_notes", "literature_type_guess"):
            s = r[f]
            for m in GR.finditer(s):
                c = CITE.match(s[m.end():m.end() + 30])
                items.append((f, m.group(0), (c.group(1), "Rev.%s.%s" % (c.group(2), c.group(3))) if c else None, None))
        for i, e in enumerate(r["boundary_evidence_refs"]):
            h = HEAD.match(e)
            for m in GR.finditer(e):
                face = h.group(1); a = (int(h.group(2)), int(h.group(3))); b = (int(h.group(4)), int(h.group(5))) if h.group(4) else a
                refs = [x for x in WIT[face] if a <= k(x) <= b]
                items.append(("boundary_evidence_refs[%d]" % i, m.group(0), None, (face, refs)))
        for o in r["observed_substrate_signals"]:
            for m in GR.finditer(o): items.append(("observed_substrate_signals", m.group(0), None, ("rp", list(RP))))
        for f, q, cite, alt in items:
            n += 1; total += 1
            if cite:
                face, ref = cite; ok = q in WIT[face].get(ref, ""); where = [ref] if ok else []
            elif alt:
                face, refs = alt; where = [x for x in refs if q in WIT[face][x]]; ok = bool(where)
            else:
                face = "?"; where = [x for x in RP if q in RP[x]]; ok = bool(where)
                if not ok: where = [x for x in SBL if q in SBL[x]]; ok = bool(where); face = "sbl?"
                else: face = "rp?"
            if not ok or (not cite and not alt): bad.append((rid, f, q, face, cite, where[:3], ok))
            if face.startswith("sbl") and where: sblq.add(where[0])
            if face.startswith("sbl") and cite: sblq.add(cite[1])
            r.setdefault("_q", []).append((f, q, face, where[0] if where else None))
        r["_sblq"] = sblq
        print(rid, "greek runs", n)
    print("TOTAL", total, "problems/uncited", len(bad))
    for b in bad: print("  ", b)
    print("--- C6 table (RP quotes at difference verses)")
    for r in rows:
        for f, q, face, ref in r["_q"]:
            if face.startswith("rp") and ref in DIFF:
                cont, onsign = c6(q, ref)
                disclosed = ref in r["_sblq"]
                need = (not cont) or onsign
                if need or True:
                    print(" %s %s %-9s cont=%s onsign=%s sbl_disclosed_in_row=%s%s | %s" % (r["decision_id"], f[:14], ref, cont, onsign, disclosed, "  <<NEED" if need and not disclosed else "", q[:60]))
    print("--- sign verses in span vs row text")
    for r in rows:
        a, b = [k(x) for x in r["span"].split("-")]
        sv = sorted([x for x in SIGNV if a <= k(x) <= b], key=k)
        m = re.search(r"SBLGNT sign verses in this span \(pmarks_Rev.json\): ([^(]*)\(", r["device_notes"])
        print(r["decision_id"], [x[4:].replace(".", ":") for x in sv], "| row:", m.group(1).strip() if m else None)
        rs = [x for x in pm["rp_paragraph_starts"] if a <= k(x) <= b]
        print("    rp pilcrows in span", rs, "next-verse-start?", [x for x in pm["rp_paragraph_starts"] if k(x) in ((b[0], b[1] + 1), (b[0] + 1, 1))])
    print("--- measured claims")
    rng = [x for x in RP if (11, 15) <= k(x) <= (13, 18)]
    def vs(s, refs=rng, wit=RP): return [(x[4:], wit[x].count(s)) for x in refs if s in wit[x]]
    for s in ("ὤφθη", "ἐβλήθη", "ἐδόθη", "ποιεῖ", "εἰς τὴν ἔρημον", "ἐστάθη", "Ὧδε", "Ὧδέ"):
        print(" ", s, vs(s))
    print("  skeleton oфthe verses", [x[4:] for x in rng if skel("ὤφθη") in [skel(w) for w in RP[x].split()]])
    print("  skeleton poiei", [x[4:] for x in rng if skel("ποιεῖ") in [skel(w) for w in RP[x].split()]])
    print("  seism in RP 11.19", "σεισμ" in RP["Rev.11.19"], "skeleton", skel("σεισμὸς") in [skel(w) for w in RP["Rev.11.19"].split()])
    print("  emous in SBL 13.14", skel("ἐμοὺς") in [skel(w) for w in SBL["Rev.13.14"].split()])
    print("  11.14 offset of notice", RP["Rev.11.14"].find("Ἡ οὐαὶ ἡ δευτέρα ἀπῆλθεν"), "len", len(RP["Rev.11.14"]))
    web = rev_lib.load_web_clean()
    print("  web type", type(web).__name__, (list(web)[:2] if isinstance(web, dict) else str(web)[:80]))
    if isinstance(web, dict):
        for ref in ("Rev.11.14", "Rev.11.19", "Rev.12.8", "Rev.12.12", "Rev.13.1", "Rev.13.8", "Rev.13.14", "Rev.13.18"):
            v = web.get(ref) or web.get(k(ref)); print("  WEB", ref, str(v)[:330])
    dv = json.load(open(P(r"Rev\rev_device_inventory.json"), encoding="utf-8"))
    cs = dv["citation_sweep_constants"]
    print("--- device: constants keys", list(cs.keys()))
    for kk, v in cs.items():
        if isinstance(v, dict) and kk != "claim_arm_evidence":
            for fam, val in v.items():
                sv = json.dumps(val, ensure_ascii=False)
                if any(t in sv for t in ("Rev.11.1", "Rev.12.", "Rev.13.", "Rev.14.1\"")) or fam in ("THEOPHANY_CATALOGUE",):
                    if isinstance(val, list):
                        flat = [x for x in val if isinstance(x, str)] or val
                        sel = [x for x in flat if isinstance(x, str) and (11, 14) <= k(x) <= (14, 1)] if all(isinstance(x, str) and x.startswith("Rev.") for x in flat) else None
                        print("  ", kk, fam, sel if sel is not None and fam != "THEOPHANY_CATALOGUE" else sv[:300])
                    else: print("  ", kk, fam, sv[:300])
        elif not isinstance(v, dict): print("  ", kk, json.dumps(v, ensure_ascii=False)[:400])
    print("--- how_these_are_used", json.dumps(dv["how_these_are_used"], ensure_ascii=False)[:1500])
    print("--- strategy lines")
    for i, l in enumerate(open(P(r"Rev\book_strategy_Rev.md"), encoding="utf-8"), 1):
        if re.search(r"12:12|13:9|13:11-13:18|P23|P22|P21 |P20|11:19|row-internal|closing-side|8:1-8:5|12:17/13:1|13:18", l):
            print("  L%d: %s" % (i, l.strip()[:520]))
elif mode == "layer":
    words = {};
    with open(P(r"Rev\review\extracts\W6_word_study.v1.jsonl"), encoding="utf-8") as f:
        for i, l in enumerate(f):
            if i == 0: continue
            o = json.loads(l)
            if "id" in o: words[o["id"]] = o
    print("word rows", len(words))
    def show(o):
        pd = o.get("parse_decoded", {})
        return "%s %s | strongs=%s[%s;%s] | parse=%s[%s;%s] | dec=%s[%s;%s] | lemma=%s[%s;%s] | twin=%s | ck=%s" % (
            o["id"], o["token"], o["strongs"].get("value"), o["strongs"].get("tier"), o["strongs"].get("src", o["strongs"].get("why")),
            o["parse_code"].get("value"), o["parse_code"].get("tier"), o["parse_code"].get("src"),
            json.dumps(pd.get("value"), ensure_ascii=False), pd.get("tier"), pd.get("src"),
            o["lemma"].get("value"), o["lemma"].get("tier"), o["lemma"].get("src"), (o.get("twin") or {}).get("value"), o.get("contested_keys"))
    want = json.load(open(os.path.join(W, "want_tokens.json"), encoding="utf-8"))
    for wit, ref, tok in want:
        hits = [o for o in words.values() if o["witness"] == wit and o["ref"] == ref and skel(o["token"]) == skel(tok)]
        if not hits: print("NOHIT", wit, ref, tok)
        for o in hits: print(show(o))
    print("--- twin parse disagreements over the part (identical skeleton; case/gender/number/person)")
    n = 0; alt = 0
    for o in words.values():
        if o["witness"] != "rp": continue
        if "alternative" in json.dumps(o.get("parse_code", {})) or o.get("parse_alternative"): alt += 1
        t = (o.get("twin") or {}).get("value")
        if not t or t not in words: continue
        b = words[t]
        if skel(o["token"]) != skel(b["token"]): continue
        da = (o.get("parse_decoded") or {}).get("value") or {}; db = (b.get("parse_decoded") or {}).get("value") or {}
        diffs = {kk: (da.get(kk), db.get(kk)) for kk in ("case", "gender", "number", "person") if kk in da and kk in db and str(da[kk]).lower() != str(db[kk]).lower()}
        if diffs:
            n += 1; print("  ", o["id"], o["token"], o["parse_code"]["value"], "|", b["id"], b["parse_code"]["value"], diffs)
    print("disagreements", n, "rp rows w/ alt", alt)
    ks = set()
    for o in words.values(): ks.update(o.keys())
    print("word keys union", sorted(ks))
    unres = [o["id"] for o in words.values() if any(isinstance(v, dict) and v.get("tier") in ("UNRESOLVED", "ASSUMED") for v in o.values())]
    print("rows with UNRESOLVED/ASSUMED field", len(unres), unres[:40])
