"""K1C sections 5-6 measurements (read-only on pinned files). Writes OUT/k1c_rules.json; prints a compact report.
Greek comparisons use acts_lib.skeleton (E-66); witness bytes are never normalized or rewritten."""
import collections, importlib.util, json, os, re, sys
OUT = os.path.dirname(os.path.abspath(__file__))
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
A = os.path.join(SP, "Acts")
spec = importlib.util.spec_from_file_location("acts_lib", os.path.join(A, "tools", "acts_lib.py"))
AL = importlib.util.module_from_spec(spec); spec.loader.exec_module(AL)
SK = AL.skeleton
def load_g(fn):
    d = {}
    for ln in open(os.path.join(A, fn), encoding="utf-8", newline=""):
        ln = ln.rstrip("\n")
        if ln:
            r, t = ln.split("\t", 1); d[r] = t
    return d
RP, SB = load_g("Acts_rp.txt"), load_g("Acts_sbl.txt")
web, ch, v, fnonly = {}, 0, None, set()
for ln in open(os.path.join(A, "Acts_web_clean.txt"), encoding="utf-8", newline=""):
    ln = ln.rstrip("\n")
    m = re.match(r"===== ACTS (\d+) =====$", ln)
    if m: ch, v = int(m.group(1)), None; continue
    m = re.match(r"\[v\] (\d+)(.*)$", ln)
    if m:
        v = "Acts.%d.%s" % (ch, m.group(1))
        if m.group(2).strip() == "[fn]": fnonly.add(v); v = None; continue
        web[v] = m.group(2); continue
    if v and ln.strip(): web[v] += " " + ln
J = lambda fn: json.load(open(os.path.join(A, fn), encoding="utf-8"))
res = {}
def put(k, val):
    res[k] = val; print(k, "=>", json.dumps(val, ensure_ascii=False)[:230])
def cv(r): _, c, vv = r.split("."); return int(c), int(vv)
# ---- section 5: rule premises
for nm, d in (("RP", RP), ("SBL", SB), ("WEB", web)):
    cs = [cv(r) for r in d]
    put("R.range." + nm, {"verses": len(d), "max_ch": max(c for c, _ in cs), "min_v": min(x for _, x in cs), "chapters": len({c for c, _ in cs})})
put("R.web_fn_only_markers", sorted(fnonly, key=cv))
W, R_, S = set(web), set(RP), set(SB)
put("R.sets", {"RP-WEB": sorted(R_ - W, key=cv), "WEB-RP": sorted(W - R_, key=cv), "WEB-SBL": sorted(W - S, key=cv), "SBL-WEB": sorted(S - W, key=cv)})
put("R.acts_lib_sets_eq_files", {"WEB": set(map(str, AL.WEB_VERSES)) == W if all(isinstance(x, str) for x in AL.WEB_VERSES) else "non-str members", "RP_len": len(AL.RP_VERSES), "SBL_len": len(AL.SBL_VERSES)})
gk = re.compile(r"[\u0370-\u03FF\u1F00-\u1FFF]")
put("R.greek_every_verse", {"RP_without_greek": [r for r, t in RP.items() if not gk.search(t)], "SBL_without_greek": [r for r, t in SB.items() if not gk.search(t)]})
rpbad = collections.Counter(c for t in RP.values() for c in t if c in "\u2e00\u2e01\u2e02\u2e03\u27e6\u27e7\u037e\u00b6")
put("R.rp_marks_absent", dict(rpbad))
OM = J("web_greek_offset_map.json")
offs = collections.Counter()
def walk(o, p=""):
    if isinstance(o, dict):
        for k, x in o.items(): yield from walk(x, p + "/" + k)
    elif isinstance(o, list):
        for i, x in enumerate(o): yield from walk(x, p + "/" + str(i))
    else: yield p, o
for p, x in walk(OM):
    if re.search(r"offset", p.split("/")[-1]) : offs[(p.split("/")[-1], json.dumps(x))] += 1
put("R.offset_values", {"%s=%s" % k: n for k, n in offs.items()})
faces = {}
for fn in ("verse_inventory.json", "pmarks_Acts.json", "acts_device_inventory.json", "web_greek_offset_map.json", "web_greek_verse_check.json"):
    for p, x in walk(J(fn)):
        if re.search(r"(?i)face", p.split("/")[-1]) and not isinstance(x, (list, dict)):
            faces.setdefault(fn, []).append("%s=%s" % (p, str(x)[:60]))
put("R.face_fields", {k: v_[:4] for k, v_ in faces.items()})
PM = J("pmarks_Acts.json")
sv = PM.get("sbl_variant_sites")
refs = set(re.findall(r"Acts\.\d+\.\d+", json.dumps(sv))) if sv is not None else set()
signed = {r for r, t in SB.items() if re.search("[\u2e00-\u2e03]", t)}
put("R.sign_sites_eq_bytes", {"pmarks_refs": len(refs), "bytes_signed": len(signed), "only_pmarks": sorted(refs - signed, key=cv)[:5], "only_bytes": sorted(signed - refs, key=cv)[:5], "type": type(sv).__name__})
DI = J("acts_device_inventory.json")
csc = DI.get("citation_sweep_constants", {})
fam = sorted(k[:-6] for k in csc if k.endswith("_PAIRS") and not k.endswith("_SBL_ONLY_PAIRS"))
named = ["RESURRECTION_KERYGMA", "VISION", "ANGEL", "CITATION", "GROWTH_NOTICE", "NARRATIVE_TRANSITION", "SPEECH_ADDRESS", "SPIRIT_FILLING", "SUMMARY_NOTICE", "WITNESS"]
put("R.pairs_families", {"n": len(fam), "eq_named_10": fam == sorted(named), "fam": fam})
cand = [k for k in csc if re.search(r"(?i)claim|candidate", k)]
put("R.claim_arm_keys", {k: csc[k] for k in cand})
put("R.top_keys_absent", {k: (k in DI) for k in ("year_word_but_not_a_dateline", "calendar_dates_not_datelines", "month_or_day_word_not_a_date", "month_or_day_substring_artifacts")})
at = DI.get("attribution", {})
put("R.attribution_lines", {k: (isinstance(at.get(k), str) and bool(at.get(k).strip())) for k in ("greek", "english")} if isinstance(at, dict) else "no attribution dict")
SR = json.dumps(J("acts_stage_report.json"))
put("R.stage_two_rp_files", {"ACT.csv": "ACT.csv" in SR, "ACT24.csv": "ACT24.csv" in SR})
RD = json.load(open(os.path.join(A, "acts_start_readiness.v1.json"), encoding="utf-8"))
st = RD["already_settled_for_acts"]
put("R.readiness", {"connections": st["track"]["scores"]["connections"], "floor": st["lens_requirement_under_OW19"]["floor"], "one_voice": "one voice" in st["lens_requirement_under_OW19"]["third_lens"]})
# ---- section 6: provenance re-measures (skeleton level)
w = lambda d, r: SK(d[r]).split()
def diff(r):
    a, b = w(RP, r), w(SB, r)
    ca, cb = collections.Counter(a), collections.Counter(b)
    return {"rp_n": len(a), "sbl_n": len(b), "rp_only": list((ca - cb).elements())[:8], "sbl_only": list((cb - ca).elements())[:8], "same_multiset": ca == cb, "equal": a == b}
put("P.4:25", {"rp_len": len(SK(RP["Acts.4.25"])), "sbl_len": len(SK(SB["Acts.4.25"])), "rp_open": w(RP, "Acts.4.25")[:7], "sbl_open": w(SB, "Acts.4.25")[:9]})
for key in ("ποδασ των αποστολων",):
    put("P.apostles_feet", {"RP": [r for r in RP if key in SK(RP[r])], "SBL": [r for r in SB if key in SK(SB[r])], "key": key})
for r in ("Acts.7.14", "Acts.7.16", "Acts.7.43", "Acts.9.7", "Acts.22.9", "Acts.13.48", "Acts.16.6", "Acts.16.7", "Acts.20.28", "Acts.26.28", "Acts.27.14", "Acts.28.16", "Acts.15.18"):
    put("P." + r, diff(r))
put("P.13:32/33", {"rp_32_end": w(RP, "Acts.13.32")[-4:], "sbl_32_end": w(SB, "Acts.13.32")[-4:], "rp_33_open": w(RP, "Acts.13.33")[:4], "sbl_33_open": w(SB, "Acts.13.33")[:4], "concat_equal": w(RP, "Acts.13.32") + w(RP, "Acts.13.33") == w(SB, "Acts.13.32") + w(SB, "Acts.13.33")})
put("P.15:17_end_chars", {"rp": RP["Acts.15.17"][-12:], "sbl": SB["Acts.15.17"][-12:], "rp18": RP["Acts.15.18"][:40], "sbl18": SB["Acts.15.18"][:40]})
put("P.17:26_blood", {"rp": "αιματοσ" in SK(RP["Acts.17.26"]), "sbl": "αιματοσ" in SK(SB["Acts.17.26"])})
put("P.28:29", {"rp": "Acts.28.29" in RP, "sbl": "Acts.28.29" in SB, "web": "Acts.28.29" in web})
put("P.28:31_growth", {"ηυξανεν": "ηυξανεν" in SK(RP["Acts.28.31"]), "λογοσ": "λογοσ" in SK(RP["Acts.28.31"])})
put("P.16:16_open", {"rp": w(RP, "Acts.16.16")[:2], "sbl": w(SB, "Acts.16.16")[:2]})
put("P.διασωθ", {r: [x for x in w(RP, r) if x.startswith("διασωθ")] for r in ("Acts.27.44", "Acts.28.1")})
put("P.growth_notices", {r: ("λογοσ" in w(RP, r), "ηυξανεν" in w(RP, r)) for r in ("Acts.6.7", "Acts.12.24", "Acts.19.20")})
ws = lambda q: sorted([r for r, t in web.items() if q in t.lower()], key=cv)
put("P.web_sweeps", {"saul, saul": ws("saul, saul"), "kill and eat": ws("kill and eat"), "6:3 seven": "seven" in web["Acts.6.3"].lower(), "1:3 forty": "forty" in web["Acts.1.3"].lower(), "19:7 twelve": "twelve" in web["Acts.19.7"].lower()})
K = os.path.join(A, "toolkit_review", "k1_e1")
pm = json.load(open(os.path.join(K, "k1_strategy.json"), encoding="utf-8"))["provenance_measures"]
print("K1 provenance_measures (for comparison only):")
for k, x in pm.items():
    print("  K1", k, "=>", json.dumps(x, ensure_ascii=False)[:150])
json.dump(res, open(os.path.join(OUT, "k1c_rules.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
print("WROTE k1c_rules.json keys", len(res))
