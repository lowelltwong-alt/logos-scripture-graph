import json, os, re, unicodedata
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
def rd(rel): return open(os.path.join(SP, rel), encoding="utf-8").read()
def strip(s): return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn").lower()
print("== A strategy")
lines = rd(r"Rev\book_strategy_Rev.md").split("\n")
for n in (93, 189, 229, 257, 282, 318):
    L = lines[n - 1]
    for m in re.finditer(r"19:19|20:6/20:7|20:7|21:5-21:8|21:2/21:3|one-verse|departure|19:21/20:1|20:10/20:11", L):
        a = max(0, m.start() - 220); b = min(len(L), m.end() + 260)
        print(n, "@%d" % m.start(), "...", L[a:b].replace("\n", " "), "...")
print("== B toolkit")
tl = rd(r"Rev\tools\TOOLKIT.md").split("\n")
for n in list(range(222, 233)) + [236]:
    print(n, tl[n - 1][:420])
print("== C bindings")
for rel, key in ((r"Rev\phase0_landed\T1B\t1_ruling_t1b.json", "writer_brief_rules"), (r"Rev\phase0_landed\T3B\t3_ruling_t3b.json", "writer_brief_bindings"), (r"Rev\phase0_landed\FXB\fx_ruling_fxb.json", "writer_brief_bindings")):
    v = json.loads(rd(rel))[key]
    items = v if isinstance(v, list) else list(v.items())
    print(rel, key, type(v).__name__, len(items))
    for it in items:
        s = it if isinstance(it, str) else json.dumps(it, ensure_ascii=False)
        if re.search(r"depart|disclosure|curly|WRA|speaker|quotation mark|verbatim|19:19|20:7|21:3|21:5", s):
            print("   -", s[:700])
print("== D departures")
dep = json.loads(rd(r"Rev\rev_web_departures.v1.json"))
print({k: (type(v).__name__, len(v) if hasattr(v, "__len__") else v) for k, v in dep.items()})
for e in dep.get("departure_list", []):
    s = json.dumps(e, ensure_ascii=False)
    if "Rev.20.13" in s or "Rev.21.7" in s: print("   ", s[:900])
for k, v in dep.items():
    if isinstance(v, str): print("  ", k, ":", v[:400])
print("== E witness")
def load(rel):
    d = {}
    for L in rd(rel).split("\n"):
        if "\t" in L:
            a, b = L.split("\t", 1); d[a] = b
    return d
RP = load(r"Rev\Rev_rp.txt"); SB = load(r"Rev\Rev_sbl.txt"); WEB = load(r"Rev\Rev_web_clean.txt")
for v in ("Rev.19.17", "Rev.19.19", "Rev.20.1", "Rev.21.3", "Rev.21.6"):
    print(v, "RP:", RP[v][:110]); print(v, "SB:", SB[v][:110])
for v in ("Rev.19.9", "Rev.22.6", "Rev.21.5"):
    print(v, "RP:", RP[v])
print("WEB keys sample:", list(WEB.keys())[:3], len(WEB))
wl = [L for L in rd(r"Rev\Rev_web_clean.txt").split("\n")]
print("WEB first line repr:", repr(wl[0][:80]))
for tag in ("21.3", "20.13", "21.7", "21:3", "20:13", "21:7"):
    for L in wl:
        if re.match(r"^\W*(Rev[. ])?%s\b" % re.escape(tag), L): print("WEB", tag, ":", L[:200])
print("== G stems (accent-stripped RP | SBL), 19:11-21:9")
order = [k for k in RP if (k.startswith("Rev.19.") and int(k.split(".")[2]) >= 11) or k.startswith("Rev.20.") or (k.startswith("Rev.21.") and int(k.split(".")[2]) <= 9)]
for stem in ("αγγελ", "αβυσσ", "συναγ|συνηγ|συναχθ", "ορνε", "σαρκ", "βασιλε", "λιμν", "θηρι", "ψευδοπροφητ", "διαβολ", "δρακ", "σαταν", "καθημεν", "απηλθ", "καιν", "χιλια", "θρον", "φων", "και ειδον", "ηκουσα", "οταν"):
    r1 = [k[4:] for k in order if re.search(stem, strip(RP[k]))]
    r2 = [k[4:] for k in order if k in SB and re.search(stem, strip(SB[k]))]
    print(stem, "RP", r1, "| SBL same" if r1 == r2 else "| SBL %s" % r2)
print("kai eidon at head RP:", [k[4:] for k in order if strip(RP[k]).startswith("και ειδον")])
print("== H pmarks")
pm = json.loads(rd(r"Rev\pmarks_Rev.json"))
for k, v in pm.items():
    s = json.dumps(v, ensure_ascii=False)
    hits = sorted(set(re.findall(r"Rev\.(?:19|20|21)\.\d+", s)), key=lambda x: (int(x.split(".")[1]), int(x.split(".")[2])))
    hits = [h for h in hits if (h.startswith("Rev.19.") and int(h.split(".")[2]) >= 9) or h.startswith("Rev.20.") or (h.startswith("Rev.21.") and int(h.split(".")[2]) <= 10)]
    print(k, type(v).__name__, len(v) if hasattr(v, "__len__") else v, [h[4:] for h in hits])
print("== I extract schema")
kinds = {}; shown = set()
with open(os.path.join(SP, r"Rev\review\extracts\W9_word_study.v1.jsonl"), encoding="utf-8") as f:
    for i, L in enumerate(f):
        r = json.loads(L)
        kd = r.get("kind") or r.get("row_type") or r.get("type") or ("header" if i == 0 else "?")
        kinds[kd] = kinds.get(kd, 0) + 1
        if kd not in shown:
            shown.add(kd)
            print(kd, "keys:", list(r.keys()))
            print("   ", json.dumps({k: v for k, v in r.items() if not isinstance(v, (list, dict))}, ensure_ascii=False)[:700])
print(kinds)
