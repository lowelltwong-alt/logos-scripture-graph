# Byte tests for the WBN8 ruling. Reads pinned files by exact path; prints a compact summary only.
import json, io, re, unicodedata, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBN8\work"
out = {}

def load(n):
    d = {}; order = []
    for line in io.open(SP + "\\Rev\\" + n, encoding="utf-8").read().split("\n"):
        if "\t" in line:
            r, t = line.split("\t", 1); d[r] = t; order.append(r)
    return d, order
RP, RPO = load("Rev_rp.txt"); SBL, SBLO = load("Rev_sbl.txt")

def strip(s):
    s = "".join(c for c in s if not (0x2E00 <= ord(c) <= 0x2E0F))
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if not unicodedata.combining(c)).casefold().replace("ς", "σ")
    return s
def words(s):
    return re.findall(r"[^\W\d_]+", strip(s))
def key(r):
    _, c, v = r.split("."); return (int(c), int(v))
def inr(r, a, b):
    return a <= key(r) <= b
def short(refs):
    return " ".join(r[4:].replace(".", ":") for r in refs)
def stem_verses(D, O, stem, a=(1, 1), b=(22, 21)):
    return short([r for r in O if inr(r, a, b) and stem in strip(D[r])])
def word_verses(D, O, w, a=(1, 1), b=(22, 21)):
    res = []
    for r in O:
        if inr(r, a, b):
            n = words(D[r]).count(w)
            if n: res.append(r[4:].replace(".", ":") + ("x%d" % n if n > 1 else ""))
    return " ".join(res)
def phrase_verses(D, O, ph, a=(1, 1), b=(22, 21)):
    res = []
    for r in O:
        if inr(r, a, b):
            n = (" " + " ".join(words(D[r])) + " ").count(" " + ph + " ")
            if n: res.append(r[4:].replace(".", ":") + ("x%d" % n if n > 1 else ""))
    return " ".join(res)
P = print
A, B = (17, 1), (19, 10)
P("01 porn stem RP 17:1-19:10:", stem_verses(RP, RPO, "πορν", A, B))
P("02 eides RP book:", word_verses(RP, RPO, "ειδεσ"))
P("03 kai legei moi RP:", phrase_verses(RP, RPO, "και λεγει μοι"), "| SBL:", phrase_verses(SBL, SBLO, "και λεγει μοι"))
P("   head of 17:15 RP:", words(RP["Rev.17.15"])[:3] == ["και", "λεγει", "μοι"], "SBL:", words(SBL["Rev.17.15"])[:3] == ["και", "λεγει", "μοι"])
P("04 horn stem RP ch17:", stem_verses(RP, RPO, "κερατ", (17, 1), (17, 18)))
pm = json.load(io.open(SP + r"\Rev\pmarks_Rev.json", encoding="utf-8"))
R2 = (19, 11)
P("05 RP starts 17:1-19:11:", short([r for r in pm["rp_paragraph_starts"] if inr(r, A, R2)]), "| midverse:", short([r for r in pm["rp_paragraph_midverse"] if inr(r, A, R2)]) or "none")
P("   WEB start at 18:4:", "Rev.18.4" in pm["web_paragraph_starts"], "| WEB start at 17:9:", "Rev.17.9" in pm["web_paragraph_starts"])
P("   SBL sign verses 17:1-19:10:", short(sorted([r for r in pm["sbl_variant_sites"] if inr(r, A, B)], key=key)))
P("   RP/SBL difference verses 17:1-19:10:", short(sorted([r for r in pm["rp_sbl_differences"] if inr(r, A, B)], key=key)))
P("06 epesen 18:2 RP x%d SBL x%d" % (words(RP["Rev.18.2"]).count("επεσεν"), words(SBL["Rev.18.2"]).count("επεσεν")))
P("08 mia ora RP book:", phrase_verses(RP, RPO, "μια ωρα"), "| SBL:", phrase_verses(SBL, SBLO, "μια ωρα"))
P("09 apo makrothen RP ch18:", phrase_verses(RP, RPO, "απο μακροθεν", (18, 1), (18, 24)))
w14 = words(RP["Rev.18.14"]); P("10 18:14 RP sou x%d soi x%d se x%d" % (w14.count("σου"), w14.count("σοι"), w14.count("σε")))
t17 = RP["Rev.18.17"].split(" ")
fs = [i for i, t in enumerate(t17) if t.endswith(".")]
P("11 18:17 RP tokens %d; full stops after token idx %s; 'kai pas kybernetes' starts at word %s; first 3 words stripped: %s; last token ends with comma: %s" % (len(t17), fs, " ".join(words(RP["Rev.18.17"])).split(" ").index("κυβερνητησ") - 2, words(RP["Rev.18.17"])[:3], t17[-1].endswith(",")))
P("   SBL 18:17 full stop/raised dot after token idx:", [i for i, t in enumerate(SBL["Rev.18.17"].split(" ")) if t[-1] in ".·"])
P("12 ekrinen RP:", word_verses(RP, RPO, "εκρινεν"), "| SBL:", word_verses(SBL, SBLO, "εκρινεν"), "| krinas RP:", word_verses(RP, RPO, "κρινασ"))
P("13 en soi eti RP:", phrase_verses(RP, RPO, "εν σοι ετι"), "| ou me RP 18:21-23:", phrase_verses(RP, RPO, "ου μη", (18, 21), (18, 23)))
P("14 hemon 19:1-19:8 RP:", word_verses(RP, RPO, "ημων", (19, 1), (19, 8)), "| SBL:", word_verses(SBL, SBLO, "ημων", (19, 1), (19, 8)))
P("15 pantokrator 19:6 RP:", "παντοκρατωρ" in words(RP["Rev.19.6"]), "SBL:", "παντοκρατωρ" in words(SBL["Rev.19.6"]))
P("16 grapson RP:", word_verses(RP, RPO, "γραψον"), "| SBL:", word_verses(SBL, SBLO, "γραψον"))
P("   ora me RP:", phrase_verses(RP, RPO, "ορα μη"), "| syndoulos sou RP:", phrase_verses(RP, RPO, "συνδουλοσ σου"), "| angel stem RP 17:1-19:10:", stem_verses(RP, RPO, "αγγελ", A, B), "| at 22:8:", "αγγελ" in strip(RP["Rev.22.8"]), "| SBL 19:1-19:10:", stem_verses(SBL, SBLO, "αγγελ", (19, 1), (19, 10)) or "none")
P("   19:10 RP has 'iesou' x%d ; 'theo proskyneson': %s" % (words(RP["Rev.19.10"]).count("ιησου"), " τω θεω προσκυνησον " in " " + " ".join(words(RP["Rev.19.10"])) + " "))
P("   legei moi in 19:9 x%d, 19:10 x%d (RP)" % (" ".join(words(RP["Rev.19.9"])).count("λεγει μοι"), " ".join(words(RP["Rev.19.10"])).count("λεγει μοι")))
P("   seeing verb eidon RP 18:2-18:24:", word_verses(RP, RPO, "ειδον", (18, 2), (18, 24)) or "none", "| ekousa RP 18:1-19:10:", word_verses(RP, RPO, "ηκουσα", (18, 1), (19, 10)))
P("   17:10 RP first 4:", words(RP["Rev.17.10"])[:4], "| SBL 17:9 last 4:", words(SBL["Rev.17.9"])[-4:], "| SBL 17:10 first 3:", words(SBL["Rev.17.10"])[:3], "| RP 17:10 has 'epesan':", "επεσαν" in words(RP["Rev.17.10"]), "'epeson':", "επεσον" in words(RP["Rev.17.10"]))
P("   17:17 RP telesthosin:", "τελεσθωσιν" in words(RP["Rev.17.17"]), "SBL telesthesontai:", "τελεσθησονται" in words(SBL["Rev.17.17"]))
P("   18:4 RP exelthe:", "εξελθε" in words(RP["Rev.18.4"]), "SBL exelthate:", "εξελθατε" in words(SBL["Rev.18.4"]))
P("   18:24 RP haimata:", "αιματα" in words(RP["Rev.18.24"]), "SBL haima:", "αιμα" in words(SBL["Rev.18.24"]))
P("   19:3 RP eireken:", "ειρηκεν" in words(RP["Rev.19.3"]), "SBL eirekan:", "ειρηκαν" in words(SBL["Rev.19.3"]), "| 19:8 RP first 3:", words(RP["Rev.19.8"])[:3])
# extract parses
ex = {}; lem = {}
with io.open(SP + r"\Rev\review\extracts\W8_word_study.v1.jsonl", encoding="utf-8") as f:
    f.readline()
    for line in f:
        r = json.loads(line)
        if "id" in r: ex[r["id"]] = r
        elif r.get("key") == "G2919": lem = r
def pc(i):
    r = ex.get(i)
    if not r: return i + "=ABSENT"
    return "%s=%s[%s]" % (i.split("Rev.")[1], r["parse_code"]["value"], r["parse_code"]["tier"])
def verbs(w, ref):
    ids = sorted([i for i in ex if i.startswith("%s:%s:" % (w, ref))], key=lambda x: int(x.rsplit(":", 1)[1]))
    return " ".join(pc(i) for i in ids if str(ex[i]["parse_code"]["value"]).startswith("V"))
P("07 verbs rp 18:4:", verbs("rp", "Rev.18.4")); P("   verbs sbl 18:4:", verbs("sbl", "Rev.18.4"))
P("   verbs rp 18:6:", verbs("rp", "Rev.18.6")); P("   verbs rp 18:7:", verbs("rp", "Rev.18.7"))
P("   verbs rp 18:8:", verbs("rp", "Rev.18.8"), "| rows in 18:8:", len([i for i in ex if i.startswith("rp:Rev.18.8:")]), "| any 2nd-person code in 18:8:", any(re.search(r"-2[SP]|2[SP]$", str(ex[i]["parse_code"]["value"])) for i in ex if i.startswith("rp:Rev.18.8:")))
P("   verbs rp 18:9:", verbs("rp", "Rev.18.9")); P("   verbs rp 18:11:", verbs("rp", "Rev.18.11"), "| sbl 18:11:", verbs("sbl", "Rev.18.11"))
P("   ", pc("rp:Rev.18.15:9"), pc("rp:Rev.18.17:25"))
P("   verbs rp 18:21:", verbs("rp", "Rev.18.21")); P("   verbs rp 18:22:", verbs("rp", "Rev.18.22")); P("   verbs rp 18:23:", verbs("rp", "Rev.18.23")); P("   verbs sbl 18:23:", verbs("sbl", "Rev.18.23"))
P("   19:3:", pc("rp:Rev.19.3:1"), pc("sbl:Rev.19.3:1"), pc("rp:Rev.19.3:2"), pc("sbl:Rev.19.3:2"), "| rp 19.3:1 twin:", json.dumps(ex["rp:Rev.19.3:1"].get("twin"), ensure_ascii=True)[:120], "| same bytes:", ex["rp:Rev.19.3:1"]["token"].strip(",.;·") == ex["sbl:Rev.19.3:1"]["token"].strip(",.;·"))
P("   verbs rp 19:7:", verbs("rp", "Rev.19.7"), "|", pc("rp:Rev.19.8:1"), pc("rp:Rev.19.10:15"), pc("rp:Rev.19.6:23"), "twin of 19.6:23:", json.dumps(ex["rp:Rev.19.6:23"].get("twin"))[:80])
P("   18:14 pronouns rp:", " ".join(pc(i) for i in sorted([i for i in ex if i.startswith("rp:Rev.18.14:")], key=lambda x: int(x.rsplit(":", 1)[1])) if str(ex[i]["parse_code"]["value"]).startswith("P-2")))
if lem: P("   G2919 book_occurrences rp:", lem["book_occurrences"]["rp"]["count"], short(lem["book_occurrences"]["rp"]["refs"]), "tier", lem["book_occurrences"]["tier"])
# WEB
web = io.open(SP + r"\Rev\Rev_web_clean.txt", encoding="utf-8").read()
nonempty = [l for l in web.split("\n") if l.strip()]
P("17 WEB first non-empty lines:", [l[:50] for l in nonempty[:3]])
inv = json.load(io.open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
P("   web_format:", json.dumps(inv["web_format"], ensure_ascii=False)[:500])
for s in ("Fallen, fallen is Babylon the great", "A second said", "Come out of her, my people", "weep and mourn", "He said to me"):
    P("   WEB count of %r: %d" % (s, web.count(s)))
# inventory pairs in range
csc = inv["citation_sweep_constants"]
for k, v in csc.items():
    if k.endswith("_PAIRS") and isinstance(v, list):
        hits = [json.dumps(x, ensure_ascii=False) for x in v if re.search(r"Rev\.(17|18)\.\d+|Rev\.19\.([1-9]|1[01])\b", json.dumps(x)) or (isinstance(x, list) and len(x) >= 2 and isinstance(x[0], int) and (x[0] in (17, 18) or (x[0] == 19 and x[1] <= 11)))]
        if hits: P("18", k, ":", " ".join(hits)[:300])
dep = json.load(io.open(SP + r"\Rev\rev_web_departures.v1.json", encoding="utf-8"))
P("19 departures count:", dep.get("count"), "| list:", json.dumps(dep.get("departure_list"), ensure_ascii=False)[:400])
P("   note:", str(dep.get("departure_list_note"))[:300])
strat = io.open(SP + r"\Rev\book_strategy_Rev.md", encoding="utf-8").read().split("\n")
for i, l in enumerate(strat):
    if "one-verse row" in l.lower() or re.match(r"^\| (vision_report|audition|dirge|hymn|throne_scene|interpretation|prophetic_act|proclamation) ", l) or "how far the voice of 18:4" in l or "four turns" in l:
        P("20 strat L%d: %s" % (i + 1, l[:420]))
