import json, re, sys, collections
SPR = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W2\work"
sys.path.insert(0, SPR + r"\tools")
import rev_lib as L
W = L.load_witnesses(); web = L.load_web_clean()
rows = [json.loads(l) for l in open(OUT + r"\W2_rows.jsonl", encoding="utf-8") if l.strip()]
pm = L.load_pmarks()
dif = {tuple(map(int, x[4:].split("."))) for x in pm["rp_sbl_differences"]}
signs = {tuple(map(int, x[4:].split("."))) for x in pm["sbl_variant_sites"]}
GR = r"\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f"
RUN = re.compile(r"[⸀⸂⸃" + GR + r"][⸀⸁⸂⸃⸄⸅" + GR + r"’ʼ·,; —]*[⸀⸂⸃" + GR + r"’ʼ]|[" + GR + r"]")
REF = re.compile(r"(rp|sbl|web):Rev\.(\d+)\.(\d+)")
tot = 0; bad = []; c6 = []
def strs(r):
    for k, v in r.items():
        if isinstance(v, str): yield k, None, v
        elif isinstance(v, list):
            for i, x in enumerate(v):
                if isinstance(x, str): yield k, i, x
for r in rows:
    for k, i, s in strs(r):
        for m in RUN.finditer(s):
            q = m.group(0).strip()
            if k == "boundary_evidence_refs":
                rf = REF.match(s)
            else:
                rf = REF.search(s, m.end())
                if rf and rf.start() - m.end() > 45: rf = None
            tot += 1
            if not rf:
                bad.append((r["decision_id"], k, i, q, "NOREF", s[m.end():m.end() + 50])); continue
            f, c, v = rf.group(1), int(rf.group(2)), int(rf.group(3))
            src = W[f][(c, v)]
            if q not in src: bad.append((r["decision_id"], k, i, q, rf.group(0)))
            if f == "rp" and ((c, v) in dif or (c, v) in signs):
                sb = W["sbl"][(c, v)]
                sq, ss = L.skeleton(q), L.skeleton(sb)
                contig = re.search(r"(?<!\w)" + re.escape(sq) + r"(?!\w)", ss) is not None
                # sign position test: locate quote words in signed SBL token list
                toks = sb.replace("—", " ").split(); sk = [L.skeleton(t).strip() for t in toks]; qs = sq.split()
                hit = None
                for a in range(len(sk) - len(qs) + 1):
                    if sk[a:a + len(qs)] == qs: hit = [t for t in toks[a:a + len(qs)] if re.search("[⸀⸁⸂⸃⸄⸅]", t)]; break
                c6.append((r["decision_id"], k, "%d:%d" % (c, v), q, "DIFF" if (c, v) in dif else "sign-only", "contig" if contig else "NOT-CONTIG", "sign-on:" + str(hit)))
print("greek runs", tot, "bad", len(bad)); [print(b) for b in bad]
seen = set()
for x in c6:
    key = (x[0],) + x[2:]
    if key in seen: continue
    seen.add(key)
    if x[5] != "contig" or x[6] not in ("sign-on:[]",): print("C6", x)
print("c6 tested", len(c6), "distinct", len(seen))
# signs per span
for r in rows:
    a, b = re.findall(r"Rev\.(\d+)\.(\d+)", r["span"]); a, b = tuple(map(int, a)), tuple(map(int, b))
    inr = lambda t: a <= t <= b
    sv = ["%d:%d" % t for t in sorted(signs) if inr(t)]
    m = re.search(r"SBLGNT sign verses in this span: ([^.]*?), per", r["device_notes"]).group(1)
    print(r["decision_id"], "signs ok" if ", ".join(sv) == m else ("SIGNS DIFF", sv, m), "| diff verses w/o sign:", ["%d:%d" % t for t in sorted(dif - signs) if inr(t)])
# families
inv = json.load(open(SPR + r"\rev_device_inventory.json", encoding="utf-8")); C = inv["citation_sweep_constants"]
fam = {}
for k, v in C.items():
    if k.endswith("_PAIRS"): fam[k[:-6]] = v
def pairs(v):
    s = json.dumps(v)
    return {tuple(map(int, p)) for p in re.findall(r"\[(\d+), (\d+)\]", s)} | {tuple(map(int, p)) for p in re.findall(r"Rev\.(\d+)\.(\d+)", s)}
for r in rows:
    a, b = re.findall(r"Rev\.(\d+)\.(\d+)", r["span"]); a, b = tuple(map(int, a)), tuple(map(int, b))
    have = " | ".join(r["observed_substrate_signals"])
    miss = []
    for f, v in fam.items():
        for t in sorted(pairs(v)):
            if a <= t <= b and not re.search(r"\b%s [^|]*\b%d:%d\b" % (re.escape(f), t[0], t[1]), have): miss.append("%s %d:%d" % (f, t[0], t[1]))
    print(r["decision_id"], "inventory pairs absent from signals:", miss)
print("COMING_SOON consts", {k: v for k, v in C.items() if k.startswith("COMING_SOON")})
print("how used:", [x for x in inv["how_these_are_used"] if "disagree" in x])
for c, v, q in ((2, 27, "shattering them like clay pots"), (4, 1, "After these things I looked"), (3, 20, "If anyone hears my voice")):
    print(c, v, q in web[(c, v)], web[(c, v)][:200])
print("victor with KAI head:", [k for k in sorted(W["rp"]) if W["rp"][k].startswith("Καὶ ὁ νικῶν")], "NIKWN heads:", [k for k in sorted(W["rp"]) if W["rp"][k].startswith("Ὁ νικῶν")])
print("web_format", json.dumps(inv["web_format"], ensure_ascii=False)[:600])
dp = json.load(open(SPR + r"\rev_web_departures.v1.json", encoding="utf-8"))["departure_list"][0]["disclosure_line"]
print("departure line byte-equal in W2-005:", dp in rows[4]["device_notes"])
import os
S = open(SPR + r"\book_strategy_Rev.md", encoding="utf-8").read()
print("ceiling in strategy:", S.count("ceiling"), "| nine:", [S[m.start() - 60:m.end() + 40] for m in re.finditer(r"\bnine\b", S)][:4])
T = open(SPR + r"\tools\TOOLKIT.md", encoding="utf-8").read()
print("wj in toolkit:", [T[m.start() - 80:m.end() + 120].replace("\n", " ") for m in re.finditer(r"\bwj\b|words.of.Jesus", T)][:4])
