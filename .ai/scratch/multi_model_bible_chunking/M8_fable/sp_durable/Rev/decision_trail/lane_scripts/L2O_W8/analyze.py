"""L2O W8 byte work: collation, marks, witness differences, departures, measurements, layer lookups.
Reads pinned files read-only; writes only work/analyze_out.json."""
import importlib.util, json, re, sys, unicodedata
S = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W8\work"
spec = importlib.util.spec_from_file_location("rev_lib", S + r"\tools\rev_lib.py")
rl = importlib.util.module_from_spec(spec); spec.loader.exec_module(rl)
wit = rl.load_witnesses(); RP, SBL = wit["rp"], wit["sbl"]
WEB = rl.load_web_clean()
pm = rl.load_pmarks()
rows = [json.loads(l) for l in open(W + r"\W8_rows.jsonl", encoding="utf-8") if l.strip()]
out = {}
def k(ref):
    m = re.match(r"Rev\.(\d+)\.(\d+)", ref); return (int(m.group(1)), int(m.group(2)))
ORDER = sorted(RP.keys())
def nxt(cv):
    i = ORDER.index(cv); return ORDER[i + 1] if i + 1 < len(ORDER) else None
GRK = re.compile(r"[\u0370-\u03FF\u1F00-\u1FFF\u2E00-\u2E0F][\u0370-\u03FF\u1F00-\u1FFF\u0300-\u036F\u2E00-\u2E0F\u2019\u02BC ,·.;]*[\u0370-\u03FF\u1F00-\u1FFF\u2E03\u2E05]")
TOK = re.compile(r"\((rp|sbl|web):Rev\.(\d+)\.(\d+)\)")
LEAD = re.compile(r"^(rp|sbl|web):Rev\.(\d+)\.(\d+)")
def strings(o, path=""):
    if isinstance(o, str): yield path, o
    elif isinstance(o, list):
        for i, x in enumerate(o): yield from strings(x, f"{path}[{i}]")
    elif isinstance(o, dict):
        for kk, x in o.items(): yield from strings(x, f"{path}.{kk}" if path else kk)
# 1 collation
coll = {"checked": 0, "byte_ok": 0, "fail": [], "per_row": {}}
rpq = []  # RP quotations with verse
for r in rows:
    n = 0
    for fld, s in strings(r):
        for m in GRK.finditer(s):
            q = m.group(0).strip(" ,.;·")
            if not q: continue
            t = TOK.search(s, m.end())
            if t: wt, cv = t.group(1), (int(t.group(2)), int(t.group(3)))
            else:
                L = LEAD.match(s)
                if L: wt, cv = L.group(1), (int(L.group(2)), int(L.group(3)))
                else: wt, cv = "?", None
            src = {"rp": RP, "sbl": SBL}.get(wt, RP)
            hay = src.get(cv, "") if cv else ""
            coll["checked"] += 1; n += 1
            if q in hay:
                coll["byte_ok"] += 1
                if wt == "rp": rpq.append((r["decision_id"], fld, q, cv))
            else:
                anywhere = [f"{w}:{c}.{v}" for w, d in (("rp", RP), ("sbl", SBL)) for (c, v), t2 in d.items() if q in t2]
                coll["fail"].append({"row": r["decision_id"], "field": fld, "q": q, "cited": f"{wt}:{cv}", "found_in": anywhere[:5], "collate": rl.collate(q, hay) if hay else "nohay"})
        coll["per_row"][r["decision_id"]] = n
out["collation"] = coll
# 2 marks / signs / differences per row
starts = set(pm["rp_paragraph_starts"]); mids = pm["rp_paragraph_midverse_offsets"]
signs = pm["sbl_variant_sites"]; diffs = set(pm["rp_sbl_differences"]); webp = set(pm["web_paragraph_starts"])
mk = {}
for r in rows:
    a, b = r["span"].split("-"); A, B = k(a), k(b)
    vs = [cv for cv in ORDER if A <= cv <= B]; after = nxt(B)
    rf = lambda cv: f"Rev.{cv[0]}.{cv[1]}"
    txt = json.dumps(r, ensure_ascii=False)
    mk[r["decision_id"]] = {
        "first_rp_start": rf(A) in starts, "interior_rp_starts": [rf(c) for c in vs[1:] if rf(c) in starts],
        "after": rf(after), "after_rp_start": rf(after) in starts,
        "rp_mid_in_span_or_after": {rf(c): mids[rf(c)] for c in vs + [after] if rf(c) in mids},
        "sign_verses": [rf(c) for c in vs if rf(c) in signs],
        "sign_verses_listed_in_row": [rf(c) for c in vs if rf(c) in signs and (f"{c[0]}:{c[1]}" in txt or rf(c) in txt)],
        "diff_verses": [rf(c) for c in vs if rf(c) in diffs],
        "web_par_starts": [rf(c) for c in vs + [after] if rf(c) in webp]}
out["marks"] = mk
out["sign_site_shape"] = {kk: signs[kk] for kk in list(signs)[:1]}
# 3 C6: RP quotation at a difference verse -- contiguous in SBLGNT skeleton? touches a sign?
c6 = []
for rid, fld, q, cv in rpq:
    ref = f"Rev.{cv[0]}.{cv[1]}"
    if ref not in diffs: continue
    sq = rl.skeleton(q).strip(); ss = rl.skeleton(SBL.get(cv, ""))
    contig = (" " + sq + " ") in (" " + " ".join(ss.split()) + " ")
    row = next(x for x in rows if x["decision_id"] == rid)
    disclosed = (f"sbl:{ref}" in json.dumps(row, ensure_ascii=False))
    if not contig:
        c6.append({"row": rid, "field": fld, "q": q, "verse": ref, "sbl_contiguous": contig, "row_has_sbl_token_at_verse": disclosed})
out["c6_noncontiguous"] = c6
# 4 departures 17-19
dep = json.load(open(S + r"\rev_web_departures.v1.json", encoding="utf-8"))
out["departures"] = [d for d in dep["departure_list"] if re.search(r"Rev\.(17|18|19)\.", json.dumps(d))]
out["departure_shape"] = dep["departure_list"][0] if dep["departure_list"] else None
# 5 device inventory hits in 17:1-19:11
dev = json.load(open(S + r"\rev_device_inventory.json", encoding="utf-8"))
hits = {}
for fk, fe in dev["formulae"].items():
    s = json.dumps(fe, ensure_ascii=False)
    found = sorted(set(re.findall(r"Rev\.(?:17|18|19)\.\d+", s)), key=k)
    found = [f for f in found if k(f) <= (19, 11)]
    if found: hits[fk] = found
out["device_hits"] = hits
# 6 measurements on RP (and SBL/WEB where named)
def verses_with(d, pred, rng=None):
    return [f"{c}:{v}" for (c, v), t in sorted(d.items()) if (rng is None or rng[0] <= (c, v) <= rng[1]) and pred(t)]
sk = lambda t: rl.skeleton(t)
M = {}
M["porn_17_1_6"] = verses_with(RP, lambda t: "πορν" in sk(t), ((17, 1), (17, 6)))
M["eides_ch17"] = verses_with(RP, lambda t: "εἶδες" in t, ((17, 1), (17, 18)))
M["kai_legei_moi_book"] = verses_with(RP, lambda t: " και λεγει μοι " in " " + " ".join(sk(t).split()) + " ")
M["epesen_18_2"] = {"rp": len(re.findall(r"\bεπεσεν\b", sk(RP[(18, 2)]))), "sbl": len(re.findall(r"\bεπεσεν\b", sk(SBL[(18, 2)])))}
M["mia_ora_ch18"] = verses_with(RP, lambda t: "μια ωρα" in " ".join(sk(t).split()), ((18, 1), (18, 24)))
M["sou_18_14"] = re.findall(r"\bσου\b", sk(RP[(18, 14)]))
M["en_soi_eti"] = {f"18:{v}": " ".join(sk(RP[(18, v)]).split()).count("εν σοι ετι") for v in (21, 22, 23)}
M["ekrinen_book"] = verses_with(RP, lambda t: re.search(r"\bεκρινεν\b", sk(t)) is not None)
M["hemon_19_1_8"] = verses_with(RP, lambda t: re.search(r"\bημων\b", sk(t)) is not None, ((19, 1), (19, 8)))
M["grapson_book"] = verses_with(RP, lambda t: re.search(r"\bγραψον\b", sk(t)) is not None)
M["ora_me_book"] = verses_with(RP, lambda t: "ορα μη" in " ".join(sk(t).split()))
M["angel_19_1_10"] = verses_with(RP, lambda t: "αγγελ" in sk(t), ((19, 1), (19, 10)))
M["angel_ch17_18"] = verses_with(RP, lambda t: "αγγελ" in sk(t), ((17, 1), (18, 24)))
M["pantokrator_19_6"] = {"rp": "παντοκρατωρ" in sk(RP[(19, 6)]), "sbl": "παντοκρατωρ" in sk(SBL[(19, 6)])}
M["kai_eidon_17_6"] = "Καὶ εἶδον" in RP[(17, 6)]
q = {}
for v in range(1, 22):
    t = WEB.get((18, v), ""); q[f"18:{v}"] = (t.count("\u201c"), t.count("\u201d"))
M["web_quotes_18"] = q
M["web_quotes_19"] = {f"19:{v}": (WEB[(19, v)].count("\u201c"), WEB[(19, v)].count("\u201d"), WEB[(19, v)][-12:]) for v in range(5, 10)}
M["web_subs"] = {"18:2 Fallen": "Fallen, fallen is Babylon the great" in WEB[(18, 2)], "19:3 A second said": "A second said" in WEB[(19, 3)], "web_18_11": WEB[(18, 11)][:90]}
M["texts"] = {f"rp {c}:{v}": RP[(c, v)] for c, v in ((18, 8), (18, 9), (18, 14), (18, 17), (18, 20), (19, 3), (19, 6), (17, 10))}
M["texts"].update({f"sbl {c}:{v}": SBL[(c, v)] for c, v in ((19, 3), (19, 6), (17, 9), (17, 10), (18, 8))})
M["texts"]["web 19:3"] = WEB[(19, 3)][:120]
out["measure"] = M
# 7 layer lookups
want = [("rp", "Rev.18.4", "Ἔξελθε"), ("sbl", "Rev.18.4", "Ἐξέλθατε"), ("rp", "Rev.18.11", "κλαύσουσιν"), ("rp", "Rev.18.11", "πενθήσουσιν"),
        ("sbl", "Rev.18.11", "κλαίουσιν"), ("sbl", "Rev.18.11", "πενθοῦσιν"), ("rp", "Rev.18.24", "αἵματα"), ("sbl", "Rev.18.24", "αἷμα"),
        ("rp", "Rev.18.22", "ἀκουσθῇ"), ("rp", "Rev.18.22", "εὑρεθῇ"), ("rp", "Rev.18.23", "φάνῃ"), ("rp", "Rev.18.21", "εὑρεθῇ"),
        ("rp", "Rev.18.1", "εἶδον"), ("rp", "Rev.18.4", "ἤκουσα"), ("rp", "Rev.17.18", "εἶδες"), ("rp", "Rev.17.8", "εἶδες"), ("rp", "Rev.17.8", "ὃ"),
        ("rp", "Rev.17.15", "εἶδες"), ("rp", "Rev.17.15", "λέγει"),
        ("rp", "Rev.18.8", "*V"), ("rp", "Rev.18.9", "κλαύσουσιν"), ("rp", "Rev.18.9", "κόψονται"), ("rp", "Rev.18.14", "σου"), ("rp", "Rev.18.14", "σοῦ"),
        ("rp", "Rev.18.6", "Ἀπόδοτε"), ("rp", "Rev.18.20", "Εὐφραίνου"), ("rp", "Rev.18.20", "οὐρανέ"),
        ("rp", "Rev.19.1", "ἡμῶν"), ("rp", "Rev.19.5", "ἡμῶν"), ("rp", "Rev.19.6", "ἡμῶν"), ("rp", "Rev.19.10", "εἰμὶ"), ("rp", "Rev.19.10", "εἰμι"),
        ("rp", "Rev.19.3", "εἴρηκεν"), ("sbl", "Rev.19.3", "εἴρηκαν"), ("rp", "Rev.17.1", "*πορν"), ("rp", "Rev.17.2", "*πορν"), ("rp", "Rev.17.4", "*πορν"), ("rp", "Rev.17.5", "*πορν"),
        ("rp", "Rev.19.9", "λέγει"), ("rp", "Rev.19.9", "Γράψον")]
words = {}; lemmas = {}
f = open(S + r"\review\extracts\W8_word_study.v1.jsonl", encoding="utf-8"); f.readline()
for line in f:
    o = json.loads(line)
    if "id" in o: words[o["id"]] = o
    else: lemmas[o["key"]] = o
def slim(o):
    pd = o.get("parse_decoded", {}) or {}
    return {"id": o["id"], "token": o["token"], "parse": (o.get("parse_code") or {}).get("value"), "parse_tier": (o.get("parse_code") or {}).get("tier"),
            "parse_src": (o.get("parse_code") or {}).get("src"), "decoded": pd.get("value"), "dec_tier": pd.get("tier"), "dec_src": pd.get("src"),
            "lemma": (o.get("lemma") or {}).get("value"), "lemma_tier": (o.get("lemma") or {}).get("tier"), "lemma_src": (o.get("lemma") or {}).get("src"),
            "keys": o.get("lexeme_keys"), "contested": o.get("contested_keys"), "twin": (o.get("twin") or {}).get("value"), "alt": o.get("parse_alt") or o.get("alternative_parse")}
L = []
for w, ref, tok in want:
    for o in words.values():
        if o["witness"] != w or o["ref"] != ref: continue
        t = unicodedata.normalize("NFC", o["token"])
        ok = (tok == "*V" and str((o.get("parse_code") or {}).get("value", "")).startswith("V")) or \
             (tok.startswith("*") and tok != "*V" and tok[1:] in rl.skeleton(t)) or t == unicodedata.normalize("NFC", tok)
        if ok:
            s = slim(o); tw = words.get(s["twin"]) if s["twin"] else None
            s["twin_parse"] = slim(tw) if tw else None
            L.append(s)
out["layer"] = L
out["word_row_keys"] = sorted(next(iter(words.values())).keys())
# 8 parse disagreements (identical form, case/gender/number differ) among cited tokens and across the part
def cgn(o):
    v = (o.get("parse_decoded") or {}).get("value") or {}
    return {x: v.get(x) for x in ("case", "gender", "number") if v.get(x)}
pdis = []
for o in words.values():
    if o["witness"] != "rp": continue
    tw = words.get((o.get("twin") or {}).get("value") or "")
    if not tw: continue
    if unicodedata.normalize("NFC", o["token"]) != unicodedata.normalize("NFC", tw["token"]): continue
    a, b = cgn(o), cgn(tw)
    common = set(a) & set(b)
    if any(str(a[x]).lower() != str(b[x]).lower() for x in common):
        pdis.append({"rp": o["id"], "sbl": tw["id"], "token": o["token"], "rp_parse": (o.get("parse_code") or {}).get("value"), "rp_cgn": a, "sbl_parse": (tw.get("parse_code") or {}).get("value"), "sbl_cgn": b})
out["parse_disagreements_part"] = pdis
out["lemma_keys_for_porn"] = {kk: (lemmas[kk].get("headwords") or {}).get("value") for kk in lemmas if any("πορν" in rl.skeleton(h) for h in ((lemmas[kk].get("headwords") or {}).get("value") or []))}
json.dump(out, open(W + r"\analyze_out.json", "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
print("collation", coll["checked"], coll["byte_ok"], len(coll["fail"]), "c6", len(c6), "layer", len(L), "pdis", len(pdis), "deps", len(out["departures"]))
