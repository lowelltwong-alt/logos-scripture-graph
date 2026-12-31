import json, re, sys, importlib.util
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W1\work"
spec = importlib.util.spec_from_file_location("rev_lib", SP + r"\Rev\tools\rev_lib.py")
rev_lib = importlib.util.module_from_spec(spec); sys.modules["rev_lib"] = rev_lib; spec.loader.exec_module(rev_lib)
o = []
def P(*a): o.append(" ".join(str(x) for x in a))
W = rev_lib.load_witnesses()
P("witness keys", list(W.keys()))
rp = W["rp"]; sbl = W["sbl"]
web = rev_lib.load_web_clean()
sk = rev_lib.skeleton
rows = [json.loads(l) for l in open(OUT + r"\W1_rows.jsonl", encoding="utf-8") if l.strip()]
SIG = rev_lib.SIGLA
GR = re.compile(r"[\u0370-\u03ff\u1f00-\u1fff](?:[\u0370-\u03ff\u1f00-\u1fff\u2019\u02bc ,·;.\u2e00-\u2e05\u2014]*[\u0370-\u03ff\u1f00-\u1fff\u2019\u02bc\u2e00-\u2e05])?")
GR2 = re.compile(r"[\u2e00-\u2e05]?[\u0370-\u03ff\u1f00-\u1fff](?:[\u0370-\u03ff\u1f00-\u1fff\u2019\u02bc ,·;\u2e00-\u2e05\u2014]*[\u0370-\u03ff\u1f00-\u1fff\u2019\u02bc\u2e00-\u2e05])?")
CIT = re.compile(r"^\s*\((rp|sbl):Rev\.(\d+)\.(\d+)\)")
HEAD = re.compile(r"^(rp|sbl|web):Rev\.(\d+)\.(\d+)")
VS = [(1, i) for i in range(1, 21)] + [(2, 1)]
def strings(r):
    for k, v in r.items():
        if isinstance(v, str): yield k, None, v
        elif isinstance(v, list):
            for i, x in enumerate(v):
                if isinstance(x, str): yield k, i, x
quotes = []  # (row, field, idx, text, wit, (c,v), how)
nrun = 0; bad = []
for r in rows:
    for k, i, s in strings(r):
        head = HEAD.match(s) if k == "boundary_evidence_refs" else None
        for m in GR2.finditer(s):
            q = m.group(0); nrun += 1
            c = CIT.match(s[m.end():])
            if c: wit, cv, how = c.group(1), (int(c.group(2)), int(c.group(3))), "inline"
            elif head and head.group(1) in ("rp", "sbl"): wit, cv, how = head.group(1), (int(head.group(2)), int(head.group(3))), "entry"
            else: wit, cv, how = None, None, "uncited"
            if wit:
                src = (rp if wit == "rp" else sbl).get(cv, "")
                ok = q in src
                if not ok: bad.append((r["decision_id"], k, i, q, wit, cv, how, [v for v in VS if q in rp.get(v, "")], [v for v in VS if q in sbl.get(v, "")]))
            else:
                inrp = [v for v in VS if q in rp.get(v, "")]; insb = [v for v in VS if q in sbl.get(v, "")]
                ok = bool(inrp or insb)
                if not ok: bad.append((r["decision_id"], k, i, q, wit, cv, how, inrp, insb))
                else:
                    P("UNCITED-RUN", r["decision_id"], k, i, repr(q), "rp", inrp, "sbl", insb)
            quotes.append((r["decision_id"], k, i, q, wit, cv, how))
P("GREEK RUNS", nrun, "BAD", len(bad))
for b in bad: P("  BAD", b)
# rule 10
pm = json.load(open(SP + r"\Rev\pmarks_Rev.json", encoding="utf-8"))
diff = set(pm["rp_sbl_differences"]); sites = pm["sbl_variant_sites"]
P("skeleton-diff verses measured ch1+2:1:", [rev_lib.ref(*v) for v in VS if sk(rp[v]) != sk(sbl[v])])
P("pmarks diff ch1/2:1:", sorted([d for d in diff if d.startswith("Rev.1.") or d == "Rev.2.1"], key=lambda x: int(x.split(".")[2])))
def sbl_tokens(v):
    toks = []; inside = False
    for t in sbl[v].split():
        signed = inside or any(ch in SIG for ch in t)
        if "\u2e02" in t: inside = True
        if "\u2e03" in t: inside = False
        for part in sk(t).split():
            toks.append((part, signed))
    return toks
seen = set()
for (rid, k, i, q, wit, cv, how) in quotes:
    if wit != "rp" or cv not in VS: continue
    key = (rid, q, cv)
    if key in seen: continue
    seen.add(key)
    rf = rev_lib.ref(*cv)
    qt = sk(q).split(); st = sbl_tokens(cv); n = len(qt)
    pos = [j for j in range(len(st) - n + 1) if [x[0] for x in st[j:j + n]] == qt]
    contig = bool(pos)
    signed = any(any(x[1] for x in st[j:j + n]) for j in pos) if pos else None
    isdiff = rf in diff; issite = rf in sites
    if (not contig) or signed:
        # does the row disclose sbl wording for that verse?
        r = [x for x in rows if x["decision_id"] == rid][0]
        disc = any(("sbl:" + rf) in s for _, _, s in strings(r))
        P("R10", rid, rf, "diff" if isdiff else "nodiff", "site" if issite else "nosite", "contig" if contig else "NOT-CONTIG", "SIGNED" if signed else "", repr(q), "field", k, "row-has-sbl-token", disc)
P("R10 quotes tested", len(seen))
# marks
P("RP 2:1 offset 41:", repr(rp[(2, 1)][:41]), "|", repr(rp[(2, 1)][41:55]), "total starts", len(pm["rp_paragraph_starts"]))
P("midverse_without_start", pm["rp_paragraph_midverse_without_start"])
# web
for v in ((1, 5), (1, 13)): P("WEB", v, web[v][:400])
P("webq washed", rev_lib.web_quote_found("washed us from our sins", [web[(1, 5)]]), "sonofman", rev_lib.web_quote_found("one like a son of man", [web[(1, 13)]]))
# inventory
inv = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
P("inv top keys", list(inv.keys()))
csc = inv.get("citation_sweep_constants", {})
def has(x, tgt):
    s = json.dumps(x)
    return tgt in s
for name, val in csc.items():
    s = json.dumps(val)
    hits = []
    for v in VS:
        for form in ('"Rev.%d.%d"' % v, '[%d, %d]' % v, '"%d:%d"' % v):
            if form in s: hits.append("%d:%d" % v); break
    if hits: P("  CONST", name, hits)
P("sample const", json.dumps(list(csc.items())[0])[:300])
for key in ("en_pneumati", "eis_tous_aionas_ton_aionon", "eidon_any", "amen", "doxa_kai_kratos", "kai_ekousa", "idou_any"):
    f = inv["formulae"].get(key, {})
    P("  FORM", key, {k: (v if len(json.dumps(v, ensure_ascii=False)) < 160 else "...") for k, v in f.items() if k not in ("verses_rp", "verses_sbl", "positions_rp", "positions_sbl", "quotes_rp", "quotes_sbl", "paragraph_overlay")})
fams = {}
for key, f in inv["formulae"].items():
    s = json.dumps(f.get("verses_rp", []))
    hv = [("%d:%d" % v) for v in VS if ('"Rev.%d.%d"' % v) in s]
    if hv: fams[key] = (f.get("family"), f.get("role") or f.get("candidate"), hv)
for k2, v2 in fams.items(): P("  KEYHIT", k2, v2)
# strategy grep
for n, line in enumerate(open(SP + r"\Rev\book_strategy_Rev.md", encoding="utf-8"), 1):
    if re.search(r"1:8/1:9|1:3/1:4|1:20/2:1|one-verse|One-verse|4:1 |1:5[ ,;)]|chapter's (first|opening) verse|1:20", line):
        P("STRAT", n, line.strip()[:520])
open(OUT + r"\s3_out.txt", "w", encoding="utf-8", newline="\n").write("\n".join(o) + "\n")
print("wrote", len("\n".join(o)))
