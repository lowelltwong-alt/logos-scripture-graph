import json, re, sys, unicodedata
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1F_W9"
def J(rel): return json.load(open(SP + rel, encoding="utf-8"))
def inr(c, v, lo=(19, 9), hi=(21, 10)): return lo <= (c, v) <= hi
def cv(x):
    if isinstance(x, (list, tuple)) and len(x) >= 2 and all(isinstance(i, int) for i in x[:2]): return (x[0], x[1])
    if isinstance(x, str):
        m = re.search(r"(\d+)[:.](\d+)$", x)
        if m: return (int(m.group(1)), int(m.group(2)))
    return None
def S(s, n=600):
    s = s if isinstance(s, str) else json.dumps(s, ensure_ascii=False)
    return s[:n]
rp = {}; sbl = {}
for d, rel in ((rp, r"\Rev\Rev_rp.txt"), (sbl, r"\Rev\Rev_sbl.txt")):
    for l in open(SP + rel, encoding="utf-8"):
        a, _, b = l.rstrip("\n").partition("\t"); d[a] = b
rows = [json.loads(l) for l in open(OUT + r"\work\W9_rows.jsonl", encoding="utf-8")]
sec = sys.argv[1:]
def strip(s):
    s = unicodedata.normalize("NFD", s)
    return "".join(ch for ch in s if not unicodedata.combining(ch)).lower().replace("ς", "σ")
part = [k for k in rp if cv(k) and inr(*cv(k), lo=(19, 11), hi=(21, 8))]
if "dev" in sec:
    inv = J(r"\Rev\rev_device_inventory.json")
    c = inv["citation_sweep_constants"]
    k0 = [k for k in c if k.endswith("_PAIRS")][0]
    print("sample", k0, S(c[k0], 200))
    for k, v in c.items():
        if not isinstance(v, list):
            print("  nonlist", k, S(v, 120)); continue
        hit = sorted(set(cv(x) for x in v if cv(x) and inr(*cv(x))))
        if hit: print(k, hit)
    print("attribution", S(inv.get("attribution"), 500))
    f = inv["formulae"]
    print("formula keys", len(f)); k1 = "kai_eidon"; print({kk: S(vv, 160) for kk, vv in f[k1].items()})
    print("how_to_use/closing keys:", [k for k in inv.keys()])
if "marks" in sec:
    pm = J(r"\Rev\pmarks_Rev.json")
    print("rp starts", [x for x in pm["rp_paragraph_starts"] if inr(*cv(x))])
    print("rp mid", [x for x in pm["rp_paragraph_midverse"] if inr(*cv(x))])
    print("web starts", [x for x in pm["web_paragraph_starts"] if inr(*cv(x))])
    print("web mid", S([x for x in pm["web_paragraph_midverse"] if cv(x) and inr(*cv(x))]))
    print("sbl sites", [x for x in pm["sbl_variant_sites"] if inr(*cv(x))])
    print("diffs", [x for x in pm["rp_sbl_differences"] if cv(x) and inr(*cv(x))])
    print("fn", {x: n for x, n in pm["web_footnote_verses"].items() if inr(*cv(x))})
if "plan" in sec:
    pl = J(r"\Rev\strategy_plan_Rev.json")
    for p in pl["parents"]:
        if p.get("id") in ("P31", "P32", "P33", "P34", "P35", "P36"): print(S(p, 700))
    print("cal rule:", pl["cal_no_onset"]["rule"])
    print("cal verses 19-21:", [x for x in pl["cal_no_onset"]["verses_web"] if cv(x) and inr(*cv(x))])
    for key in ("device_review_items", "for_fable_end_review", "zone_dispositions"):
        for it in pl[key]:
            s = json.dumps(it, ensure_ascii=False)
            if re.search(r"\b(19|20|21):\d", s): print(key, S(s, 700))
    for p in pl["parts"]:
        if p.get("id") == "W9": print(S(p, 600))
    dp = J(r"\Rev\rev_web_departures.v1.json")
    print("tier", dp["provenance_tier"]); print("note", dp["departure_list_note"])
    for it in dp["departure_list"] + dp["routed_to_end_review"]:
        s = json.dumps(it, ensure_ascii=False)
        if re.search(r"Rev\.(19|20|21)\.|\b(19|20|21):\d", s): print("DEP", s)
if "stems" in sec:
    stems = {"seated": "καθημεν", "name": "ονομα", "call": "καλ(ου|ει)", "mouth": "στοματ", "gather": "συν(αγ|ηγ|αχ)", "flesh": "σαρκ", "bird": "ορνε", "falseprophet": "ψευδοπροφητ", "beast": "θηρι", "dragon": "δρακοντ", "devil": "διαβολ", "satan": "σατανα", "thousand_years": "χιλια ετη", "lake": "λιμν", "judged": "εκριθησαν", "new": "καιν", "passed": "απηλθ", "angel": "αγγελ", "throne": "θρον", "idou": "ιδου", "second_death": "δευτερ", "eidon": "ειδον", "ekousa": "ηκουσα", "makarios": "μακαρι", "first": "πρωτ", "book": "βιβλ", "write": "γραψον", "plan": "πλαν"}
    for n, pat in stems.items():
        hits = []
        for k in part:
            m = len(re.findall(pat, strip(rp[k])))
            if m: hits.append(k[4:] + ("x%d" % m if m > 1 else ""))
        print(n, pat.encode("unicode_escape").decode()[:0], hits)
if "web" in sec:
    lines = open(SP + r"\Rev\Rev_web_clean.txt", encoding="utf-8").read().split("\n")
    print("web lines", len(lines)); print([S(x, 80) for x in lines[:4]])
    for q in ("each one according to his works", "I will give him these things", "according to his works", "these things"):
        for i, l in enumerate(lines):
            if q in l and re.search(r"^\S*(20|21)", l[:12] if l[:3] != "   " else "x"): pass
        hits = [(i, S(l, 220)) for i, l in enumerate(lines) if q in l]
        print("Q:", q, len(hits));
        for h in hits[:6]: print("   ", h)
if "morph" in sec:
    path = SP + r"\Rev\review\extracts\W9_word_study.v1.jsonl"
    want = {"Rev.19.11", "Rev.19.15", "Rev.19.16", "Rev.20.6", "Rev.20.7", "Rev.20.8", "Rev.20.10"}
    n = 0; kinds = {}
    shown = 0
    with open(path, encoding="utf-8") as fh:
        for i, l in enumerate(fh):
            if i == 0:
                h = json.loads(l); print("header keys", list(h.keys())); print(S({k: v for k, v in h.items() if not isinstance(v, (list, dict))}, 600)); continue
            r = json.loads(l); n += 1
            kd = r.get("row_type") or r.get("kind") or r.get("type") or "?"
            kinds[kd] = kinds.get(kd, 0) + 1
            if kinds[kd] == 1: print("first of", kd, "keys", list(r.keys()), S({k: v for k, v in r.items() if not isinstance(v, (list, dict))}, 700))
            s = json.dumps(r, ensure_ascii=False)
            ref = None
            for k in ("ref", "verse", "verse_ref", "osis"):
                if isinstance(r.get(k), str): ref = r[k]; break
            if ref in want and ("witness" not in r or str(r.get("witness")).lower().startswith("r")):
                txt = json.dumps({k: v for k, v in r.items() if not isinstance(v, (list, dict)) or k in ("morph", "parse", "morphology")}, ensure_ascii=False)
                if re.search(r"verb|V-|\"V", txt) : print("W", S(txt, 420))
    print("rows", n, kinds)
if "rule10" in sec:
    SIG = "⸀⸁⸂⸃⸄⸅[]"
    def words(s):
        s = "".join(ch for ch in s if ch not in SIG)
        s = s.replace("ʼ", "’")
        return [w for w in re.split(r"[^\w’]+", strip(s)) if w]
    pm = J(r"\Rev\pmarks_Rev.json"); diffs = set(pm["rp_sbl_differences"]); sites = set(pm["sbl_variant_sites"])
    tot = 0; bad = 0; noncontig = []
    pat = re.compile(r"([\u0370-\u03ff\u1f00-\u1fff][^()“”]*?)\s*\((rp|sbl):Rev\.(\d+)\.(\d+)\)")
    for r in rows:
        blob = {k: r[k] for k in ("boundary_rationale", "strongest_rejected_alternative", "device_notes")}
        disclosed = set(m.group(1) for m in re.finditer(r"\(sbl:(Rev\.\d+\.\d+)\)", r["device_notes"]))
        for fld, txt in blob.items():
            for m in pat.finditer(txt):
                q, face, c, v = m.group(1).strip().strip("“”"), m.group(2), m.group(3), m.group(4)
                ref = "Rev.%s.%s" % (c, v); tot += 1
                src = rp if face == "rp" else sbl
                if q not in src.get(ref, ""):
                    bad += 1; print("NOT-SUBSTRING", r["decision_id"], fld, face, ref, q.encode("unicode_escape").decode()[:80])
                if face == "rp" and fld != "device_notes" and ref in diffs:
                    qw = words(q); sw = words(sbl[ref]); L = len(qw)
                    ok = any(sw[i:i + L] == qw for i in range(len(sw) - L + 1))
                    if not ok: noncontig.append((r["decision_id"], fld, ref, len(qw), ref in disclosed))
    print("tagged greek quotes", tot, "not substring", bad)
    print("rp warrant quotes not contiguous in SBL (row, field, verse, nwords, sbl-disclosed-in-notes):")
    for x in noncontig: print("  ", x)
    refq = 0; refbad = 0
    for r in rows:
        for e in r["boundary_evidence_refs"]:
            m = re.match(r"(rp|sbl):Rev\.(\d+)\.(\d+)(-Rev\.\d+\.\d+)? ", e)
            for g in re.findall(r"[\u0370-\u03ff\u1f00-\u1fff][\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f’ ,·]*[\u0370-\u03ff\u1f00-\u1fff]", e):
                refq += 1
                ref = "Rev.%s.%s" % (m.group(2), m.group(3))
                if m.group(4) or g not in rp.get(ref, ""):
                    if not any(g in rp[k] for k in part + ["Rev.19.9", "Rev.19.10", "Rev.21.9"]): refbad += 1; print("REFQ-MISS", r["decision_id"], e[:60])
                    elif g not in rp.get(ref, ""): print("REFQ-other-verse", r["decision_id"], e[:70])
    print("refs greek runs", refq, "missing", refbad)
    # untagged greek runs in prose
    for r in rows:
        for fld in ("boundary_rationale", "strongest_rejected_alternative", "device_notes"):
            t = pat.sub("", r[fld])
            left = re.findall(r"[\u0370-\u03ff\u1f00-\u1fff⸀⸂⸃][^A-Za-z(]*", t)
            if left: print("UNTAGGED", r["decision_id"], fld, len(left), [x.encode("unicode_escape").decode()[:50] for x in left[:3]])
if "lex" in sec:
    ban = r"\b(sequel|flashback|recapitulat\w*|parallel account|cycle restart|before|after|during|again|then|later|earlier|next|preterist|historicist|futurist|idealist|\w*millennial\w*|millennium|Rome|Roman|church|Antichrist|Christ|Jesus|Ezekiel|Isaiah|Daniel|Genesis|Psalm\w*|Exodus|Zechariah|majuscule|minuscule|sample|TODO|TBD)\b"
    for r in rows:
        for fld in ("boundary_rationale", "strongest_rejected_alternative", "device_notes", "literature_type_guess", "parent_collection"):
            for m in re.finditer(ban, r[fld]):
                a = max(0, m.start() - 45); print(r["decision_id"], fld[:8], "|", r[fld][a:m.end() + 40].encode("ascii", "replace").decode())
        for fld in ("boundary_rationale", "strongest_rejected_alternative", "device_notes"):
            for m in re.finditer(r"(?<!Rev\.)(?<!\d)\d+\.\d+", r[fld]):
                pre = r[fld][max(0, m.start() - 12):m.start()]
                if "Rev." not in pre: print("DECIMAL?", r["decision_id"], fld, r[fld][max(0, m.start() - 20):m.end() + 5])
            sents = re.split(r"(?<=[.])\s+(?=[A-Z“n])", r[fld])
            for s in sents:
                if not re.search(r"\((MEASURED|EXTRACTED|TRANSCRIBED|REPORTED|INFERRED|ASSUMED|UNAVAILABLE)\)", s) and "attribution terms" not in s:
                    print("NOTIER", r["decision_id"], fld[:8], "|", s[:150].encode("ascii", "replace").decode())
