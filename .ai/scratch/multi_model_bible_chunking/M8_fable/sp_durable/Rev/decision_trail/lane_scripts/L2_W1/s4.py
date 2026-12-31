import json, re, sys, importlib.util
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W1\work"
spec = importlib.util.spec_from_file_location("rev_lib", SP + r"\Rev\tools\rev_lib.py")
rev_lib = importlib.util.module_from_spec(spec); sys.modules["rev_lib"] = rev_lib; spec.loader.exec_module(rev_lib)
sk = rev_lib.skeleton
o = []
def P(*a): o.append(" ".join(str(x) for x in a))
words = {}; lemmas = {}; header = None
with open(SP + r"\Rev\review\extracts\W1_word_study.v1.jsonl", encoding="utf-8") as f:
    for n, line in enumerate(f):
        ob = json.loads(line)
        if n == 0: header = ob; continue
        if "token" in ob: words[ob["id"]] = ob
        else: lemmas[ob["key"]] = ob
P("words", len(words), "lemmas", len(lemmas), "header counts", json.dumps(header["counts"]))
P("header sources", json.dumps(header["sources"], ensure_ascii=False)[:1500])
def line(w):
    st = w["strongs"]
    return "%s|%s|%s|%s|lem=%s(%s)|str=%s(%s)%s" % (w["id"], w["token"], w["parse_code"]["value"], (w["parse_decoded"].get("summary") or json.dumps(w["parse_decoded"]["value"], ensure_ascii=False)), w["lemma"]["value"], w["lemma"]["tier"], st.get("value"), st.get("tier"), (" CONTESTED=" + ",".join(w["contested_keys"])) if w.get("contested_keys") else "")
WANT = {"Rev.1.1": ["Ἰωάννῃ", "τάχει", "δεῖ"], "Rev.1.3": ["γὰρ", "καιρὸς", "Μακάριος", "ἐγγύς"], "Rev.1.4": ["Ἰωάννης", "ὑμῖν", "θεοῦ"],
        "Rev.1.5": ["λούσαντι"], "Rev.1.6": ["ἡμᾶς", "Ἀμήν"], "Rev.1.7": ["Ἰδού", "ἔρχεται", "ἀμήν", "αὐτὸν"],
        "Rev.1.8": ["Ἐγώ", "εἰμι", "λέγει", "κύριος", "θεός", "ἐρχόμενος", "παντοκράτωρ"], "Rev.1.9": ["Ἐγὼ", "ἐγενόμην"],
        "Rev.1.10": ["Ἐγενόμην", "ἤκουσα", "φωνὴν"], "Rev.1.11": ["λεγούσης", "γράψον", "βλέπεις"],
        "Rev.1.12": ["ἐκεῖ", "ἐπέστρεψα", "βλέπειν", "φωνὴν", "ἐπιστρέψας", "εἶδον", "ἐλάλει"], "Rev.1.13": ["υἱῷ"],
        "Rev.1.17": ["ὅτε", "εἶδον", "ἔπεσα", "ἔθηκεν", "λέγων", "φοβοῦ", "ἐγώ", "εἰμι"], "Rev.1.18": ["ἀμήν", "ἔχω", "ἐγενόμην", "εἰμὶ"],
        "Rev.1.19": ["Γράψον", "εἶδες"], "Rev.1.20": ["μυστήριον", "ὧν", "εἰσίν"]}
keys = set()
for wid, w in words.items():
    if w["witness"] != "rp": continue
    tk = re.sub(r"[,.·;]", "", w["token"])
    isverb_desc = w["ref"] in ("Rev.1.13", "Rev.1.14", "Rev.1.15", "Rev.1.16") and w["parse_code"]["value"].startswith("V-")
    if tk in WANT.get(w["ref"], []) or isverb_desc:
        P("RP ", line(w))
        tw = w.get("twin", {}).get("value")
        if tw and tw in words: P("   TW", line(words[tw]))
        else: P("   TW none", json.dumps(w.get("twin"), ensure_ascii=False)[:200])
        for k in w.get("lexeme_keys", []): keys.add(k)
# sbl-only tokens of interest
for wid, w in words.items():
    if w["witness"] == "sbl" and ((w["ref"] == "Rev.1.5" and sk(w["token"]).strip() in ("λυσαντι", "εκ")) or (w["ref"] == "Rev.1.13" and sk(w["token"]).strip() == "υιον") or (w["ref"] == "Rev.1.20" and sk(w["token"]).strip() == "ουσ")):
        P("SBL", line(w), "twin", json.dumps(w.get("twin"), ensure_ascii=False)[:160])
# parse disagreement scan
def norm(d):
    out = {}
    for k in ("case", "gender", "number", "person", "mood"):
        v = d.get(k)
        if v is None: continue
        v = str(v).lower()
        v = {"first": "1st", "second": "2nd", "third": "3rd"}.get(v, v)
        out[k] = v
    return out
npairs = 0; dis = []; valsets = {}
for wid, w in words.items():
    if w["witness"] != "rp": continue
    tw = w.get("twin", {}).get("value")
    if not tw or tw not in words: continue
    t = words[tw]; npairs += 1
    if sk(w["token"]).strip() != sk(t["token"]).strip(): continue
    a = norm(w["parse_decoded"].get("value") or {}); b = norm(t["parse_decoded"].get("value") or {})
    for k in a:
        valsets.setdefault(k, set()).add(a[k])
    for k in b:
        valsets.setdefault("sbl_" + k, set()).add(b[k])
    d = [k for k in ("case", "gender", "number", "person", "mood") if k in a and k in b and a[k] != b[k]]
    d2 = [k for k in ("case", "gender", "number", "person", "mood") if (k in a) != (k in b)]
    if d or d2: dis.append((wid, tw, w["token"], w["parse_code"]["value"], t["parse_code"]["value"], d, d2, w["parse_code"].get("alternative") or w.get("parse_alt")))
P("twin pairs", npairs, "disagreements(case/gender/number/person/mood)", len(dis))
for k, v in sorted(valsets.items()): P("  VALS", k, sorted(v))
for d in dis: P("  DIS", d)
P("word-row extra keys in parse_code:", sorted({k for w in words.values() for k in w["parse_code"].keys()}), "parse_decoded keys:", sorted({k for w in words.values() for k in w["parse_decoded"].keys()}))
cont = [(w["id"], w["token"], w["contested_keys"]) for w in words.values() if w.get("contested_keys")]
P("contested tokens", cont)
unres = [(w["id"], w["token"]) for w in words.values() if w["strongs"].get("tier") == "UNRESOLVED"]
P("UNRESOLVED strongs tokens", unres)
# lexicon
def short(x, n=260):
    s = json.dumps(x, ensure_ascii=False)
    return s if len(s) <= n else s[:n] + "..."
L = lemmas.get("G1063")
if L:
    for lx in ("tbesg", "abbott_smith", "lsj"):
        es = L["lexicon"][lx]
        if es: P("SHAPE", lx, {k: short(v, 140) for k, v in es[0].items()})
for k in sorted(keys | {"G3089", "G5207"}):
    L = lemmas.get(k)
    if not L: P("LEM", k, "NOT IN EXTRACT"); continue
    tb = L["lexicon"]["tbesg"]
    for e in tb[:2]:
        P("LEM", k, "headwords", short(L["headwords"].get("value"), 80), "TBESG", {kk: short(vv, 170) for kk, vv in e.items() if kk in ("gloss", "tier", "src", "key", "lemma", "definition", "strong", "dstrong", "morph", "brief")})
    ab = L["lexicon"]["abbott_smith"]
    P("    AS entries", [(e.get("key"), e.get("tier")) for e in ab])
inv = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
P("ALPHA_OMEGA_PAIRS", short(inv["citation_sweep_constants"]["ALPHA_OMEGA_PAIRS"], 300))
for n, ln in enumerate(open(SP + r"\Rev\book_strategy_Rev.md", encoding="utf-8"), 1):
    if ln.startswith("## "): P("SEC", n, ln.strip()[:80])
open(OUT + r"\s4_out.txt", "w", encoding="utf-8", newline="\n").write("\n".join(o) + "\n")
print("wrote", len("\n".join(o)))
