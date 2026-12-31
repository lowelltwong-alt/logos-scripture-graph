import json, sys, re, os
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W8\work"
sys.path.insert(0, SP + r"\Rev\tools")
import rev_lib
W = rev_lib.load_witnesses()
RP, SBL, WEB = W["rp"], W["sbl"], W["web"]
sk = rev_lib.skeleton
rows = [json.loads(l) for l in open(OUT + r"\W8_rows.jsonl", encoding="utf-8").read().split("\n") if l.strip()]
pm = json.load(open(SP + r"\Rev\pmarks_Rev.json", encoding="utf-8"))
P = print

def k(s):
    m = re.search(r"(\d+)\.(\d+)$", s); return (int(m.group(1)), int(m.group(2)))
def order():
    o = []
    for c in range(1, 23):
        for v in range(1, rev_lib.LAST_VERSE[c] + 1): o.append((c, v))
    return o
ORD = order(); IDX = {x: i for i, x in enumerate(ORD)}
def span(r):
    a, b = r["span"].split("-"); a, b = k(a), k(b)
    return ORD[IDX[a]:IDX[b] + 1]

P("##### TEXT")
SEAMV = [(16,21),(17,1),(17,6),(17,7),(17,10),(17,12),(17,14),(17,15),(17,18),(18,1),(18,2),(18,3),(18,4),(18,7),(18,8),(18,9),(18,10),(18,11),(18,14),(18,16),(18,17),(18,19),(18,20),(18,21),(18,23),(18,24),(19,1),(19,3),(19,4),(19,5),(19,6),(19,8),(19,9),(19,10),(19,11)]
for cv in SEAMV:
    P("RP  %d:%d %s" % (cv[0], cv[1], RP[cv]))
    P("SBL %d:%d %s" % (cv[0], cv[1], SBL[cv]))
for cv in [(18,2),(18,4),(18,9),(18,11),(18,20),(19,3),(19,7),(19,8),(19,9)]:
    P("WEB %d:%d %s" % (cv[0], cv[1], WEB[cv]))

P("##### COLLATION")
GW = r"[\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e05\u2019\u02bc\u1fbd]"
RUN = re.compile(GW + r"+(?:[ ,.;\u00b7\u0387:]+" + GW + r"+)*")
TOK = re.compile(r"\((rp|sbl|web):Rev\.(\d+)\.(\d+)\)")
HEAD = re.compile(r"^(rp|sbl|web):Rev\.(\d+)\.(\d+)")
quotes = []  # (row, field, witness, cv, text)
nruns = 0; fails = []
def strings(r):
    for f, v in r.items():
        if isinstance(v, str): yield f, v, None
        elif isinstance(v, list):
            for i, x in enumerate(v):
                if isinstance(x, str): yield "%s[%d]" % (f, i), x, f
for r in rows:
    for f, s, lf in strings(r):
        for m in RUN.finditer(s):
            run = m.group(0)
            if not re.search(r"[\u0370-\u03ff\u1f00-\u1fff]", run): continue
            nruns += 1
            t = TOK.match(s, m.end() + 1) if s[m.end():m.end() + 1] == " " else None
            wit = cv = None
            if t: wit, cv = t.group(1), (int(t.group(2)), int(t.group(3)))
            else:
                h = HEAD.match(s)
                if h: wit, cv = h.group(1), (int(h.group(2)), int(h.group(3)))
            if wit is None:
                fails.append((r["decision_id"], f, run, "UNBOUND")); continue
            src = {"rp": RP, "sbl": SBL}.get(wit)
            if src is None or cv not in src or run not in src[cv]:
                where = [("rp" if d is RP else "sbl") + ":%d:%d" % x for d in (RP, SBL) for x in d if run in d[x]][:6]
                fails.append((r["decision_id"], f, run, "NOT IN %s %s; found in %s" % (wit, cv, where)))
            else:
                quotes.append((r["decision_id"], f, wit, cv, run))
P("greek runs", nruns, "bound+found", len(quotes), "fails", len(fails))
for x in fails: P("  FAIL", x)

P("##### C6")
DIFF = set(k(x) for x in pm["rp_sbl_differences"])
SITES = {k(x): v for x, v in pm["sbl_variant_sites"].items()}
def sbl_tokens(cv):
    toks = SBL[cv].split(" ")
    out = []; inspan = False
    for t in toks:
        opens = "\u2e02" in t; closes = "\u2e03" in t
        flag = inspan or opens or closes or ("\u2e00" in t) or ("\u2e01" in t)
        if opens: inspan = True
        if closes: inspan = False
        s = "".join(sk(t).split())
        if s: out.append((s, flag, t))
    return out
for (rid, f, wit, cv, run) in quotes:
    if wit != "rp" or cv not in DIFF: continue
    qw = sk(run).split(); st = sbl_tokens(cv); n = len(qw); hit = None
    for i in range(len(st) - n + 1):
        if [x[0] for x in st[i:i + n]] == qw: hit = i; break
    row = next(r for r in rows if r["decision_id"] == rid)
    disc = [q[4] for q in quotes if q[0] == rid and q[2] == "sbl" and q[3] == cv]
    if hit is None: status = "NOT CONTIGUOUS in SBL"
    elif any(x[1] for x in st[hit:hit + n]): status = "ON SIGN: " + " ".join(x[2] for x in st[hit:hit + n])
    else: status = "clear"
    if status != "clear":
        P("  %s %s %d:%d [%s] %s | sbl wording disclosed in row: %s" % (rid, f, cv[0], cv[1], run, status, disc))
P("(quotes at difference verses with status clear are not listed)")

P("##### MARKS")
RPS = set(k(x) for x in pm["rp_paragraph_starts"]); MID = pm["rp_paragraph_midverse"]
P("midverse in part:", [x for x in (MID if isinstance(MID, list) else list(MID)) if k(x)[0] in (17, 18, 19)])
for r in rows:
    sp = span(r); after = ORD[IDX[sp[-1]] + 1]
    P(r["decision_id"], r["span"], "rp_start first:", sp[0] in RPS, "interior:", [x for x in sp[1:] if x in RPS], "after(%d:%d):" % after, after in RPS,
      "| sbl sites:", ["%d:%d" % x for x in sp if x in SITES], "| diff not site:", ["%d:%d" % x for x in sp if x in DIFF and x not in SITES])

P("##### WEB")
for r in rows:
    for f, s, lf in strings(r):
        for m in re.finditer("\u201c([^\u201d]+)\u201d \\(web:Rev\\.(\\d+)\\.(\\d+)\\)", s):
            cv = (int(m.group(2)), int(m.group(3)))
            P(" ", r["decision_id"], f, repr(m.group(1)), cv, "found:", rev_lib.web_quote_found(m.group(1), [WEB[cv]]))
def qcount(a, b):
    res = []
    for cv in ORD[IDX[a]:IDX[b] + 1]:
        t = WEB[cv]; o, c = t.count("\u201c"), t.count("\u201d")
        if o or c: res.append("%d:%d o%d c%d" % (cv[0], cv[1], o, c))
    return res
P("WEB double quotes 18:1-19:10:", qcount((18, 1), (19, 10)))
P("WEB 19:7 tail:", repr(WEB[(19, 7)][-40:]), "| 18:20 tail:", repr(WEB[(18, 20)][-30:]), "| 18:4:", repr(WEB[(18, 4)][:70]))

P("##### MEASURE")
def verses_with(d, phrase, rng=None, word=True):
    q = sk(phrase); res = []
    for cv in ORD:
        if rng and cv not in rng: continue
        if cv not in d: continue
        s = " " + " ".join(sk(d[cv]).split()) + " "
        n = s.count((" " + q + " ") if word else q) if word else s.count(q)
        if word:
            n = len(re.findall("(?= " + re.escape(q) + " )", s))
        if n: res.append("%d:%d x%d" % (cv[0], cv[1], n))
    return res
CH17 = [x for x in ORD if x[0] == 17]; CH18 = [x for x in ORD if x[0] == 18]; C1718 = CH17 + CH18
R19 = ORD[IDX[(19, 1)]:IDX[(19, 10)] + 1]; R198 = ORD[IDX[(19, 1)]:IDX[(19, 8)] + 1]
P("stem porn ch17 rp:", verses_with(RP, "πορν", CH17, word=False))
P("eides book rp:", verses_with(RP, "ειδες"))
P("kai legei moi book rp:", verses_with(RP, "και λεγει μοι"), "sbl:", verses_with(SBL, "και λεγει μοι"))
P("epesen 18:2 rp:", verses_with(RP, "επεσεν", [(18, 2)]), "sbl:", verses_with(SBL, "επεσεν", [(18, 2)]))
P("mia wra ch18 rp:", verses_with(RP, "μια ωρα", CH18), "book:", verses_with(RP, "μια ωρα"))
P("2sg pron 18:14 rp: sou", verses_with(RP, "σου", [(18, 14)]), "soi", verses_with(RP, "σοι", [(18, 14)]), "se", verses_with(RP, "σε", [(18, 14)]), "su", verses_with(RP, "συ", [(18, 14)]))
P("ekrinen book rp:", verses_with(RP, "εκρινεν"), "sbl:", verses_with(SBL, "εκρινεν"), "stem krin book rp:", verses_with(RP, "κριν", word=False))
P("en soi eti rp:", verses_with(RP, "εν σοι ετι"), "ou mh ch18:", verses_with(RP, "ου μη", CH18))
P("hmwn 19:1-8 rp:", verses_with(RP, "ημων", R198), "sbl:", verses_with(SBL, "ημων", R198))
P("aggel 19:1-10 rp:", verses_with(RP, "αγγελ", R19, word=False), "sbl:", verses_with(SBL, "αγγελ", R19, word=False), "ch17-18 rp:", verses_with(RP, "αγγελ", C1718, word=False))
P("grapson book rp:", verses_with(RP, "γραψον"), "sbl:", verses_with(SBL, "γραψον"))
P("ora mh book rp:", verses_with(RP, "ορα μη"), "sundoulos sou:", verses_with(RP, "συνδουλος σου"), "aggel 22:8:", verses_with(RP, "αγγελ", [(22, 8)], word=False))
P("meta tauta eidon/hkousa rp:", verses_with(RP, "μετα ταυτα ειδον"), verses_with(RP, "μετα ταυτα ηκουσα"))

P("##### DEPARTURES")
dep = json.load(open(SP + r"\Rev\rev_web_departures.v1.json", encoding="utf-8"))
dl = dep["departure_list"]
P("count", dep.get("count"), "type", type(dl).__name__, "len", len(dl))
for x in (dl if isinstance(dl, list) else dl.items()):
    s = json.dumps(x, ensure_ascii=False)
    if re.search(r"Rev\.1[789]\.|\b1[789]:\d", s): P("  ", s[:500])
P("first entry:", json.dumps(dl[0] if isinstance(dl, list) else list(dl.items())[0], ensure_ascii=False)[:400])
P("note:", str(dep.get("departure_list_note"))[:500])

P("##### RULINGS")
for p, key in [(SP + r"\Rev\phase0_landed\T1B\t1_ruling_t1b.json", "writer_brief_rules"), (SP + r"\Rev\phase0_landed\T3B\t3_ruling_t3b.json", "writer_brief_bindings"), (SP + r"\Rev\phase0_landed\FXB\fx_ruling_fxb.json", "writer_brief_bindings")]:
    v = json.load(open(p, encoding="utf-8"))[key]
    P("==", os.path.basename(p))
    for x in (v if isinstance(v, list) else [v]):
        P("  -", (x if isinstance(x, str) else json.dumps(x, ensure_ascii=False))[:700])
