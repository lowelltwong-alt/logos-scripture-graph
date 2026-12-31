import json, re, sys, importlib.util
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W7"
spec = importlib.util.spec_from_file_location("rev_lib", SP + r"\Rev\tools\rev_lib.py")
rev_lib = importlib.util.module_from_spec(spec); sys.modules["rev_lib"] = rev_lib; spec.loader.exec_module(rev_lib)
gl = sys.modules["greek_lib"]
skel = gl.skeleton
W = rev_lib.load_witnesses(); RP, SBL = W["rp"], W["sbl"]; WEB = rev_lib.load_web_clean()
pm = rev_lib.load_pmarks()
def k(r):
    m = re.match(r"Rev\.(\d+)\.(\d+)$", r); return (int(m.group(1)), int(m.group(2)))
DIFF = {k(r) for r in pm["rp_sbl_differences"]}
SIGNV = {k(r) for r in pm["sbl_variant_sites"]}
STARTS = {k(r) for r in pm["rp_paragraph_starts"]}
rows = [json.loads(l) for l in open(OUT + r"\work\W7_rows.jsonl", encoding="utf-8").read().split("\n") if l.strip()]
rpraw = open(SP + r"\Rev\Rev_rp.txt", encoding="utf-8").read()
print("U+00B6 in Rev_rp.txt:", rpraw.count("\u00b6"), "| CR bytes:", rpraw.count("\r"))
GK = "[\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f\u02bc\u2019\u2e00-\u2e05]"
RUN = re.compile("(?:%s)+(?:[ ,.;\u00b7\u0387]+(?:%s)+)*" % (GK, GK))
TOK = re.compile(r"\((rp|sbl|web):Rev\.(\d+)\.(\d+)\)")
HEAD = re.compile(r"^(rp|sbl|web):Rev\.(\d+)\.(\d+)(?:-Rev\.(\d+)\.(\d+))? ")
SIG = set("\u2e00\u2e01\u2e02\u2e03\u2e04\u2e05")
quotes = []   # (row, field, space, (c,v), text)
unbound = []
def scan(rid, field, s, headref=None):
    for m in RUN.finditer(s):
        t = m.group(0)
        if headref:
            quotes.append((rid, field, headref[0], headref[1], t)); continue
        m2 = TOK.match(s, m.end() + 1) if s[m.end():m.end() + 1] == " " else None
        if m2: quotes.append((rid, field, m2.group(1), (int(m2.group(2)), int(m2.group(3))), t))
        else: unbound.append((rid, field, t, s[m.end():m.end() + 30]))
for r in rows:
    for f in ("boundary_rationale", "strongest_rejected_alternative", "device_notes", "literature_type_guess", "parent_collection"):
        scan(r["decision_id"], f, r[f])
    for e in r["boundary_evidence_refs"]:
        m = HEAD.match(e)
        if not m: print("REF HEAD?", r["decision_id"], e[:60]); continue
        scan(r["decision_id"], "boundary_evidence_refs", e, (m.group(1), (int(m.group(2)), int(m.group(3)))))
    for e in r["observed_substrate_signals"]:
        scan(r["decision_id"], "observed_substrate_signals", e)
bad = []
for rid, f, sp, cv, t in quotes:
    src = {"rp": RP, "sbl": SBL, "web": WEB}[sp].get(cv)
    if src is None or t not in src: bad.append((rid, f, sp, cv, t))
print("greek runs:", len(quotes), "not exact substring:", len(bad), "unbound:", len(unbound))
for b in bad: print(" BAD", b)
for u in unbound: print(" UNBOUND", u)
# web quotes
for r in rows:
    for f in ("boundary_rationale", "strongest_rejected_alternative", "device_notes"):
        for m in re.finditer(r"\u201c([^\u201d]+)\u201d \(web:Rev\.(\d+)\.(\d+)\)", r[f]):
            v = WEB[(int(m.group(2)), int(m.group(3)))]
            print(" WEBQ", r["decision_id"], repr(m.group(1)), "in verse:", m.group(1) in v, "| folded:", rev_lib.web_quote_found(m.group(1), [v]))
print(" WEB 16:4:", WEB[(16, 4)])
print(" WEB 15:3 has 'King of the nations':", "King of the nations" in WEB[(15, 3)])
# C6
def flat(verse):
    out = []; depth = 0
    for i, tok in enumerate(verse.split()):
        has = any(c in SIG for c in tok); inspan = depth > 0
        depth += tok.count("\u2e02") + tok.count("\u2e04") - tok.count("\u2e03") - tok.count("\u2e05")
        for w in skel(tok).split(): out.append((w, i, has or inspan or depth > 0))
    return out
c6 = []
for rid, f, sp, cv, t in quotes:
    if sp != "rp" or cv not in DIFF: continue
    q = skel(t).split(); fl = flat(SBL[cv]); ws = [x[0] for x in fl]
    hits = [i for i in range(len(ws) - len(q) + 1) if ws[i:i + len(q)] == q]
    if not hits: st = "NOT_CONTIG"; cov = []
    else:
        st = "ON_SIGN" if all(any(x[2] for x in fl[i:i + len(q)]) for i in hits) else "CLEAR"
        cov = sorted({x[1] for x in fl[hits[0]:hits[0] + len(q)]})
    c6.append((rid, f, cv, t, st, cov))
row_sbl = {}
for rid, f, sp, cv, t in quotes:
    if sp == "sbl": row_sbl.setdefault((rid, cv), set()).add(t)
print("C6: rp quotes at difference verses:", len(c6), {s: sum(1 for x in c6 if x[4] == s) for s in ("CLEAR", "ON_SIGN", "NOT_CONTIG")})
seen = set()
for rid, f, cv, t, st, cov in c6:
    if st == "CLEAR" or (rid, cv, t) in seen: continue
    seen.add((rid, cv, t))
    toks = SBL[cv].split()
    lo = max(0, (cov[0] if cov else 0) - 1); hi = (cov[-1] + 2) if cov else 0
    print(" C6", rid, cv, st, "| RPQ:", t, "| SBL here:", " ".join(toks[lo:hi]) if cov else "(skeleton words not contiguous)", "| row sbl quotes:", sorted(row_sbl.get((rid, cv), [])))
# full verses for the not-contiguous / sign cases
need = sorted({cv for rid, f, cv, t, st, cov in c6 if st == "NOT_CONTIG"})
for cv in need: print(" RP ", cv, RP[cv]); print(" SBL", cv, SBL[cv])
# sbl quotes: which verses are disclosed though row quotes no rp there
# seams
print("== seams")
def head(d, cv, n=8): return " ".join(d[cv].split()[:n])
def tail(d, cv, n=7): return " ".join(d[cv].split()[-n:])
print(" 13:18 tail RP:", tail(RP, (13, 18)))
for r in rows:
    m = re.match(r"Rev\.(\d+)\.(\d+)-Rev\.(\d+)\.(\d+)", r["span"]); a = (int(m.group(1)), int(m.group(2))); b = (int(m.group(3)), int(m.group(4)))
    print(" ", r["decision_id"], a, "RP head:", head(RP, a), "|| SBL head:", head(SBL, a), "||", b, "RP tail:", tail(RP, b))
print(" 17:1 RP head:", head(RP, (17, 1), 14)); print(" 17:1 SBL head:", head(SBL, (17, 1), 14))
for cv in ((16, 15), (15, 3), (16, 1), (14, 12), (14, 13), (16, 4)):
    print(" RP ", cv, RP[cv]); print(" SBL", cv, SBL[cv])
# pilcrow sentences naming Rev_rp.txt
print("== pilcrow sentences sourced to Rev_rp.txt")
fix = []
for r in rows:
    for f in ("boundary_rationale", "strongest_rejected_alternative", "device_notes"):
        for s in re.findall(r"[^.]*(?:\.txt|\.json|\.md)?[^.]*\([A-Z]+\)\.", r[f]):
            pass
        for m in re.finditer(r"(?:(?<=\. )|^)([^()]*?pilcrow[^()]*?\((?:EXTRACTED|INFERRED|MEASURED)\)\.)", r[f]):
            s = m.group(1)
            if "Rev_rp.txt" in s:
                fix.append({"row": r["decision_id"], "field": f, "old": s, "n": r[f].count(s)})
                print(" ", r["decision_id"], f[:8], r[f].count(s), s)
json.dump(fix, open(OUT + r"\work\pilcrow_src.json", "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
for r in rows:
    for f in ("boundary_rationale", "strongest_rejected_alternative"):
        for m in re.finditer(r"informs the seam weakly|no RP pilcrow at \d+:\d+", r[f]):
            print(" ABS", r["decision_id"], f[:8], m.group(0))
# device claims
inv = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
C = inv["citation_sweep_constants"]
print("== device: constant keys sample", [x for x in C if x.endswith("_PAIRS")][:6], "sample val", json.dumps(C.get("BOWL_PAIRS"))[:200])
def pairs(fam):
    v = C.get(fam + "_PAIRS")
    if v is None: return None
    s = set()
    for x in v:
        if isinstance(x, str): s.add(k(x) if x.startswith("Rev.") else tuple(int(y) for y in re.split(r"[:.]", x)))
        else: s.add(tuple(x))
    return s
for r in rows:
    text = " ".join(r["observed_substrate_signals"]) + " " + r["boundary_rationale"] + " " + r["device_notes"] + " " + r["strongest_rejected_alternative"]
    for fam in sorted(set(re.findall(r"\b[A-Z]{4,}(?:_[A-Z]+)*\b", text)) - {"EXTRACTED", "INFERRED", "MEASURED", "REPORTED", "SBLGNT", "WARRANT", "DISCLOSURE"}):
        p = pairs(fam)
        m = re.match(r"Rev\.(\d+)\.(\d+)-Rev\.(\d+)\.(\d+)", r["span"]); a = (int(m.group(1)), int(m.group(2))); b = (int(m.group(3)), int(m.group(4)))
        near = sorted(x for x in (p or []) if (a[0], a[1] - 1) <= x <= (b[0], b[1] + 1) or x == (17, 1) or x == (15, 1) or x == (16, 1)) if p is not None else None
        print(" ", r["decision_id"], fam, "pairs near span:", near)
# probe word rows
print("== probe")
want = {("rp", "Rev.16.1"), ("sbl", "Rev.16.1")}
with open(SP + r"\Rev\review\extracts\W7_word_study.v1.jsonl", encoding="utf-8") as f:
    n = 0
    for line in f:
        n += 1
        if n == 1: continue
        o = json.loads(line)
        if "id" in o and (o["witness"], o["ref"]) in want and o["index"] in (0, 1, 12, 13, 14):
            print(json.dumps({kk: vv for kk, vv in o.items() if kk not in ("aligned",)}, ensure_ascii=False)[:900])
        if o.get("key") == "G5055":
            print("LEMMA keys", list(o.keys()))
            lx = o["lexicon"]
            for nm in lx:
                for e in lx[nm]: print(" lex", nm, {kk: (vv if kk != "text" else vv[:300]) for kk, vv in e.items()})
