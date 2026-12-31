import json, os, re, sys, unicodedata
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
R = os.path.join(SP, "Rev")
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB2_W5\work"
def J(p): return json.load(open(p, encoding="utf-8"))
def c(o, n=400):
    s = json.dumps(o, ensure_ascii=False, separators=(",", ":"))
    return s if len(s) <= n else s[:n] + "...[%d]" % len(s)
def wit(name):
    d = {}
    for l in open(os.path.join(R, name), encoding="utf-8"):
        l = l.rstrip("\n")
        if "\t" in l:
            k, t = l.split("\t", 1); d[k] = t
    return d
RP, SBL, WEB = wit("Rev_rp.txt"), wit("Rev_sbl.txt"), wit("Rev_web_clean.txt")
rows = [json.loads(l) for l in open(os.path.join(W, "W5_rows_fx1.jsonl"), encoding="utf-8") if l.strip()]
old = [json.loads(l) for l in open(os.path.join(W, "W5_rows.jsonl"), encoding="utf-8") if l.strip()]
byspan = {r["span"]: r for r in rows}
PROSE = ["boundary_rationale", "strongest_rejected_alternative", "device_notes", "literature_type_guess"]
print("== A witnesses")
for v in ["Rev.8.6", "Rev.8.7"]:
    print(v, "RP:", RP[v]); print(v, "SBL:", SBL[v])
if "Rev.8.7" not in WEB:
    WEB = {}
    _l = open(os.path.join(R, "Rev_web_clean.txt"), encoding="utf-8").read().split("\n")
    print("WEB first lines:", [x[:70] for x in _l[:3]])
    for x in _l:
        m_ = re.match(r"^(?:Rev[ .])?(\d+)[:.](\d+)[\t |]+(.*)$", x)
        if m_: WEB["Rev.%s.%s" % (m_.group(1), m_.group(2))] = m_.group(3)
print("WEB 8.7:", WEB.get("Rev.8.7", "MISSING")[:160])
# == B Greek collation
def isgk(ch):
    o = ord(ch)
    return (0x370 <= o <= 0x3FF) or (0x1F00 <= o <= 0x1FFF)
SIG = "\u2e00\u2e01\u2e02\u2e03\u2e04\u2e05"
def runs(s):
    out = []; i = 0; n = len(s)
    while i < n:
        if isgk(s[i]) or s[i] in SIG:
            j = i; last = i
            while j < n and (isgk(s[j]) or s[j] in SIG or s[j] in " ,;\u00b7\u2019'" or unicodedata.combining(s[j])):
                if isgk(s[j]) or s[j] in SIG or unicodedata.combining(s[j]): last = j
                j += 1
            out.append((i, last + 1, s[i:last + 1])); i = last + 1
        else: i += 1
    return out
tot = 0; fails = []; bound = 0; nfc_bad = 0
TAG = re.compile(r"\((rp|sbl):(Rev\.\d+\.\d+)\)")
for r in rows:
    for f in PROSE:
        s = r[f]
        for (a, b, g) in runs(s):
            tot += 1
            m = TAG.match(s, b + 1) if s[b:b + 1] == " " else None
            if not m:
                fails.append((r["decision_id"], f, g, "no tag")); continue
            bound += 1
            src = (RP if m.group(1) == "rp" else SBL).get(m.group(2), "")
            if g not in src: fails.append((r["decision_id"], f, g, m.group(0)))
    for e in r["boundary_evidence_refs"]:
        m = re.match(r"(rp|sbl|web):(Rev\.\d+\.\d+)", e)
        for (a, b, g) in runs(e):
            tot += 1
            if not m or m.group(1) == "web": fails.append((r["decision_id"], "refs", g, "web/none entry")); continue
            bound += 1
            src = (RP if m.group(1) == "rp" else SBL).get(m.group(2), "")
            if g not in src: fails.append((r["decision_id"], "refs", g, m.group(0)))
print("== B greek runs", tot, "bound", bound, "fails", len(fails))
for x in fails[:20]: print("   FAIL", x)
# WEB quotes in curly quotes
wq = 0; wbad = []
for r in rows:
    for f in PROSE:
        for m in re.finditer(r"\u201c([^\u201d]+)\u201d \(web:(Rev\.\d+\.\d+)\)", r[f]):
            wq += 1
            if m.group(1) not in WEB.get(m.group(2), ""): wbad.append((r["decision_id"], m.group(0)))
print("web curly quotes", wq, "bad", wbad)
# == C orders
fx = J(os.path.join(R, "review", "landed", "fixup_W5_changes.json"))
ru = J(os.path.join(R, "review", "landed", "ruling_PB_W5.json"))
print("== C fixup record: fixup_rows_sha256", fx["fixup_rows_sha256"], "rows_file_sha256", fx["rows_file_sha256"][:12], "ruling", fx["ruling_sha256"][:12])
bad = 0
for ch in fx["changes"]:
    nr = byspan[ch["span"]]; cur = nr[ch["field"]]
    if isinstance(ch["after"], str) and isinstance(cur, str):
        ok = (ch["after"] in cur) if ch["after"] else True
        if ch["field"] in ("span", "unit_type", "literature_type_guess"): ok = cur == ch["after"]
        gone = ch["before"] not in cur or ch["before"] in ch["after"] or ch["before"] == ch["after"]
        if ch["order"] == "FX-W5-01" and ch["field"] in ("boundary_rationale", "strongest_rejected_alternative", "device_notes"): ok = cur.startswith(ch["after"]) or ch["after"] in cur; gone = True
    elif isinstance(cur, list) and isinstance(ch["after"], str):
        ok = any(ch["after"] in e for e in cur); gone = not any(ch["before"] in e for e in cur) or ch["before"] in ch["after"]
    else:
        ok = cur == ch["after"]; gone = True
    if not (ok and gone): bad += 1; print("   CHANGE NOT AS RECORDED", ch["order"], ch["row_id"], ch["field"], ok, gone)
print("changes", len(fx["changes"]), "not as recorded", bad)
oldid2new = {}
for m in fx["id_map"]: oldid2new.setdefault(m["landed_id"], []).append(m["new_id"])
byid = {r["decision_id"]: r for r in rows}
for o in ru["fixup_orders"]:
    if o["id"] == "FX-W5-01": continue
    quoted = re.findall(r'"([^"]+)"', o["order"])
    res = []
    for q in quoted:
        hit = False
        for nid in oldid2new[o["row_id"]]:
            for f in o["fields"]:
                v = byid[nid][f]
                if (isinstance(v, str) and q in v) or (isinstance(v, list) and any(q in e for e in v)): hit = True
        res.append(hit)
    spans_left = []
    for sp_ in o["exact_spans"]:
        for nid in oldid2new[o["row_id"]]:
            for f in o["fields"]:
                v = byid[nid][f]
                if (isinstance(v, str) and sp_ in v) or (isinstance(v, list) and any(sp_ in e for e in v)): spans_left.append(sp_[:40])
    print("  ", o["id"], o["row_id"], "->", oldid2new[o["row_id"]], "quoted", len(quoted), "installed", sum(res), "old spans still present", len(spans_left), ("(add-beside order)" if "Directly" in o["order"] or "add" in o["order"] else ""))
# == D diff
print("== D diff landed vs fixup by span")
oldbyspan = {r["span"]: r for r in old}
for r in rows:
    o = oldbyspan.get(r["span"])
    if not o: print("  ", r["decision_id"], r["span"], "NEW SPAN"); continue
    ch = [k for k in r if r[k] != o.get(k)] + [k for k in o if k not in r]
    print("  ", r["decision_id"], "<-", o["decision_id"], r["span"], "changed:", ch)
print("  keysets equal:", all(set(r) == set(old[0]) for r in rows), "| wdi sample old/new:", old[0].get("writer_decision_id"), rows[0].get("writer_decision_id"), "| idx old:", [o["chunk_index_in_book"] for o in old], "new:", [r["chunk_index_in_book"] for r in rows])
# == E marks
pm = J(os.path.join(R, "pmarks_Rev.json"))
print("== E pmarks keys", list(pm.keys()))
rps = pm["rp_paragraph_starts"]
def refs_of(lst):
    out = []
    for x in lst:
        out.append(x if isinstance(x, str) else (x.get("ref") or x.get("verse") or c(x, 60)))
    return out
rr = refs_of(rps)
print("rp_paragraph_starts", len(rr), "chapter-first:", [x for x in rr if x.endswith(".1")], "ch8-11:", [x for x in rr if re.match(r"Rev\.(8|9|10|11)\.", x)])
for k in pm:
    if k != "rp_paragraph_starts" and isinstance(pm[k], list):
        l = refs_of(pm[k]); print("  ", k, len(l), "ch8-11:", [x for x in l if isinstance(x, str) and re.match(r"Rev\.(8|9|10|11)\.", x)][:70])
    elif k != "rp_paragraph_starts": print("  ", k, c(pm[k], 200))
# == F inventory
inv = J(os.path.join(R, "rev_device_inventory.json"))
csc = inv.get("citation_sweep_constants", {})
print("== F inventory keys", list(inv.keys()), "| csc keys", list(csc.keys()))
fam = {}
for k, v in csc.items():
    if k.endswith("_PAIRS"):
        for p in v:
            if isinstance(p, (list, tuple)) and len(p) == 2 and p[0] in (8, 9, 10, 11): fam.setdefault("%d:%d" % (p[0], p[1]), []).append(k[:-6])
            elif isinstance(p, str) and re.match(r"Rev\.(8|9|10|11)\.", p): fam.setdefault(p[4:].replace(".", ":"), []).append(k[:-6])
print("families ch8-11:", c(dict(sorted(fam.items(), key=lambda kv: [int(x) for x in kv[0].split(":")])), 3000))
print("family_role:", c(csc.get("family_role"), 900))
ke = inv.get("formulae", {}).get("kai_ekousa", {})
print("kai_ekousa witness_disagreements:", c([x for x in ke.get("witness_disagreements", []) if "11.12" in json.dumps(x)], 500))
print("how_these_are_used:", c(inv.get("how_these_are_used"), 900))
# == G plan
pl = J(os.path.join(R, "strategy_plan_Rev.json"))
print("== G plan keys", list(pl.keys()))
cno = pl.get("cal_no_onset", {})
vw = cno.get("verses_web", []) if isinstance(cno, dict) else []
print("cal_no_onset keys", list(cno.keys()) if isinstance(cno, dict) else type(cno), "has 8:6", any(x in vw for x in ("8:6", "Rev.8.6")), "has 8:7", any(x in vw for x in ("8:7", "Rev.8.7")), "sample", vw[:6])
# == H departures
dp = J(os.path.join(R, "rev_web_departures.v1.json"))
dl = dp.get("departure_list", [])
print("== H departures", len(dl), [d.get("ref") for d in dl])
for d in dl:
    if d.get("ref") == "Rev.8.7":
        line = d["disclosure_line"]; print("  8:7 line:", line)
        print("  verbatim in W5-002 device_notes:", line in byid["W5-002"]["device_notes"], "| followed by ordered sentence:", (line + " Those two sentences are the disclosure line of rev_web_departures.v1.json for 8:7 (EXTRACTED).") in byid["W5-002"]["device_notes"])
# == I ordinals
print("== I ordinal + next word at TRUMPET verses")
for v in ["Rev.8.7", "Rev.8.8", "Rev.8.10", "Rev.8.12", "Rev.9.1", "Rev.9.13", "Rev.11.15"]:
    print("  ", v, "RP:", " ".join(RP[v].split()[:5]), "| SBL:", " ".join(SBL[v].split()[:5]))
kk = [w for w in RP["Rev.8.7"].split() if w.strip(",.;\u00b7") == RP["Rev.8.7"].split()[-1].strip(",.;\u00b7")]
ks = [w for w in SBL["Rev.8.7"].split() if w.strip(",.;\u00b7\u2e00") == SBL["Rev.8.7"].split()[-1].strip(",.;\u00b7")]
print("  last verb of 8:7 count RP", len(kk), "SBL", len(ks))
for v, n in [("Rev.9.5", None), ("Rev.9.10", None)]:
    print("  five-months phrase in", v, RP["Rev.9.5"].split()[-0:0] or ("\u03bc\u1fc6\u03bd\u03b1\u03c2 \u03c0\u03ad\u03bd\u03c4\u03b5" in RP[v]))
# == J strategy greps
print("== J strategy lines")
st = open(os.path.join(R, "book_strategy_Rev.md"), encoding="utf-8").read().split("\n")
for i, l in enumerate(st, 1):
    if any(t in l for t in ["closing-side", "8:5/8:6", "one-verse", "One-verse", "8:7-8:12", "septet formula opens", "by default one row", "onset family may open", "prophetic_act", "| vision_report"]):
        print("  L%d: %s" % (i, l[:900]))
# == M rp quotes of new/changed rows vs SBL
print("== M RP quotes not byte-contiguous in SBL (signs kept), rows W5-001/W5-002")
for rid in ["W5-001", "W5-002"]:
    r = byid[rid]
    for f in PROSE:
        s = r[f]
        for (a, b, g) in runs(s):
            m = TAG.match(s, b + 1)
            if m and m.group(1) == "rp":
                sv = SBL.get(m.group(2), "")
                if g not in sv:
                    print("  ", rid, f, g, m.group(2), "| row has sbl token for verse:", ("sbl:" + m.group(2)) in json.dumps(r, ensure_ascii=False))
# == L validator report
rep = J(os.path.join(W, "W5_rows_fx1.jsonl.validator_report.json"))
print("== L report keys", list(rep.keys()))
def walk(o, path, out):
    if isinstance(o, dict):
        s = json.dumps(o, ensure_ascii=False)
        if ("W5-001" in s or "W5-002" in s) and not any(isinstance(v, (dict, list)) for v in o.values()):
            out.append((path, c(o, 260)))
        for k, v in o.items(): walk(v, path + "/" + str(k), out)
    elif isinstance(o, list):
        for i, v in enumerate(o): walk(v, path + "[%d]" % i, out)
out = []; walk(rep, "", out)
uni = [x for x in out if "universal" in x[0]]
print("leaf dicts naming W5-001/002:", len(out), "universals:", len(uni))
for x in uni[:14]: print("  ", x[0][-50:], x[1])
