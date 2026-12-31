import json, re, sys, importlib.util, unicodedata
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W10"
spec = importlib.util.spec_from_file_location("rev_lib", SP + r"\Rev\tools\rev_lib.py")
rl = importlib.util.module_from_spec(spec); sys.modules["rev_lib"] = rl; spec.loader.exec_module(rl)
W = rl.load_witnesses(); RP, SBL = W["rp"], W["sbl"]
sk = rl.skeleton
rows = [json.loads(l) for l in open(OUT + r"\work\W10_rows.jsonl", encoding="utf-8") if l.strip()]
SIG = "⸀⸁⸂⸃⸄⸅"
def isg(c):
    o = ord(c); return (0x370 <= o <= 0x3FF) or (0x1F00 <= o <= 0x1FFF)
GREEKRUN = re.compile(r"[\u0370-\u03FF\u1F00-\u1FFF⸀⸁⸂⸃⸄⸅][\u0370-\u03FF\u1F00-\u1FFF\u0300-\u036F⸀⸁⸂⸃⸄⸅’ʼ,.·;]*(?:[ ][\u0370-\u03FF\u1F00-\u1FFF⸀⸁⸂⸃⸄⸅][\u0370-\u03FF\u1F00-\u1FFF\u0300-\u036F⸀⸁⸂⸃⸄⸅’ʼ,.·;]*)*")
TOK = re.compile(r"\((rp|sbl|web):Rev\.(\d+)\.(\d+)\)")
LEAD = re.compile(r"^(rp|sbl|web):Rev\.(\d+)\.(\d+)")
def clean(run):
    return run.rstrip(",.·;")
def strings(r):
    for k, v in r.items():
        if isinstance(v, str): yield k, None, v
        elif isinstance(v, list):
            for i, x in enumerate(v):
                if isinstance(x, str): yield k, i, x
coll = []; nstr = 0; bad = []
for r in rows:
    for k, i, s in strings(r):
        lead = LEAD.match(s) if k == "boundary_evidence_refs" else None
        for m in GREEKRUN.finditer(s):
            run = clean(m.group(0))
            if not any(isg(c) for c in run): continue
            # cited verse: following paren token in prose; else leading token in refs
            t = TOK.search(s, m.end())
            if t and k != "boundary_evidence_refs" and t.start() - m.end() <= 3:
                sp, c, v = t.group(1), int(t.group(2)), int(t.group(3))
            elif lead:
                sp, c, v = lead.group(1), int(lead.group(2)), int(lead.group(3))
            elif t:
                sp, c, v = t.group(1), int(t.group(2)), int(t.group(3))
            else:
                sp, c, v = None, None, None
            nstr += 1
            src = (SBL if sp == "sbl" else RP)
            verse = src.get((c, v), "") if sp else ""
            ok = run in verse
            coll.append((r["decision_id"], k, i, run, sp, c, v, ok))
            if not ok:
                where = [("rp",) + kk for kk, t2 in RP.items() if run in t2][:4] + [("sbl",) + kk for kk, t2 in SBL.items() if run in t2][:4]
                bad.append((r["decision_id"], k, i, run, sp, c, v, rl.collate(run, verse) if verse else "nov", where))
print("GREEK runs checked", nstr, "not exact in cited verse", len(bad))
for b in bad: print("  BAD", b)
json.dump([list(x) for x in coll], open(OUT + r"\work\collation.json", "w", encoding="utf-8", newline="\n"), ensure_ascii=False)
# marks
pm = rl.load_pmarks()
starts = set(pm["rp_paragraph_starts"]); mids = pm["rp_paragraph_midverse_offsets"]
signs = pm["sbl_variant_sites"]; diffs = set(pm["rp_sbl_differences"])
order = [(22 if False else c, v) for c in range(1, 23) for v in range(1, rl.LAST_VERSE[c] + 1)]
def R(c, v): return "Rev.%d.%d" % (c, v)
for r in rows:
    vs = rl.expand_ref_token(r["span"].split("-")[0] + "-" + r["span"].split("-")[1])
    first, last = vs[0], vs[-1]
    li = order.index(last); after = order[li + 1] if li + 1 < len(order) else None
    print(r["decision_id"], r["span"], "| RP start first:", R(*first) in starts,
          "interior starts:", [R(*x) for x in vs[1:] if R(*x) in starts],
          "after:", (R(*after) if after else None), (R(*after) in starts) if after else None,
          "| mid in span:", {R(*x): mids[R(*x)] for x in vs if R(*x) in mids},
          "| SBL sign verses:", [R(*x)[4:] for x in vs if R(*x) in signs],
          "| diff verses:", [R(*x)[4:] for x in vs if R(*x) in diffs])
# C6: RP quotes at difference verses
def words(s): return sk(s).split()
print("C6 tests (RP quotes at difference verses):")
seen = set()
for (rid, k, i, run, sp, c, v, ok) in coll:
    if sp != "rp" or R(c, v) not in diffs: continue
    key = (rid, run, c, v)
    if key in seen: continue
    seen.add(key)
    q = words(run); sv = SBL[(c, v)]
    toks = sv.split()
    tsk = [sk(t).split() for t in toks]
    flat = []; owner = []
    for ti, ws in enumerate(tsk):
        for w in ws: flat.append(w); owner.append(ti)
    pos = -1
    for j in range(len(flat) - len(q) + 1):
        if flat[j:j + len(q)] == q: pos = j; break
    if pos < 0: status = "NOT_CONTIGUOUS_IN_SBL"
    else:
        tis = set(owner[pos:pos + len(q)])
        crosses = any(any(ch in SIG for ch in toks[t]) for t in tis)
        status = "ON_SIGN" if crosses else "clean"
    if status != "clean":
        r = [x for x in rows if x["decision_id"] == rid][0]
        disc = ("sbl:Rev.%d.%d" % (c, v)) in json.dumps(r, ensure_ascii=False)
        print("  ", rid, R(c, v), k, repr(run), status, "row has sbl token for verse:", disc)
# measured claims
def lcr(a, b):
    A, B = words(a), words(b); best = 0
    for i in range(len(A)):
        for j in range(len(B)):
            n = 0
            while i + n < len(A) and j + n < len(B) and A[i + n] == B[j + n]: n += 1
            best = max(best, n)
    return best
print("LCR 21:9/17:1", lcr(RP[(21, 9)], RP[(17, 1)]), "22:9/19:10", lcr(RP[(22, 9)], RP[(19, 10)]),
      "22:6/1:1", lcr(RP[(22, 6)], RP[(1, 1)]), "22:5/21:25", lcr(RP[(22, 5)], RP[(21, 25)]))
def has(sq, txt): return (" " + " ".join(words(txt)) + " ").find(" " + sq + " ") >= 0
print("RP verses total", len(RP))
print("εδειξεν μοι verses", [R(*k) for k, t in RP.items() if has("εδειξεν μοι", t)])
print("εδειξεν any", [R(*k) for k, t in RP.items() if "εδειξεν" in words(t)])
print("δεικ/δειξ stem verses", [R(*k) for k, t in RP.items() if any(w.startswith(("δεικ", "δειξ", "εδειξ")) for w in words(t))])
print("ερχομαι ταχυ verses", [R(*k) for k, t in RP.items() if has("ερχομαι ταχυ", t)])
print("μαρτυρ stem in 21:9-22:21", [R(*k) for k, t in RP.items() if (k >= (21, 9)) and any("μαρτυρ" in w for w in words(t))])
print("LAST_VERSE 22:", rl.LAST_VERSE[22], rl.GREEK_LAST_VERSE[22], rl.SBL_LAST_VERSE[22], "WJ", len(rl.WJ_SPACE_VERSES))
print("ετι count 22:11 RP", words(RP[(22, 11)]).count("ετι"))
for kk in [(21,9),(21,10),(21,11),(21,15),(21,22),(22,1),(22,5),(22,6),(22,7),(22,8),(22,9),(22,10),(22,11),(22,12),(22,14),(22,16),(22,17),(22,18),(22,19),(22,20),(22,21)]:
    print("RP", kk, RP[kk]); print("SB", kk, SBL[kk])
# devices
dv = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
fm = dv["formulae"]
k0 = next(iter(fm)); print("formula entry keys", list(fm[k0].keys()))
for key, e in fm.items():
    s = json.dumps({kk: vv for kk, vv in e.items() if kk not in ("quotes", "positions")}, ensure_ascii=False)
    refs = sorted(set(re.findall(r"Rev\.(2[12]\.\d+)", s)), key=lambda x: tuple(map(int, x.split("."))))
    refs = [x for x in refs if tuple(map(int, x.split("."))) >= (21, 8)]
    if refs: print("  DEV", key, e.get("family"), e.get("role", e.get("kind", "")), refs)
csc = dv["citation_sweep_constants"]
for key, val in csc.items():
    s = json.dumps(val, ensure_ascii=False)
    refs = [x for x in sorted(set(re.findall(r"Rev\.(2[12]\.\d+)", s))) if tuple(map(int, x.split("."))) >= (21, 8)]
    if refs: print("  CSC", key, refs)
s = json.dumps(dv, ensure_ascii=False)
for w in ["closing_candidate"]:
    i = s.find(w); print("ctx", w, s[max(0, i-200):i+300])
pl = json.load(open(SP + r"\Rev\strategy_plan_Rev.json", encoding="utf-8"))
cno = pl["cal_no_onset"]
print("cal_no_onset keys", list(cno.keys()))
for kk, vv in cno.items():
    if kk != "rule": print("  ", kk, json.dumps(vv, ensure_ascii=False)[:600])
