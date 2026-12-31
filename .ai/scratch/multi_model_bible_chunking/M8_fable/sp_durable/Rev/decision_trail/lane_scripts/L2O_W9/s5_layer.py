"""L2O W9: verse edges, strategy facts, layer re-check. Prints a summary; writes work/s5_out.json."""
import json, re, unicodedata
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W9\work"
def tsv(n):
    d = {}
    for line in open(SP + "\\Rev\\" + n, encoding="utf-8").read().split("\n"):
        if line:
            k, t = line.split("\t", 1); d[k] = t
    return d
rp = tsv("Rev_rp.txt"); sbl = tsv("Rev_sbl.txt")
def strip(s): return re.sub(r"[^\w\u0300-\u036f]+", "", s)
def tail(s): return s.rstrip(" .,;·")
# 1 verse edges
ends = [("19.10", "τὸ πνεῦμα τῆς προφητείας"), ("19.16", "Βασιλεὺς βασιλέων καὶ κύριος κυρίων"), ("19.21", "ἐκ τῶν σαρκῶν αὐτῶν"),
        ("20.3", "μικρὸν χρόνον"), ("20.6", "χίλια ἔτη"), ("20.10", "εἰς τοὺς αἰῶνας τῶν αἰώνων"), ("20.14", "ἡ λίμνη τοῦ πυρός"),
        ("20.15", "εἰς τὴν λίμνην τοῦ πυρός"), ("21.4", "ὅτι τὰ πρῶτα ἀπῆλθον"), ("21.8", "ὅ ἐστιν ὁ θάνατος ὁ δεύτερος")]
starts = [("19.11", "Καὶ εἶδον"), ("19.17", "Καὶ εἶδον"), ("19.19", "Καὶ εἶδον"), ("20.1", "Καὶ εἶδον"), ("20.2", "Καὶ ἐκράτησεν"),
          ("20.4", "Καὶ εἶδον"), ("20.7", "Καὶ ὅταν"), ("20.9", "Καὶ ἀνέβησαν"), ("20.10", "Καὶ ὁ διάβολος"), ("20.11", "Καὶ εἶδον"),
          ("20.12", "Καὶ εἶδον"), ("21.1", "Καὶ εἶδον"), ("21.2", "Καὶ τὴν πόλιν"), ("21.3", "Καὶ ἤκουσα"), ("21.5", "Καὶ εἶπεν"),
          ("21.7", "Ὁ νικῶν"), ("21.9", "Καὶ ἦλθεν")]
edge = {"ends": [], "starts": []}
for v, q in ends:
    t = tail(rp["Rev." + v]); edge["ends"].append([v, q, t.endswith(q), t[-60:]])
for v, q in starts:
    edge["starts"].append([v, q, rp["Rev." + v].startswith(q)])
for e in edge["ends"]: print("END", e[0], e[2], "" if e[2] else e[3])
print("STARTS all ok:", all(s[2] for s in edge["starts"]), [s for s in edge["starts"] if not s[2]])
print("RP 19.15:", rp["Rev.19.15"]); print("SBL 19.15:", sbl["Rev.19.15"])
# 2 strategy facts
st = open(SP + r"\Rev\book_strategy_Rev.md", encoding="utf-8").read()
for pat in ("20:12", "one-verse", "one verse"):
    for m in re.finditer(re.escape(pat), st):
        a = st.rfind("\n", 0, m.start()); s0 = max(a, st.rfind(". ", 0, m.start()))
        e0 = st.find(". ", m.end()); print("STRAT", pat, "|", st[s0 + 1: e0 + 1][:260].replace("\n", " "))
plan = json.load(open(SP + r"\Rev\strategy_plan_Rev.json", encoding="utf-8"))
def find(o, key, path=""):
    if isinstance(o, dict):
        for kk, vv in o.items():
            if key in kk: yield path + "/" + kk, vv
            yield from find(vv, key, path + "/" + kk)
    elif isinstance(o, list):
        for i, vv in enumerate(o): yield from find(vv, key, path + "/%d" % i)
for p, v in find(plan, "cal_no_onset"):
    s = json.dumps(v, ensure_ascii=False); print("PLAN", p, "len", len(s), "has21.5:", ("21.5" in s or "21:5" in s or "[21, 5]" in s), s[:300])
# 3 layer
words = {}; lemmas = {}
with open(SP + r"\Rev\review\extracts\W9_word_study.v1.jsonl", encoding="utf-8") as f:
    f.readline()
    for line in f:
        r = json.loads(line)
        if "id" in r and "ref" in r: words[r["id"]] = r
        else: lemmas[r["key"]] = r
def tok(v, form, wit="rp"):
    hits = [w for w in words.values() if w["ref"] == "Rev." + v and w["witness"] == wit and strip(w["token"]) == strip(form)]
    return hits
def desc(w):
    pc = w.get("parse_code", {}); pdx = w.get("parse_decoded", {})
    alt = w.get("parse_code_alt") or w.get("alt_parse")
    return {"id": w["id"], "code": pc.get("value"), "code_tier": pc.get("tier"), "code_src": pc.get("src"),
            "dec": pdx.get("summary") or json.dumps(pdx.get("value"), ensure_ascii=False), "dec_tier": pdx.get("tier"), "dec_src": pdx.get("src"),
            "lemma": (w.get("lemma") or {}).get("value"), "lemma_tier": (w.get("lemma") or {}).get("tier"), "lemma_src": (w.get("lemma") or {}).get("src"),
            "keys": w.get("lexeme_keys"), "alt": alt, "other": [k for k in w if k not in ("id","ref","witness","index","token","aligned","edition_word","strongs","parse_code","parse_decoded","lemma","lexeme_keys","twin")]}
parse_claims = [("19.11", "κρίνει"), ("19.11", "πολεμεῖ"), ("19.11", "εἶδον"), ("19.15", "ποιμανεῖ"), ("19.15", "πατεῖ"),
                ("20.4", "ἔζησαν"), ("20.4", "ἐβασίλευσαν"), ("20.7", "λυθήσεται"), ("20.8", "ἐξελεύσεται"), ("20.9", "ἀνέβησαν"),
                ("20.13", "ἐκρίθησαν"), ("20.13", "ἕκαστος"), ("20.13", "αὐτῶν"), ("21.3", "λεγούσης"), ("21.5", "ποιῶ"), ("21.5", "λέγει"),
                ("21.5", "εἶπεν"), ("21.6", "Γέγονα"), ("21.6", "δώσω"), ("21.6", "εἶπέν"), ("21.7", "κληρονομήσει"), ("21.7", "ἔσομαι"), ("21.2", "εἶδον")]
out = {"edge": edge, "parse": [], "stems": [], "rider_verbs": []}
for v, form in parse_claims:
    for w in tok(v, form):
        d = desc(w); tw = words.get((w.get("twin") or {}).get("value", ""))
        d["twin"] = desc(tw) if tw else None
        out["parse"].append([v, form, d])
        print("PARSE", v, form, d["id"], d["code"], "|", d["dec"], "|| twin", (d["twin"] or {}).get("id"), (d["twin"] or {}).get("code"), "|", (d["twin"] or {}).get("dec"), "| other", d["other"])
# all verbs in 19:11-19:16 RP
for w in words.values():
    if w["witness"] == "rp" and w["ref"] in ["Rev.19.%d" % i for i in range(11, 17)] and str((w.get("parse_code") or {}).get("value", "")).startswith("V-"):
        out["rider_verbs"].append([w["ref"], w["token"], w["parse_code"]["value"], w["id"]])
print("VERBS 19:11-16:", [(x[0][4:], x[1], x[2]) for x in out["rider_verbs"]])
anchors = {"name": ("19.13", "ὄνομα"), "call": ("19.11", "καλούμενος"), "seated": ("19.11", "καθήμενος"), "mouth": ("19.15", "στόματος"),
           "gather": ("19.17", "συνάχθητε"), "flesh": ("19.18", "σάρκας"), "bird": ("19.17", "ὀρνέοις"), "false_prophet": ("19.20", "ψευδοπροφήτης"),
           "beast": ("19.19", "θηρίον"), "dragon": ("20.2", "δράκοντα"), "devil": ("20.2", "διάβολος"), "satan": ("20.2", "Σατανᾶς"),
           "thousand": ("20.2", "χίλια"), "judge": ("20.12", "ἐκρίθησαν"), "lake": ("19.20", "λίμνην"), "new": ("21.1", "καινὸν"), "passed": ("21.1", "ἀπῆλθον")}
for name, (v, form) in anchors.items():
    h = tok(v, form)
    if not h: print("STEM", name, "anchor not found"); continue
    keys = h[0]["lexeme_keys"]
    vs = sorted({w["ref"][4:] for w in words.values() if w["witness"] == "rp" and set(w.get("lexeme_keys") or []) & set(keys)}, key=lambda s: tuple(map(int, s.split("."))))
    lem = {kk: (lemmas.get(kk) or {}).get("book_occurrences", {}).get("rp", {}).get("refs") for kk in keys}
    lt = {kk: ((lemmas.get(kk) or {}).get("kind")) for kk in keys}
    out["stems"].append([name, v, form, h[0]["id"], keys, vs])
    print("STEM", name, h[0]["id"], keys, "part verses:", vs)
json.dump(out, open(W + r"\s5_out.json", "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
