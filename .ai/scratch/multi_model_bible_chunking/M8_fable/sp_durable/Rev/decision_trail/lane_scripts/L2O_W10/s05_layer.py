import json, re
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
X = SP + r"\Rev\review\extracts\W10_word_study.v1.jsonl"
words, lem = {}, {}
with open(X, encoding="utf-8") as f:
    f.readline()
    for line in f:
        r = json.loads(line)
        if "id" in r: words[r["id"]] = r
        else: lem[r["key"]] = r
sbl0 = next(r for r in words.values() if r["witness"] == "sbl")
print("SBL row sample:", json.dumps(sbl0, ensure_ascii=False)[:1400])
def strip(t): return re.sub(r"[,.·;’ʼ⸀⸁⸂⸃]", "", t)
def find(ref, tok, wit="rp"):
    out = [r for r in words.values() if r["ref"] == ref and r["witness"] == wit and strip(r["token"]) == tok]
    return sorted(out, key=lambda r: r["index"])
def g(r, k, sub="value"):
    x = r.get(k); return None if x is None else (x.get(sub) if isinstance(x, dict) else x)
def brief(r):
    pd = r.get("parse_decoded") or {}
    return {"id": r["id"], "tok": r["token"], "parse": [g(r, "parse_code"), (r.get("parse_code") or {}).get("tier"), (r.get("parse_code") or {}).get("src")],
            "dec": [pd.get("summary"), pd.get("tier"), pd.get("src")], "alt": r.get("parse_alt") or r.get("alternative_parse"),
            "lemma": [g(r, "lemma"), (r.get("lemma") or {}).get("tier"), (r.get("lemma") or {}).get("src"), (r.get("lemma") or {}).get("key")],
            "lex": r.get("lexeme_keys"), "contested": r.get("contested_keys"), "twin": g(r, "twin")}
T = [("Rev.21.11","ἔχουσαν"),("Rev.21.10","πόλιν"),("Rev.21.10","καταβαίνουσαν"),("Rev.21.15","λαλῶν"),("Rev.21.9","ἐλάλησεν"),("Rev.21.15","μετρήσῃ"),
     ("Rev.21.22","εἶδον"),("Rev.21.20","ἕβδομος"),("Rev.21.10","ἔδειξέν"),("Rev.22.1","ἔδειξέν"),("Rev.22.8","δεικνύοντός"),
     ("Rev.22.5","βασιλεύσουσιν"),("Rev.22.6","λέγει"),("Rev.22.6","ἀπέστειλεν"),("Rev.22.7","ἔρχομαι"),
     ("Rev.22.8","ἤκουσα"),("Rev.22.8","ἔβλεψα"),("Rev.22.8","ἔπεσον"),("Rev.22.8","προσκυνῆσαι"),("Rev.22.9","λέγει"),("Rev.22.9","προσκύνησον"),
     ("Rev.22.10","λέγει"),("Rev.22.10","σφραγίσῃς"),("Rev.22.11","ἀδικησάτω"),("Rev.22.11","ῥυπαρευθήτω"),("Rev.22.11","ποιησάτω"),("Rev.22.11","ἁγιασθήτω"),
     ("Rev.22.12","ἔρχομαι"),("Rev.22.14","ποιοῦντες"),("Rev.22.16","Ἐγὼ"),("Rev.22.16","ἔπεμψα"),("Rev.22.16","ὑμῖν"),("Rev.22.16","μαρτυρῆσαι"),
     ("Rev.22.17","λέγουσιν"),("Rev.22.17","εἰπάτω"),("Rev.22.17","ἐρχέσθω"),("Rev.22.17","λαβέτω"),
     ("Rev.22.18","Μαρτυρῶ"),("Rev.22.18","ἐπιθῇ"),("Rev.22.19","ἀφέλῃ"),("Rev.22.20","Λέγει"),("Rev.22.20","μαρτυρῶν"),("Rev.22.20","κύριε"),("Rev.22.20","Ἰησοῦ"),("Rev.22.20","ἔρχου")]
res = {}
for ref, tok in T:
    hits = find(ref, tok)
    for r in hits:
        b = brief(r)
        tw = words.get(b["twin"]) if b["twin"] else None
        b["twin_row"] = brief(tw) if tw else None
        res.setdefault(ref + " " + tok, []).append(b)
        print("W", ref, tok, json.dumps(b, ensure_ascii=False))
    if not hits: print("W", ref, tok, "NO RP ROW")
json.dump(res, open(r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W10\work\layer_hits.json", "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
for k in ["G1166", "G3140", "G2980", "G1442", "G4098", "G3004"]:
    L = lem.get(k)
    if not L: print("LEM", k, "absent"); continue
    bo = L["book_occurrences"]
    print("LEM", k, L["headwords"]["value"], L["headwords"]["tier"], L["headwords"]["src"], "rp", bo["rp"]["count"], bo["rp"]["refs"] if bo["rp"]["count"] < 20 else "...", "| AS keys", [a.get("key") for a in L["lexicon"]["abbott_smith"]])
# parse disagreement scan: twin pairs with equal skeleton-ish token but different case/gender/number in decoded value
def cgn(r):
    pd = (r.get("parse_decoded") or {}).get("value") or {}
    if not isinstance(pd, dict): return None
    return tuple((pd.get(x) or "").lower() or None for x in ("case", "gender", "number"))
import unicodedata
def fold(t):
    t = unicodedata.normalize("NFD", strip(t).lower()); return "".join(c for c in t if not unicodedata.combining(c)).replace("ς", "σ")
dis = []
for r in words.values():
    if r["witness"] != "rp": continue
    tw = words.get(g(r, "twin") or "")
    if not tw: continue
    a, b = cgn(r), cgn(tw)
    if a and b and fold(r["token"]) == fold(tw["token"]):
        diff = [i for i in range(3) if a[i] and b[i] and a[i] != b[i]]
        if diff: dis.append((r["id"], r["token"], a, tw["id"], b))
print("PARSE DISAGREEMENTS (identical form, case/gender/number differ):", len(dis))
for d in dis: print("  ", d)
# AS unnumbered anywhere among lemma rows in extract
asu = [k for k, L in lem.items() if any(a.get("key") == "K_AS_LEMMA_UNNUMBERED" for a in L["lexicon"]["abbott_smith"])]
print("lemma rows with K_AS_LEMMA_UNNUMBERED:", len(asu), asu[:10])
# strategy REPORTED claims
st = open(SP + r"\Rev\book_strategy_Rev.md", encoding="utf-8").read()
for pat in ["22:5/22:6", "22:9/22:10", "22:21", "21:10 and 22:1", "21:10", "12 skeleton", "twelve", "duration", "22:14", "22:18", "canon"]:
    for m in list(re.finditer(re.escape(pat), st))[:3]:
        ln = st.count("\n", 0, m.start()) + 1
        print("STRAT", pat, "L%d" % ln, st[max(0, m.start()-160):m.start()+200].replace("\n", " "))
dv = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
csc = dv["citation_sweep_constants"]
s = json.dumps(csc, ensure_ascii=False)
i = s.find('"HEARING": "closing_candidate"'); print("ROLES", s[max(0, i-900):i+1400])
for key, val in csc.items():
    if key.endswith("_PAIRS") and isinstance(val, list):
        vv = json.dumps(val)
        if any(x in vv for x in ['"22:16"', '[22, 16]', "22.16", '"21:22"', '[21, 22]', "21.22", "[22, 5]", '"22:5"', "22.5\""]):
            print("PAIRS", key, [p for p in val if any(str(t) in json.dumps(p) for t in ["22, 16", "21, 22", "22, 5]", "22:16", "21:22", "22:5\""])][:5])
fam = dv["formulae"]["rom_ego_eimi"]; print("rom_ego_eimi", fam["family"], fam.get("gloss"), fam["verses_rp"][-5:])
fam = dv["formulae"]["eis_tous_aionas_ton_aionon"]; print("eis_tous", fam["family"], fam.get("gloss"))
fam = dv["formulae"]["amen"]; print("amen sbl", fam["verses_sbl"][-4:], "rp", fam["verses_rp"][-4:])
