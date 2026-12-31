import json, sys, importlib.util, re, unicodedata, collections
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W4\work"
spec = importlib.util.spec_from_file_location("rev_lib", SP + r"\Rev\tools\rev_lib.py")
rl = importlib.util.module_from_spec(spec); sys.modules["rev_lib"] = rl; spec.loader.exec_module(rl)
import greek_lib
sk = greek_lib.skeleton
W = rl.load_witnesses()
P = print
words = {}; byref = collections.defaultdict(list); lem = {}
with open(SP + r"\Rev\review\extracts\W4_word_study.v1.jsonl", encoding="utf-8") as f:
    f.readline()
    for line in f:
        o = json.loads(line)
        if "token" in o:
            words[o["id"]] = o; byref[(o["witness"], o["ref"])].append(o)
        else:
            lem[o["key"]] = o
P("words", len(words), "lemmas", len(lem))

def trunc(o, n=700):
    s = json.dumps(o, ensure_ascii=False)
    return s if len(s) <= n else s[:n] + "...<%d>" % len(s)

P("\n## 1 lexicon structure")
for key in ("G4735",):
    L = lem.get(key)
    if not L: P(key, "absent"); continue
    for part, v in L["lexicon"].items():
        P(key, part, "n=%d" % len(v))
        for e in v[:2]:
            P("   keys:", list(e.keys()) if isinstance(e, dict) else type(e))
            P("   ", trunc(e, 900))
    P(key, "hebrew:", trunc(L["hebrew"], 200), "see_also:", trunc(L["see_also"], 300))

P("\n## 2 decoded census")
for wit in ("rp", "sbl"):
    c = collections.defaultdict(collections.Counter); extra = collections.Counter()
    for o in words.values():
        if o["witness"] != wit: continue
        v = o["parse_decoded"].get("value") or {}
        for k, x in v.items(): c[k][json.dumps(x, ensure_ascii=False)] += 1
        for k in o["parse_code"]:
            if k not in ("value", "tier", "src"): extra["parse_code." + k] += 1
        for k in o["parse_decoded"]:
            if k not in ("value", "tier", "src", "key", "summary", "line"): extra["parse_decoded." + k] += 1
        if o["parse_decoded"].get("tier") != "REPORTED": extra["decoded_tier_" + str(o["parse_decoded"].get("tier"))] += 1
        if o["strongs"].get("tier") != "REPORTED": extra["strongs_tier_" + str(o["strongs"].get("tier"))] += 1
    P(wit, "extra:", dict(extra))
    for k, cnt in c.items(): P("  ", wit, k, dict(cnt.most_common(14)))

def cgn(o):
    v = o["parse_decoded"].get("value") or {}
    return tuple(str(v.get(k, "")).lower() for k in ("case", "gender", "number", "person"))
P("\n## 4 twin parse disagreements (identical form, case/gender/number/person)")
n = 0
for o in words.values():
    if o["witness"] != "rp": continue
    t = (o.get("twin") or {}).get("value")
    if not t or t not in words: continue
    s = words[t]
    if unicodedata.normalize("NFC", o["token"]).casefold() != unicodedata.normalize("NFC", s["token"]).casefold(): continue
    a, b = cgn(o), cgn(s)
    if a != b:
        n += 1
        P("  ", o["id"], o["token"], o["parse_code"]["value"], a, "|", s["id"], s["token"], s["parse_code"]["value"], b)
P("   count", n)

P("\n## 3 token lookups")
LOOK = [("6.1", "ἤνοιξεν ἀρνίον μίαν Ἔρχου ἴδε"), ("6.2", "ἐδόθη στέφανος ἐξῆλθεν ἰδού"), ("6.3", "δευτέραν Ἔρχου"), ("6.4", "πυρός πυρρός ἐδόθη μάχαιρα μεγάλη"),
        ("6.5", "τρίτην ζυγὸν"), ("6.6", "φωνὴν ἀδικήσῃς"), ("6.7", "τετάρτην"), ("6.8", "ἐδόθη αὐτῷ αὐτοῖς ἐξουσία τέταρτον Θάνατος ᾍδης"),
        ("6.9", "πέμπτην εἶδον θυσιαστηρίου ψυχὰς"), ("6.10", "ἔκραξαν πότε"), ("6.11", "ἐρρέθη ἀναπαύσωνται ἀναπαύσονται χρόνον"),
        ("6.12", "ἕκτην σεισμὸς"), ("6.14", "ἐκινήθησαν αὐτῶν"), ("6.15", "βασιλεῖς"), ("6.16", "λέγουσιν"), ("6.17", "τίς"),
        ("7.1", "ἀγγέλους"), ("7.2", "ἀγγέλοις"), ("7.3", "σφραγίσωμεν ἀδικήσητε"), ("7.4", "ἤκουσα ἀριθμὸν"), ("7.5", "ἐσφραγισμέναι ἐσφραγισμένοι"), ("7.8", "ἐσφραγισμέναι ἐσφραγισμένοι"),
        ("7.9", "ὄχλος ἑστῶτας ἑστῶτες στολὰς"), ("7.10", "κράζουσιν κράζουσι"), ("7.11", "ἄγγελοι εἱστήκεισαν προσεκύνησαν"), ("7.12", "αἰῶνας"),
        ("7.13", "ἀπεκρίθη εἷς πρεσβυτέρων μοι"), ("7.14", "εἶπον εἴρηκα εἶπέν"), ("7.16", "πεινάσουσιν"), ("7.17", "ποιμαίνει ποιμανεῖ ἐξαλείψει θεὸς"),
        ("8.1", "ἤνοιξεν ἑβδόμην ἐγένετο σιγὴ ἡμιώριον"), ("8.2", "ἐδόθησαν σάλπιγγες ἀγγέλους"), ("8.3", "ἦλθεν ἐστάθη θυσιαστηρίου"), ("8.5", "ἔβαλεν λιβανωτόν")]
def short(o):
    d = o["parse_decoded"]
    st = o["strongs"]
    return "%s %s pc=%s[%s/%s] dec=%s[%s/%s] lemma=%s[%s/%s] strongs=%s[%s] lk=%s ck=%s twin=%s" % (
        o["id"], o["token"], o["parse_code"]["value"], o["parse_code"]["tier"], o["parse_code"]["src"],
        d.get("summary") or json.dumps(d.get("value"), ensure_ascii=False), d.get("tier"), d.get("src"),
        o["lemma"].get("value"), o["lemma"].get("tier"), o["lemma"].get("src"), st.get("value"), st.get("tier"), o.get("lexeme_keys"), o.get("contested_keys"), (o.get("twin") or {}).get("value"))
for ref, forms in LOOK:
    want = set(sk(x).strip() for x in forms.split())
    for wit in ("rp", "sbl"):
        for o in byref[(wit, "Rev." + ref)]:
            if sk(o["token"]).strip() in want: P("  ", short(o))

P("\n## 5 strategy lines")
strat = open(SP + r"\Rev\book_strategy_Rev.md", encoding="utf-8").read().splitlines()
pat = re.compile(r"AUDITION|KAI_EDOTHE|tribe|one-verse|texture|7:17/8:1|8:5/8:6|8:1/8:2|between (its )?members|per septet|one row per|by default|limit \(a\)|\(a\) ")
n = 0
for i, l in enumerate(strat, 1):
    if pat.search(l) and not (131 < 0):
        n += 1
        if n <= 40: P("  L%d: %s" % (i, l[:520]))
P("   matched", n, "of", len(strat))
plan = json.load(open(SP + r"\Rev\strategy_plan_Rev.json", encoding="utf-8"))
cal = plan["cal_no_onset"]
P("\n## 6 plan cal_no_onset keys", {k: (type(v).__name__, len(v) if hasattr(v, "__len__") else v) for k, v in cal.items()})
for k, v in cal.items():
    if isinstance(v, list): P("   ", k, [x for x in v if re.search(r"(6|7|8)[.:]\d+", str(x))][:40])
    elif isinstance(v, str): P("   ", k, v[:400])
for x in plan["for_fable_end_review"]:
    s = json.dumps(x, ensure_ascii=False)
    if re.search(r"\b(6|7|8):\d", s): P("   FER:", s[:420])
dv = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
P("\n## 7 device formulae septet_seal")
fm = dv["formulae"]
def showf(name, e):
    P("   ", name, trunc({k: v for k, v in e.items() if k in ("pattern", "family", "rp_count", "sbl_count", "rp_verses", "sbl_verses", "witness_disagreements", "role", "note")}, 600))
for name, e in fm.items():
    if isinstance(e, dict) and ("seal" in str(e.get("family", "")).lower() or name.startswith("SEAL")):
        showf(name, e)
if not any(isinstance(e, dict) for e in fm.values()): P("   formulae shape:", trunc(fm, 600))
