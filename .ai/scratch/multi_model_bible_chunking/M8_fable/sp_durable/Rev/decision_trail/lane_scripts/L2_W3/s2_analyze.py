# -*- coding: utf-8 -*-
"""L2 W3 analysis: witnesses, quote collation, C6 test, marks, departures, devices, layer shape.
Reads pinned inputs read-only; writes only work/quotes.json (its own record)."""
import json, os, re, sys, difflib, collections

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W3\work"
sys.path.insert(0, os.path.join(SP, r"Rev\tools"))
import rev_lib
skel = getattr(rev_lib, "skeleton", None)
if skel is None:
    skel = sys.modules["greek_lib"].skeleton
W = rev_lib.load_witnesses()
RP, SBL, WEB = W["rp"], W["sbl"], W["web"]
rows = [json.loads(l) for l in open(os.path.join(WORK, "W3_rows.jsonl"), encoding="utf-8").read().split("\n") if l.strip()]
PM = json.load(open(os.path.join(SP, r"Rev\pmarks_Rev.json"), encoding="utf-8"))

def P(*a): print(*a)
WIN = [(3, 22)] + [(4, v) for v in range(1, 12)] + [(5, v) for v in range(1, 15)] + [(6, 1)]
SIGNS = "\u2e00\u2e01\u2e02\u2e03\u2e04\u2e05"

P("##### 1 WITNESS LINES AND WORD DIFFS")
for c, v in WIN:
    r, s = RP[(c, v)], SBL[(c, v)]
    P("RP  %d:%d %s" % (c, v, r)); P("SBL %d:%d %s" % (c, v, s))
    rw, sw = skel(r).split(), skel(s).split()
    rraw, sraw = r.split(), s.split()
    sm = difflib.SequenceMatcher(None, rw, sw, autojunk=False)
    ops = [(t, i1, i2, j1, j2) for t, i1, i2, j1, j2 in sm.get_opcodes() if t != "equal"]
    ok_raw = (len(rraw) == len(rw) and len(sraw) == len(sw))
    for t, i1, i2, j1, j2 in ops:
        P("   DIFF %s rp[%d:%d]=%s | sbl[%d:%d]=%s" % (t, i1, i2, " ".join(rraw[i1:i2]) if ok_raw else rw[i1:i2], j1, j2, " ".join(sraw[j1:j2]) if ok_raw else sw[j1:j2]))
    if not ops: P("   DIFF none (skeleton-equal); signs in sbl:", sum(s.count(x) for x in SIGNS))
    P("WEB %d:%d %s" % (c, v, WEB[(c, v)][:260]))

P("##### 2 QUOTE COLLATION")
G = "\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f\u02bc\u1fbd\u2e00-\u2e05"
RUN = re.compile("[%s]+(?:[ ,.\u00b7;:\u0387\u037e]+[%s]+)*" % (G, G))
TOK = re.compile(r"\s*\((rp|sbl|web):Rev\.(\d+)\.(\d+)\)")
LEAD = re.compile(r"^(rp|sbl|web):Rev\.(\d+)\.(\d+)")
def sbl_flags(c, v):
    raw = SBL[(c, v)].split(); out = []; openspan = False
    for t in raw:
        f = any(x in t for x in SIGNS) or openspan
        if "\u2e02" in t or "\u2e04" in t: openspan = True
        if "\u2e03" in t or "\u2e05" in t: openspan = False
        k = skel(t).split()
        for w in k: out.append((w, f))
    return out
def sub(q, s):
    for i in range(len(s) - len(q) + 1):
        if s[i:i + len(q)] == q: return i
    return -1
diffset = set(PM["rp_sbl_differences"]); signset = set(PM["sbl_variant_sites"].keys())
allq = []; fails = 0; c6need = []
for r in rows:
    rid = r["decision_id"]
    fields = []
    for k, v in r.items():
        if isinstance(v, str): fields.append((k, v, None))
        elif isinstance(v, list):
            for i, e in enumerate(v):
                if isinstance(e, str): fields.append(("%s[%d]" % (k, i), e, LEAD.match(e)))
    sblq = collections.defaultdict(list); rec = []
    for fname, text, lead in fields:
        for m in RUN.finditer(text):
            q = m.group(0)
            if not re.search("[\u0370-\u03ff\u1f00-\u1fff]", q): continue
            t = TOK.match(text, m.end())
            if t: wit, c, v, how = t.group(1), int(t.group(2)), int(t.group(3)), "paren"
            elif lead: wit, c, v, how = lead.group(1), int(lead.group(2)), int(lead.group(3)), "lead"
            else: wit, c, v, how = None, None, None, "UNBOUND"
            d = {"row": rid, "field": fname, "q": q, "wit": wit, "ref": "%s.%s" % (c, v), "how": how}
            if wit in ("rp", "sbl"):
                src = (RP if wit == "rp" else SBL).get((c, v), "")
                off = src.find(q)
                d["found"] = off >= 0; d["off"] = off; d["n"] = src.count(q)
                core = src.rstrip(" .;\u00b7,\u0387")
                d["head"] = off == 0; d["end"] = off >= 0 and (off + len(q) >= len(core))
                if wit == "sbl": sblq["Rev.%d.%d" % (c, v)].append(q)
            else:
                hits = [(w, "%d:%d" % cv) for w, D in (("rp", RP), ("sbl", SBL)) for cv in WIN if q in D[cv]]
                d["found"] = bool(hits); d["hits"] = hits[:6]
            if not d["found"]: fails += 1
            rec.append(d)
    for d in rec:
        if d["wit"] == "rp" and d["found"]:
            c, v = map(int, d["ref"].split(".")); ref = "Rev.%d.%d" % (c, v)
            if ref in diffset or ref in signset:
                fl = sbl_flags(c, v); sw = [w for w, f in fl]; q = skel(d["q"]).split()
                i = sub(q, sw)
                contig = i >= 0
                onsign = contig and any(f for w, f in fl[i:i + len(q)])
                # all occurrences: if any contiguous clean occurrence exists, note it
                if (not contig) or onsign:
                    d["c6"] = "NOT_CONTIG" if not contig else "ON_SIGN"
                    d["sbl_disclosed_same_verse"] = sblq.get(ref, [])
                    c6need.append(d)
    allq.extend(rec)
    P(rid, "greek runs", len(rec), "rp", sum(1 for d in rec if d["wit"] == "rp"), "sbl", sum(1 for d in rec if d["wit"] == "sbl"), "unbound", sum(1 for d in rec if d["how"] == "UNBOUND"), "notfound", sum(1 for d in rec if not d["found"]))
    for d in rec:
        if not d["found"] or d["how"] == "UNBOUND":
            P("   !!", json.dumps(d, ensure_ascii=False))
P("TOTAL runs", len(allq), "fails", fails)
P("-- distinct quotes with position (row|wit ref|head|end|n|q)")
seen = set()
for d in allq:
    key = (d["row"], d["wit"], d["ref"], d["q"])
    if key in seen or d["wit"] not in ("rp", "sbl"): continue
    seen.add(key)
    P("  %s|%s %s|H%d E%d n%d|%s" % (d["row"], d["wit"], d["ref"], d.get("head", 0), d.get("end", 0), d.get("n", 0), d["q"]))
P("-- C6 candidates (RP quote on/across a sign or not contiguous in SBL)")
seen = set()
for d in c6need:
    key = (d["row"], d["ref"], d["q"])
    if key in seen: continue
    seen.add(key)
    P("  %s rp %s %s | %s | sbl quotes same verse in row: %s" % (d["row"], d["ref"], d["c6"], d["q"], d["sbl_disclosed_same_verse"]))
json.dump(allq, open(os.path.join(WORK, "quotes.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=0)

P("##### 2b WEB QUOTES")
for r in rows:
    for k, v in r.items():
        vals = [v] if isinstance(v, str) else ([e for e in v if isinstance(e, str)] if isinstance(v, list) else [])
        for text in vals:
            for m in re.finditer("\u201c([^\u201d]*)\u201d\\s*\\(web:Rev\\.(\\d+)\\.(\\d+)\\)", text):
                c, vv = int(m.group(2)), int(m.group(3))
                P("  ", r["decision_id"], k, "%d:%d" % (c, vv), "found" if rev_lib.web_quote_found(m.group(1), [WEB[(c, vv)]]) else "NOT FOUND", "|", m.group(1))

P("##### 3 MARKS")
def inwin(ref):
    m = re.match(r"Rev\.(\d+)\.(\d+)$", ref); return m and (int(m.group(1)), int(m.group(2))) in WIN
P("rp_paragraph_starts in window:", [x for x in PM["rp_paragraph_starts"] if inwin(x)])
near = [x for x in PM["rp_paragraph_starts"] if re.match(r"Rev\.(3|4|5|6)\.", x)]
P("rp_paragraph_starts in ch3-6:", near)
P("rp midverse in window:", [x for x in PM["rp_paragraph_midverse"] if inwin(x)])
P("web_paragraph_starts in window:", [x for x in PM["web_paragraph_starts"] if inwin(x)])
P("web_paragraph_midverse in window:", [x for x in PM["web_paragraph_midverse"] if inwin(x if isinstance(x, str) else str(x))], "sample type", type(PM["web_paragraph_midverse"][0]).__name__)
P("sbl sign verses in window:", [x for x in PM["sbl_variant_sites"] if inwin(x)])
P("sbl site detail:", {x: PM["sbl_variant_sites"][x] for x in PM["sbl_variant_sites"] if inwin(x)})
P("rp_sbl_differences in window:", [x for x in PM["rp_sbl_differences"] if inwin(x)])
P("web_footnote_verses in window:", {x: n for x, n in PM["web_footnote_verses"].items() if inwin(x)})
for r in rows:
    m = re.match(r"Rev\.(\d+)\.(\d+)-Rev\.(\d+)\.(\d+)$", r["span"]); c, a, c2, b = map(int, m.groups())
    refs = ["Rev.%d.%d" % (c, v) for v in range(a, b + 1)]
    dn = r["device_notes"]
    cs = re.search(r"SBLGNT sign verses in this span: ([0-9:, ]+)", dn); cd = re.search(r"RP/SBLGNT difference verses in this span: ([0-9:, ]+)", dn)
    f = lambda s: ["Rev." + x.strip().replace(":", ".") for x in s.group(1).split(",") if x.strip()]
    P(r["decision_id"], "span", r["span"], "signs claim==pmarks", f(cs) == [x for x in refs if x in signset], "diffs claim==pmarks", f(cd) == [x for x in refs if x in diffset])
    P("   web para claim sentence:", re.findall(r"WEB paragraph starts? at [^.]*?recorded", dn))

P("##### 4 DEPARTURES")
DEP = json.load(open(os.path.join(SP, r"Rev\rev_web_departures.v1.json"), encoding="utf-8"))
P("all refs:", [d["ref"] for d in DEP["departure_list"]])
for d in DEP["departure_list"]:
    if inwin(d["ref"]): P(json.dumps(d, ensure_ascii=False))
P("routed:", json.dumps(DEP["routed_to_end_review"], ensure_ascii=False)[:900])
for d in DEP["departure_list"]:
    if inwin(d["ref"]):
        P("disclosure_line verbatim in W3-003 device_notes:", d.get("disclosure_line", "") in rows[2]["device_notes"])

P("##### 5 DEVICE PAIRS IN WINDOW")
DI = json.load(open(os.path.join(SP, r"Rev\rev_device_inventory.json"), encoding="utf-8"))
CC = DI["citation_sweep_constants"]
for k, v in CC.items():
    if isinstance(v, list) and k.endswith("_PAIRS"):
        hit = []
        for e in v:
            cv = None
            if isinstance(e, (list, tuple)) and len(e) >= 2 and all(isinstance(x, int) for x in e[:2]): cv = (e[0], e[1])
            elif isinstance(e, str):
                mm = re.match(r"Rev\.(\d+)\.(\d+)", e); cv = (int(mm.group(1)), int(mm.group(2))) if mm else None
            if cv in WIN: hit.append("%d:%d" % cv)
        if hit: P("  ", k, hit)
P("DEVICE_NO_ONSET:", json.dumps(CC.get("DEVICE_NO_ONSET"), ensure_ascii=False)[:500])
PL = json.load(open(os.path.join(SP, r"Rev\strategy_plan_Rev.json"), encoding="utf-8"))
def walk(o, path=""):
    if isinstance(o, dict):
        for k, v in o.items():
            if "cal_no_onset" in str(k):
                P("  PLAN", path + "/" + k, json.dumps(v, ensure_ascii=False)[:1500])
            walk(v, path + "/" + str(k))
    elif isinstance(o, list):
        for i, e in enumerate(o): walk(e, path + "[%d]" % i)
walk(PL)
P("-- strategy lines")
n = 0
for i, l in enumerate(open(os.path.join(SP, r"Rev\book_strategy_Rev.md"), encoding="utf-8").read().split("\n"), 1):
    if re.search(r"4:11/5:1|3:22/4:1|5:14/6:1|limit \(a\)|\b5:9-5:10\b|\b4:9\b", l) and n < 22:
        n += 1; P("  S%d %s" % (i, l[:420]))

P("##### 6 LAYER SHAPE")
words = {}; lem = {}; hdr = None
with open(os.path.join(SP, r"Rev\review\extracts\W3_word_study.v1.jsonl"), encoding="utf-8") as f:
    for i, line in enumerate(f):
        o = json.loads(line)
        if i == 0: hdr = o; continue
        if "id" in o: words[o["id"]] = o
        else: lem[o["key"]] = o
P("words", len(words), "lemmas", len(lem), "header range/part:", hdr.get("part"), {k: (v if not isinstance(v, (list, dict)) else "...") for k, v in hdr.items()}.keys())
P("header sources:", json.dumps(hdr.get("sources"), ensure_ascii=False)[:1200])
for wit in ("rp", "sbl"):
    cn = collections.Counter(tuple(sorted((w["parse_decoded"].get("value") or {}).keys())) for w in words.values() if w["witness"] == wit)
    P(wit, "decoded key sets:", cn.most_common(6))
    cn = collections.Counter((w["parse_decoded"].get("tier"), w["parse_decoded"].get("src"), w["lemma"].get("tier"), w["lemma"].get("src"), w["strongs"].get("tier")) for w in words.values() if w["witness"] == wit)
    P(wit, "tier tuples (decode tier,src,lemma tier,src,strongs tier):", cn.most_common(8))
ex = words.get("rp:Rev.5.6:8"); P("sample rp word:", json.dumps(ex, ensure_ascii=False)[:900])
ex = words.get(ex["twin"]["value"]) if ex and ex.get("twin") and ex["twin"].get("value") else None
P("its twin:", json.dumps(ex, ensure_ascii=False)[:1100])
dis = []
for w in words.values():
    if w["witness"] != "rp": continue
    tw = (w.get("twin") or {}).get("value")
    if not tw or tw not in words: continue
    a = w["parse_decoded"].get("value") or {}; b = words[tw]["parse_decoded"].get("value") or {}
    d = {k: (a[k], b[k]) for k in ("case", "gender", "number") if k in a and k in b and str(a[k]).casefold() != str(b[k]).casefold()}
    if d: dis.append((w["id"], tw, w["token"], words[tw]["token"], w["parse_code"]["value"], words[tw]["parse_code"]["value"], d, w["parse_decoded"].get("alt") or [k for k in w["parse_decoded"] if k not in ("value", "tier", "src", "key", "summary", "line")]))
P("twin c/g/n disagreements:", len(dis))
for x in dis: P("   ", json.dumps(x, ensure_ascii=False))
P("untwinned rp:", sum(1 for w in words.values() if w["witness"] == "rp" and not (w.get("twin") or {}).get("value")), "untwinned sbl:", sum(1 for w in words.values() if w["witness"] == "sbl" and not (w.get("twin") or {}).get("value")))
P("contested rows:", [(w["id"], w["token"], w.get("contested_keys")) for w in words.values() if "contested_keys" in w])
P("strongs tiers:", collections.Counter((w["witness"], w["strongs"].get("tier")) for w in words.values()))
L = lem.get("G0721") or next(iter(lem.values()))
P("lemma row keys:", list(L.keys()), "key", L["key"])
for k in ("headwords", "sbl_lemmas", "nt_occurrences", "hebrew", "see_also"):
    P("  ", k, json.dumps(L.get(k), ensure_ascii=False)[:350])
lx = L.get("lexicon")
P("  lexicon type", type(lx).__name__, (list(lx.keys()) if isinstance(lx, dict) else len(lx)))
ents = lx if isinstance(lx, list) else (lx.get("value") or lx.get("entries") or list(lx.values()))
if isinstance(ents, list):
    for e in ents[:6]: P("    ENTRY", json.dumps(e, ensure_ascii=False)[:520])
else: P("    LEX", json.dumps(lx, ensure_ascii=False)[:1500])
askeys = collections.Counter()
for k, o in lem.items():
    s = json.dumps(o.get("lexicon"), ensure_ascii=False)
    for kk in re.findall(r'"key": ?"(K_[A-Z_]+)"', s): askeys[kk] += 1
P("lexicon entry keys across lemma rows:", askeys.most_common(12))
