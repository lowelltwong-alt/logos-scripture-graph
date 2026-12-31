import json, re, sys, importlib.util
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1_W2\work"
spec = importlib.util.spec_from_file_location("rev_lib", SP + r"\Rev\tools\rev_lib.py")
rl = importlib.util.module_from_spec(spec); sys.modules["rev_lib"] = rl; spec.loader.exec_module(rl)
web = rl.load_web_clean()
wit = rl.load_witnesses()
P = print
P("web verses", len(web), "witness keys", list(wit.keys()))
rows = [json.loads(l) for l in open(W + r"\W2_rows.jsonl", encoding="utf-8") if l.strip()]
for r in rows:
    for k, v in r.items():
        for s in (v if isinstance(v, list) else [v]):
            if not isinstance(s, str): continue
            for m in re.finditer(r"\u201c([^\u201d]+)\u201d\s*\(web:Rev\.(\d+)\.(\d+)\)", s):
                c, vv = int(m.group(2)), int(m.group(3))
                t = web.get((c, vv), "")
                P("WEBQ", r["decision_id"], k, repr(m.group(1)), "%d:%d" % (c, vv), "exact" if m.group(1) in t else ("found_norm" if rl.web_quote_found(m.group(1), [t]) else "NOT_FOUND"))
pm = rl.load_pmarks()
P("1:20 rp start:", "Rev.1.20" in pm["rp_paragraph_starts"], " 1:20 web start:", "Rev.1.20" in pm["web_paragraph_starts"])
# C6: RP quotes at RP/SBLGNT difference verses: are they contiguous in SBLGNT (raw, or with signs removed)?
RP = {}; SB = {}
for fn, d in (("Rev_rp.txt", RP), ("Rev_sbl.txt", SB)):
    for ln in open(SP + "\\Rev\\" + fn, encoding="utf-8").read().split("\n"):
        if "\t" in ln:
            a, b = ln.split("\t", 1); d[a] = b
diffs = set(pm["rp_sbl_differences"])
SIGNS = re.compile("[\u2E00-\u2E05]")
G = r"[\u0370-\u03FF\u1F00-\u1FFF]"
RUN = re.compile(G + r"(?:[\u0370-\u03FF\u1F00-\u1FFF\u0300-\u036F\u2019\u00B7\u0387, ]*" + G + r")?")
seen = set()
for r in rows:
    for k, v in r.items():
        for s in (v if isinstance(v, list) else [v]):
            if not isinstance(s, str): continue
            pre = re.match(r"^(rp|sbl):(Rev\.\d+\.\d+)", s)
            for m in RUN.finditer(s):
                g = m.group(0).strip(" ,")
                c = re.search(r"\((rp|sbl):(Rev\.\d+\.\d+)\)", s[m.end():m.end() + 200])
                face, ref = (c.group(1), c.group(2)) if (c and k != "boundary_evidence_refs") else ((pre.group(1), pre.group(2)) if pre else (c.group(1), c.group(2)) if c else ("?", "?"))
                if face != "rp" or ref not in diffs: continue
                sb = SB.get(ref, ""); sbn = SIGNS.sub("", sb)
                state = "in_sbl_raw" if g in sb else ("in_sbl_signs_removed(crosses_sign)" if g in sbn else "NOT_CONTIGUOUS_IN_SBL")
                key = (r["decision_id"], g, ref, state)
                if key in seen: continue
                seen.add(key)
                if state != "in_sbl_raw":
                    disclosed = ("sbl:" + ref) in json.dumps(r, ensure_ascii=False)
                    P("C6", r["decision_id"], k, ref, repr(g), state, "sbl_token_in_row:", disclosed)
P("SBL 3:7:", SB["Rev.3.7"][:120]); P("RP 3:7:", RP["Rev.3.7"][:120])
P("SBL 2:7:", SB["Rev.2.7"][:140]); P("RP 2:7:", RP["Rev.2.7"][:140])
P("RP 2:9:", RP["Rev.2.9"][:60]); P("RP 2:16:", RP["Rev.2.16"][:110])
P("RP 2:25:", RP["Rev.2.25"]); P("RP 2:26:", RP["Rev.2.26"][:80])
P("RP 3:20:", RP["Rev.3.20"][:90]); P("RP 1:17 has λέγων, Μὴ φοβοῦ:", "λέγων, Μὴ φοβοῦ" in RP["Rev.1.17"])
