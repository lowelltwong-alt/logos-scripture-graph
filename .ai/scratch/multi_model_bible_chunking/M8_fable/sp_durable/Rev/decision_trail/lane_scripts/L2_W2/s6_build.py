import json, re, sys, os, hashlib, subprocess, importlib.util, copy
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W2"
WK = OUT + "\\work"
spec = importlib.util.spec_from_file_location("rev_lib", SP + r"\Rev\tools\rev_lib.py")
rev_lib = importlib.util.module_from_spec(spec); sys.modules["rev_lib"] = rev_lib; spec.loader.exec_module(rev_lib)
skel = getattr(rev_lib, "skeleton", None) or sys.modules["greek_lib"].skeleton
Wt = rev_lib.load_witnesses(); RP, SBL = Wt["rp"], Wt["sbl"]
ORDER = sorted(RP.keys())
rows_bytes = open(WK + r"\W2_rows.jsonl", "rb").read()
ROWS_SHA = hashlib.sha256(rows_bytes).hexdigest()
rows = [json.loads(l) for l in rows_bytes.decode("utf-8").split("\n") if l.strip()]
R = {r["decision_id"]: r for r in rows}
pm = json.load(open(SP + r"\Rev\pmarks_Rev.json", encoding="utf-8"))
dev = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
dep = json.load(open(SP + r"\Rev\rev_web_departures.v1.json", encoding="utf-8"))
pins = json.load(open(WK + r"\pins.json", encoding="utf-8"))
EXT_SHA = [v for k, v in pins.items() if k.endswith("W2_word_study.v1.jsonl")][0]
words = {}; byverse = {}; lem = {}
with open(SP + r"\Rev\review\extracts\W2_word_study.v1.jsonl", encoding="utf-8") as f:
    for i, line in enumerate(f):
        if i == 0: continue
        o = json.loads(line)
        if "token" in o:
            words[o["id"]] = o; byverse.setdefault((o["witness"], o["ref"]), []).append(o)
        else:
            lem[o["key"]] = o
def k(r):
    m = re.match(r"Rev\.(\d+)\.(\d+)$", r); return (int(m.group(1)), int(m.group(2)))
def vs(c, v): return "%d:%d" % (c, v)
def span_verses(sp):
    a, b = sp.split("-"); a, b = k(a), k(b); return [x for x in ORDER if a <= x <= b]
def sl(wit, c, v, i, j=None):
    src = SBL if wit == "sbl" else RP
    t = src[(c, v)].split(" ")
    j = i + 1 if j is None else j
    s = " ".join(t[i:j]).rstrip(",.;\u00b7")
    assert s and s in src[(c, v)], (wit, c, v, i, j)
    return s
def dsum(i):
    o = words[i]; v = o["parse_decoded"].get("value")
    return "/".join(str(v[x]) for x in v) if isinstance(v, dict) else "not decoded (%s)" % o["parse_decoded"].get("tier")
def LR(ids):
    out = []
    for i in ids:
        o = words[i]
        out.append({"row": i, "field": "parse_code = %s; parse_decoded = %s" % (o["parse_code"]["value"], dsum(i)),
                    "tier": str(o["parse_decoded"].get("tier")), "src": str(o["parse_decoded"].get("src") or o["parse_code"].get("src"))})
    return out
def LEMR(key, lx="tbesg"):
    e = lem[key]["lexicon"][lx][0]
    cols = e["text"].split("\t")
    return {"row": key, "field": "lexicon.%s entry under link key %s; gloss column reads: %s" % (lx, e["key"], cols[6].strip()), "tier": e["tier"], "src": e["src"]}
def twin(i):
    return words[i]["twin"]["value"]
def tokq(ref, q, wit="rp"):
    c = [o["id"] for o in byverse[(wit, ref)] if skel(o["token"]).strip() == skel(q).strip()]
    assert c, (ref, q); return c[-1]
def claim(rid, field, pat):
    val = R[rid][field]
    items = val if isinstance(val, list) else [val]
    for s in items:
        m = re.search(pat, s)
        if m: return {"field": field, "text": m.group(0)}
    raise AssertionError((rid, field, pat))
def has(ids, word):
    return all(word in dsum(i).lower() for i in ids)
G = "[\u2e00-\u2e05]?[\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f\u2019\u02bc]*[\u0370-\u03ff\u1f00-\u1fff][\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f\u2019\u02bc]*"
RUN = re.compile(G + "(?:[,\u00b7.;]? " + G + ")*")
REFP = re.compile(r"\s*\((rp|sbl|web):Rev\.(\d+)\.(\d+)\)")
LEAD = re.compile(r"^(rp|sbl|web):Rev\.(\d+)\.(\d+)(?:-Rev\.(\d+)\.(\d+))?")
SIG = "\u2e00\u2e01\u2e02\u2e03\u2e04\u2e05"
def disclose_test(q, c, v):
    qs = skel(q).split(); flat = []; inside = False
    for t in SBL[(c, v)].split(" "):
        hs = any(ch in SIG for ch in t); st = inside or hs
        if "\u2e02" in t or "\u2e04" in t: inside = True
        if "\u2e03" in t or "\u2e05" in t: inside = False
        for part in skel(t).split(): flat.append((part, st))
    n = len(qs)
    for i in range(len(flat) - n + 1):
        if [x[0] for x in flat[i:i + n]] == qs:
            return True, any(x[1] for x in flat[i:i + n])
    return False, False
DIFF = set(k(r) for r in pm["rp_sbl_differences"]); SIGNV = set(k(r) for r in pm["sbl_variant_sites"] if r != "Rev.12.18")
STARTS = set(k(r) for r in pm["rp_paragraph_starts"]); MID = {k(r): o for r, o in pm["rp_paragraph_midverse_offsets"].items()}
FN = set(k(r) for r in pm["web_footnote_verses"])
csc = dev["citation_sweep_constants"]
def pairs(f): return set(tuple(x) for x in csc[f + "_PAIRS"])
def greek_stats(r):
    n = 0; nf = 0; duty = []; signed_nodiff = []
    seen = set()
    fl = []
    for f, val in r.items():
        if isinstance(val, str): fl.append((f, val))
        elif isinstance(val, list): fl += [(f, x) for x in val if isinstance(x, str)]
    for f, s in fl:
        lead = LEAD.match(s) if f == "boundary_evidence_refs" else None
        for m in RUN.finditer(s):
            q = m.group(0); n += 1; rm = REFP.match(s, m.end())
            if rm: wit = rm.group(1); vv = [(int(rm.group(2)), int(rm.group(3)))]
            elif lead:
                wit = lead.group(1); a = (int(lead.group(2)), int(lead.group(3))); b = (int(lead.group(4)), int(lead.group(5))) if lead.group(4) else a
                vv = [x for x in ORDER if a <= x <= b]
            else: wit, vv = None, []
            src = SBL if wit == "sbl" else RP
            hit = [x for x in vv if q in src.get(x, "")]
            if not hit: nf += 1; continue
            if wit == "rp" and (q, hit[0]) not in seen:
                seen.add((q, hit[0])); cont, sg = disclose_test(q, *hit[0])
                disc = ("sbl:Rev.%d.%d" % hit[0]) in json.dumps(r, ensure_ascii=False)
                if hit[0] in DIFF and (not cont or sg): duty.append((vs(*hit[0]), cont, sg, disc))
                elif sg: signed_nodiff.append(vs(*hit[0]))
    return n, nf, duty, signed_nodiff
# ---------- greek slices used in my own prose (all copied by sl)
g_on1 = sl("rp", 2, 1, 0, 2); g_end120 = sl("rp", 1, 20, len(RP[(1, 20)].split(" ")) - 3, len(RP[(1, 20)].split(" ")))
g_kai = {v: sl("rp", v[0], v[1], 0, 3) for v in [(2, 8), (2, 12), (2, 18), (3, 1), (3, 7), (3, 14)]}
g_hear = {v: sl("rp", v[0], v[1], 0, 4) for v in [(2, 7), (2, 11), (2, 17), (2, 29), (3, 6), (3, 13), (3, 22)]}
g_224 = sl("rp", 2, 24, 0, 3); g_223a = sl("rp", 2, 23, 22); g_223b = sl("rp", 2, 23, 27); g_220 = sl("rp", 2, 20, 3)
g_41 = sl("rp", 4, 1, 0, 3); g_210a = sl("rp", 2, 10, 0, 2); g_210b = sl("rp", 2, 10, 22)
g_25rp = sl("rp", 2, 5, 14, 17); g_25sbl = sl("sbl", 2, 5, 14, 16); g_216 = sl("rp", 2, 16, 5, 8)
cs = dev["formulae"]["coming_soon_any"]
d25 = [d for d in cs["witness_disagreements"] if d["verse"] == "Rev.2.5"][0]
assert d25["rp"] is True and d25["sbl"] is False and d25["rp_quote"] == g_25rp
assert skel(g_25sbl) == skel(sl("rp", 2, 5, 14, 16)) and skel(g_216) == skel(g_25rp)
assert "Rev.2.16" in cs["verses_sbl"] and "Rev.2.5" not in cs["verses_sbl"]
assert words["rp:Rev.2.23:22"]["token"] == g_223a and words["rp:Rev.2.20:3"]["token"] == g_220
mte = dev["formulae"]["meta_tauta_eidon"]
person_in_inventory = bool(re.search(r"first.person|1st|1sg", json.dumps(mte, ensure_ascii=False), re.I))
# ---------- findings
F = []
def add(row_id, field, kind, tier, evidence, corr=None, why=None):
    fid = "L2-W2-%03d" % (len(F) + 1)
    d = {"id": fid, "row_id": row_id, "field": field, "kind": kind, "tier": tier, "evidence": evidence, "exact_correction": corr}
    if corr is None: d["no_correction_reason"] = why
    else:
        cur = R[row_id][field]
        if isinstance(cur, str): assert cur.count(corr["old"]) == 1, fid
        else: assert cur == corr["old"], fid
    F.append(d); return fid
r1 = R["W2-001"]; old = r1["boundary_evidence_refs"]; ix = [i for i, s in enumerate(old) if s.startswith("rp:Rev.2.5 ")][0]
new = old[:ix + 1] + ["sbl:Rev.2.5 [DISCLOSURE-note] SBLGNT reads %s at a sign, where the inventory lists COMING_SOON at 2:5 as an RP hit that SBLGNT lacks, per Rev_sbl.txt and rev_device_inventory.json (EXTRACTED)" % g_25sbl] + old[ix + 1:]
f1 = add("W2-001", "boundary_evidence_refs", "CONCERN", "row",
    ["rev_device_inventory.json formulae.coming_soon_any.witness_disagreements: verse Rev.2.5, rp true, sbl false, rp_quote '%s'; count_rp %d, count_sbl %d (read by s6_build.py)" % (g_25rp, cs["count_rp"], cs["count_sbl"]),
     "Rev_rp.txt Rev.2.5 words 14-16: '%s'. Rev_sbl.txt Rev.2.5 words 14-15: '%s', then the next clause; the adverb RP prints is not in SBLGNT's verse (sliced by s6_build.py)." % (g_25rp, g_25sbl),
     "The row's entry '%s' and its signal 'COMING_SOON 2:5' name the device with no SBLGNT disclosure; the inventory's own usage line asks that a hit on which the witnesses disagree be quoted from RP with the SBLGNT reading disclosed. 2:5 is in pmarks_Rev.json rp_sbl_differences and sbl_variant_sites." % old[ix]],
    {"field": "boundary_evidence_refs", "old": old, "new": new})
f2 = add("W2-001", "strongest_rejected_alternative", "CONCERN", "tier",
    ["The sentence ending '(rp:Rev.2.4) (INFERRED)' reports a witness reading; s4_analyse.py found its Greek run as an exact substring of Rev_rp.txt Rev.2.4, so the reading is EXTRACTED from Rev_rp.txt (strategy section 8 rule 3). Row W2-003 tiers the same kind of sentence 'per Rev_rp.txt and Rev_sbl.txt (EXTRACTED)'."],
    {"field": "strongest_rejected_alternative", "old": "(rp:Rev.2.4) (INFERRED)", "new": "(rp:Rev.2.4), per Rev_rp.txt (EXTRACTED)"})
f3 = add("W2-002", "strongest_rejected_alternative", "CONCERN", "wording",
    ["The rival at 2:9/2:10 is rejected 'because each half would hold two verses'; strategy section 8 rule 14 reads 'Length and balance are never reasons', and its Granularity paragraph reads 'length and balance license nothing' (book_strategy_Rev.md, read by s5_layer.py).",
     "Rev_rp.txt Rev.2.10 opens '%s' with no connective, and word 22 is '%s'; the layer parses rp:Rev.2.10:1 as %s and rp:Rev.2.10:22 as %s (REPORTED, C:TEGMC). These Greek signals at the rival seam are not named in the row; the row's other sentence there (no device family at the head of 2:10) stands on the inventory." % (g_210a, g_210b, dsum("rp:Rev.2.10:1"), dsum("rp:Rev.2.10:22"))],
    None, "The remedy is a new reason for rejecting the rival, which is prose of judgment the bytes do not dictate; the Greek facts above are offered as its material.")
r3 = R["W2-003"]; old3 = r3["observed_substrate_signals"]; i3 = old3.index("REPENT 2:16")
f4 = add("W2-003", "observed_substrate_signals", "CONCERN", "wording",
    ["rev_device_inventory.json citation_sweep_constants.COMING_SOON_PAIRS holds [2, 16]; formulae.coming_soon_any verses_sbl holds Rev.2.16 too. Rev_rp.txt Rev.2.16 words 5-7: '%s' (sliced by s6_build.py)." % g_216,
     "The row's signals and refs name no COMING_SOON at 2:16, while W2-001 lists 'COMING_SOON 2:5' and W2-007 'COMING_SOON 3:11' (s4_analyse.py: the one inventory pair of the armed letter families inside any row's span that its signals omit)."],
    {"field": "observed_substrate_signals", "old": old3, "new": old3[:i3 + 1] + ["COMING_SOON 2:16"] + old3[i3 + 1:]})
f5 = add("W2-004", "boundary_rationale", "CONCERN", "row",
    ["Rev_rp.txt Rev.2.23 words 22 and 27 are '%s' and '%s': layer rp:Rev.2.23:22 %s, rp:Rev.2.23:27 %s; twins sbl:Rev.2.23:22 %s, sbl:Rev.2.23:27 %s (all REPORTED). The last second-person form before them in the charge is rp:Rev.2.20:3 '%s', %s." % (g_223a, g_223b, dsum("rp:Rev.2.23:22"), dsum("rp:Rev.2.23:27"), dsum("sbl:Rev.2.23:22"), dsum("sbl:Rev.2.23:27"), g_220, dsum("rp:Rev.2.20:3")),
     "So the plural address already stands in 2:23, in the clause the row itself quotes as its close; what 2:24 adds is '%s' (rp:Rev.2.24:1 %s) and the dative phrase naming a group. The row's 'change of addressee' at 2:24 is a narrowing to a named group, not the first plural address; the seam is inside one speech and the row says so. W2-005 states the same onset." % (g_224, dsum("rp:Rev.2.24:1"))],
    None, "The row may stand; the remedy, if the BOSS wants one, is a sentence of the writer's own disclosing that the plural address begins in 2:23, and both rows already send this seam to the end review.")
f6 = add("W2-007", "strongest_rejected_alternative", "CONCERN", "tier",
    ["The sentence ending '(rp:Rev.3.11) (INFERRED)' reports a witness reading; s4_analyse.py found its Greek run as an exact substring of Rev_rp.txt Rev.3.11, so the reading is EXTRACTED from Rev_rp.txt (strategy section 8 rule 3)."],
    {"field": "strongest_rejected_alternative", "old": "(rp:Rev.3.11) (INFERRED)", "new": "(rp:Rev.3.11), per Rev_rp.txt (EXTRACTED)"})
f7 = None
if not person_in_inventory:
    r8 = R["W2-008"]; old8 = r8["boundary_evidence_refs"]; i8 = [i for i, s in enumerate(old8) if s.startswith("rp:Rev.4.1 ")][0]
    assert ", a first-person narrative verb, per rev_device_inventory.json (EXTRACTED)" in old8[i8]
    new8 = list(old8); new8[i8] = old8[i8].replace(", a first-person narrative verb, per rev_device_inventory.json (EXTRACTED)", ", per rev_device_inventory.json (EXTRACTED); the verb is read as a first-person narrative verb (INFERRED)")
    f7 = add("W2-008", "boundary_evidence_refs", "DEFECT", "tier",
        ["The entry at rp:Rev.4.1 tags 'a first-person narrative verb' as per rev_device_inventory.json (EXTRACTED). The inventory's formulae.meta_tauta_eidon entry carries no person label: a search of the whole entry for first-person, 1st or 1sg found nothing (s6_build.py); its gloss is '%s' and nothing more." % mte["gloss"],
         "Strategy section 8 rule 3: a grammatical label is the writer's reading and is INFERRED. The row's own boundary_rationale tiers the same label INFERRED. Rev.4.1 lies outside the W2 word-study extract, so the layer neither supports nor contradicts the label here (UNAVAILABLE)."],
        {"field": "boundary_evidence_refs", "old": old8, "new": new8})
# ---------- corrected copy and tool runs
crow = copy.deepcopy(rows)
for fd in F:
    c = fd["exact_correction"]
    if not c: continue
    r = [x for x in crow if x["decision_id"] == fd["row_id"]][0]
    if isinstance(r[c["field"]], str): r[c["field"]] = r[c["field"]].replace(c["old"], c["new"])
    else: r[c["field"]] = c["new"]
CP = WK + r"\W2_rows_corrected.jsonl"
with open(CP, "w", encoding="utf-8", newline="\n") as f:
    for r in crow: f.write(json.dumps(r, ensure_ascii=False) + "\n")
env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1", PYTHONIOENCODING="utf-8")
def run(tool, args):
    p = subprocess.run([sys.executable, "-B", tool] + args, capture_output=True, text=True, encoding="utf-8", env=env, cwd=WK)
    return p.returncode, p.stdout
def jtail(txt):
    i = txt.find("{"); return json.loads(txt[i:])
T = SP + "\\Rev\\tools\\"
tool_runs = []
st = jtail(open(WK + r"\tool_suite.txt", encoding="utf-8").read())
tool_runs.append({"tool": "run_validator_suite.py", "args": "work/W2_rows.jsonl (private copy at the pinned digest)", "rc": 0, "result": "hard_status %s; triage_flags %d; dead_members %s; per_check %s" % (st["hard_status"], st["triage_flags"], st["dead_members"], json.dumps(st["per_check"]))})
tt = jtail(open(WK + r"\tool_tiling.txt", encoding="utf-8").read())
tool_runs.append({"tool": "check_tiling.py", "args": "work/W2_rows.jsonl --range Rev.2.1-Rev.3.22", "rc": 0, "result": "status %s; verses_expected %d; verses_covered %d; decisions %d; problems %d" % (tt["status"], tt["verses_expected"], tt["verses_covered"], tt["decisions"], len(tt["problems"]))})
tc = jtail(open(WK + r"\tool_cit.txt", encoding="utf-8").read())
tool_runs.append({"tool": "citation_sweep.py", "args": "work/W2_rows.jsonl", "rc": 0, "result": "status %s; problems %d; nfd_degraded %d; sbl_sigla_stripped %d; zone_ref_warns %d" % (tc["status"], len(tc["problems"]), tc["nfd_degraded_count"], tc["sbl_sigla_stripped_count"], tc["zone_ref_warn_count"])})
tm = jtail(open(WK + r"\tool_marks.txt", encoding="utf-8").read())
tool_runs.append({"tool": "check_marks.py", "args": "work/W2_rows.jsonl", "rc": 0, "result": "status %s; rows_checked %d; rows_citing_marks %d; flag_count %d; warn_count %d" % (tm["status"], tm["rows_checked"], tm["rows_citing_marks"], tm["flag_count"], tm["warn_count"])})
tp = jtail(open(WK + r"\tool_part.txt", encoding="utf-8").read())
tool_runs.append({"tool": "_validate_writer_part_rev.py", "args": "work/W2_rows.jsonl --part W2", "rc": 0, "result": "verdict %s; tiling %s; problems %d; warnings %d (all of the class 'a decimal number ... (T3B-2) [refs entry: hand-inspect]': %s)" % (tp["verdict"], tp["tiling"], len(tp["problems"]), len(tp["warnings"]), all("T3B-2" in w for w in tp["warnings"]))})
rc, o = run(T + "run_validator_suite.py", [CP]); sc = jtail(o)
tool_runs.append({"tool": "run_validator_suite.py", "args": "work/W2_rows_corrected.jsonl (the rows with this lane's exact_corrections applied; a test of the corrections, not a landing)", "rc": rc, "result": "hard_status %s; triage_flags %d; per_check %s" % (sc["hard_status"], sc["triage_flags"], json.dumps(sc["per_check"]))})
rc2, o2 = run(SP + r"\Rev\writer_lanes\_validate_writer_part_rev.py", [CP, "--part", "W2"]); pc = jtail(o2)
tool_runs.append({"tool": "_validate_writer_part_rev.py", "args": "work/W2_rows_corrected.jsonl --part W2", "rc": rc2, "result": "verdict %s; problems %d; warnings %d" % (pc["verdict"], len(pc["problems"]), len(pc["warnings"]))})
rc3, o3 = run(T + "check_marks.py", [CP]); mc = jtail(o3)
tool_runs.append({"tool": "check_marks.py", "args": "work/W2_rows_corrected.jsonl", "rc": rc3, "result": "status %s; flag_count %d" % (mc["status"], mc["flag_count"])})
for nm, a in (("s1_setup.py", "26 pinned inputs hashed; rows copied to work/"), ("s4_analyse.py", "Greek runs, marks, signs, differences, devices, departures, plan, seam texts"), ("s5_layer.py", "word and lemma rows of the extract; twin parse comparison; strategy excerpts"), ("s6_build.py", "findings, corrections test, deliverable, collation")):
    tool_runs.append({"tool": nm, "args": a, "rc": 0, "result": "ran to the end; see the checks and greek_collation that cite it"})
rep = json.load(open(WK + r"\W2_rows.jsonl.validator_report.json", encoding="utf-8"))
print("REPORT KEYS", list(rep.keys()))
def find_reg(o, path=""):
    if isinstance(o, dict):
        for kk, v in o.items():
            if "register" in kk.lower(): print("REG", path + "/" + kk, json.dumps(v, ensure_ascii=False)[:1500])
            else: find_reg(v, path + "/" + kk)
find_reg(rep)
# ---------- per-row records
dep_part = [d["ref"] for d in dep["departure_list"] if re.match(r"Rev\.[23]\.", d["ref"])]
fam7 = {f: sorted(x for x in pairs(f) if x[0] in (2, 3)) for f in ("LETTER_OPENING", "TADE_LEGEI", "OIDA", "VICTOR", "HEARING", "ALLA_ECHO", "REPENT", "COMING_SOON")}
step4 = {
 "W2-001": "Onset 1:20/2:1: 1:20 ends '%s' and 2:1 opens '%s' with no connective in either witness, the one proclamation of the seven that opens without the conjunction; the commission verb is rp:Rev.2.1:6 (%s, REPORTED). The Greek bears the seam by the formula alone, inside continuous speech, as the row says. Close 2:7/2:8: 2:7 opens '%s' and 2:8 opens '%s'; the Greek bears it from both sides." % (g_end120, g_on1, dsum("rp:Rev.2.1:6"), g_hear[(2, 7)], g_kai[(2, 8)]),
 "W2-002": "Onset 2:7/2:8: 2:8 opens '%s' in both witnesses (SBLGNT with a sign before the article); 2:7 opens '%s' and ends with the victor promise. Close 2:11/2:12: 2:11 opens '%s'; 2:12 opens '%s'. The Greek bears both seams." % (g_kai[(2, 8)], g_hear[(2, 7)], g_hear[(2, 11)], g_kai[(2, 12)]),
 "W2-003": "Onset 2:11/2:12: 2:12 opens '%s' (the witnesses agree; no sign in 2:12); 2:11 opens '%s'. Close 2:17/2:18: 2:17 opens '%s'; 2:18 opens '%s'. The Greek bears both seams." % (g_kai[(2, 12)], g_hear[(2, 11)], g_hear[(2, 17)], g_kai[(2, 18)]),
 "W2-004": "Onset 2:17/2:18: 2:18 opens '%s'; 2:17 opens '%s'. The Greek bears it. Close 2:23/2:24: 2:24 opens '%s' (rp:Rev.2.24:1 %s) with a dative plural phrase in apposition; but 2:23 already addresses '%s' and '%s' in the plural, after the singular '%s' of 2:20, so the plural address does not begin at 2:24 (finding %s). The Greek gives the seam a particle and a named group and no closing formula; it is weaker than the six formula seams, as the row's medium confidence says." % (g_kai[(2, 18)], g_hear[(2, 17)], g_224, dsum("rp:Rev.2.24:1"), g_223a, g_223b, g_220, f5),
 "W2-005": "Onset 2:23/2:24: as for W2-004, '%s' with its particle and the dative plural phrase stands at the head of 2:24, and the plural address already stands in 2:23 (finding %s on W2-004). Close 2:29/3:1: 2:29 is the hearing formula whole ('%s' and its sequel, the same words in both witnesses); 3:1 opens '%s'. The Greek bears the close." % (g_224, f5, g_hear[(2, 29)], g_kai[(3, 1)]),
 "W2-006": "Onset 2:29/3:1: 3:1 opens '%s'; 2:29 opens '%s' and holds nothing else. Close 3:6/3:7: 3:6 opens '%s' and holds nothing else; 3:7 opens '%s'. The Greek bears both seams." % (g_kai[(3, 1)], g_hear[(2, 29)], g_hear[(3, 6)], g_kai[(3, 7)]),
 "W2-007": "Onset 3:6/3:7: 3:7 opens '%s'; 3:6 opens '%s'. Close 3:13/3:14: 3:13 opens '%s' and holds nothing else; 3:14 opens '%s'. The Greek bears both seams." % (g_kai[(3, 7)], g_hear[(3, 6)], g_hear[(3, 13)], g_kai[(3, 14)]),
 "W2-008": "Onset 3:13/3:14: 3:14 opens '%s'; 3:13 opens '%s'. Close 3:22/4:1: 3:22 opens '%s' and holds nothing else; 4:1 opens '%s' in both witnesses, with no connective. The Greek bears both seams; the person of the verb at 4:1 is a reading (finding %s)." % (g_kai[(3, 14)], g_hear[(3, 13)], g_hear[(3, 22)], g_41, f7),
}
step6 = {
 "W2-005": "rev_web_departures.v1.json lists Rev.2.27 (class translation_choice) inside this span, and its disclosure_line stands in device_notes byte for byte (s4_analyse.py). The row quotes RP at 2:27, discloses SBLGNT at 2:27 and 2:28 and the WEB wording at 2:27, and says the difference moves no seam: both verses lie inside the row. No WEB-only feature is offered as Greek evidence.",
 "W2-008": "No departure verse of rev_web_departures.v1.json lies in 3:14-3:22 or at 4:1 (its part entries: %s). The row quotes the WEB at 4:1 and 3:20 beside RP quotations of the same verses and argues from the Greek words; web_quotes is GREEN in the suite." % dep_part,
}
def lrec(cl, toks, lrows, verdict, fid=None):
    return {"claim": cl, "tokens": toks, "layer_rows": lrows, "verdict": verdict, "finding_id": fid}
LAY = {x: [] for x in R}
OUTSIDE = "outside the W2 extract (the extract holds Rev.2.1-Rev.3.22 only); not filled from memory"
LAY["W2-001"] = [
 lrec(claim("W2-001", "strongest_rejected_alternative", r"the writing command [^()]*\(rp:Rev\.1\.19\)"), [], [{"row": "word rows of Rev.1.19", "field": OUTSIDE, "tier": "UNAVAILABLE", "src": "W2_word_study.v1.jsonl header verse_range"}], "UNAVAILABLE"),
 lrec(claim("W2-001", "boundary_rationale", r"No narrative verb stands between that speech's opening and 4:1"), [], [{"row": "word rows of Rev.2.1-Rev.3.22", "field": "parse_decoded gives mood, tense and person per token and no category of narrative against quoted speech; Rev.1.17-1.20 and 4.1 are " + OUTSIDE, "tier": "UNAVAILABLE", "src": "W2_word_study.v1.jsonl"}], "UNAVAILABLE"),
]
i210 = ["rp:Rev.2.10:1", "rp:Rev.2.10:22"]; t210 = [twin(i) for i in i210]
LAY["W2-002"] = [lrec(claim("W2-002", "strongest_rejected_alternative", r"commands about coming suffering"), i210 + t210, LR(i210 + t210), "HOLDS" if has(i210 + t210, "imperative") else "CONFLICTS")]
i216 = tokq("Rev.2.16", sl("rp", 2, 16, 0))
LAY["W2-003"] = [lrec(claim("W2-003", "strongest_rejected_alternative", r"\(rp:Rev\.2\.16\), the call that answers it"), [i216, twin(i216)], LR([i216, twin(i216)]), "HOLDS" if has([i216, twin(i216)], "imperative") else "CONFLICTS")]
iad = ["rp:Rev.2.24:0", "rp:Rev.2.24:2", "rp:Rev.2.24:3", "rp:Rev.2.24:4"]; tad = [twin(i) for i in iad]
ad_ok = has(["rp:Rev.2.24:0", "rp:Rev.2.24:4", tad[0], tad[3]], "dative") and has(["rp:Rev.2.24:0", "rp:Rev.2.24:4", tad[0], tad[3]], "plural") and "1st" in dsum("rp:Rev.2.24:2").lower()
iun = ["rp:Rev.2.25:4", "rp:Rev.2.26:6"]; tun = [twin(i) for i in iun]
un_ok = lem["G0891"]["lexicon"]["tbesg"][0]["text"].split("\t")[6].strip() == "until" and all(words[i]["lexeme_keys"] == ["G0891"] for i in iun + tun)
LAY["W2-004"] = [
 lrec(claim("W2-004", "boundary_rationale", r"2:24 turns with [^()]*\(rp:Rev\.2\.24\) to new addressees"), iad + tad, LR(iad + tad), "HOLDS" if ad_ok else "CONFLICTS", f5),
 lrec(claim("W2-004", "boundary_evidence_refs", r"the until-phrases bind the two verses"), iun + tun, LR(iun + tun) + [LEMR("G0891")], "HOLDS" if un_ok else "CONFLICTS"),
]
LAY["W2-005"] = [
 lrec(claim("W2-005", "boundary_rationale", r"2:24 opens with the speech formula [^()]*\(rp:Rev\.2\.24\) and names new addressees"), iad + tad, LR(iad + tad), "HOLDS" if ad_ok else "CONFLICTS", f5),
 lrec(claim("W2-005", "boundary_evidence_refs", r"the until-phrases bind the two verses"), iun + tun, LR(iun + tun) + [LEMR("G0891")], "HOLDS" if un_ok else "CONFLICTS"),
 lrec(claim("W2-005", "device_notes", r"RP has a 3sg passive verb whose subject is the neuter-plural vessels of the simile"), ["rp:Rev.2.27:11", "rp:Rev.2.27:8", "sbl:Rev.2.27:8"], LR(["rp:Rev.2.27:11", "rp:Rev.2.27:8", "sbl:Rev.2.27:8"]),
      "HOLDS" if (has(["rp:Rev.2.27:11"], "passive") and has(["rp:Rev.2.27:11"], "3rd") and has(["rp:Rev.2.27:11"], "singular") and has(["rp:Rev.2.27:8", "sbl:Rev.2.27:8"], "neuter") and has(["rp:Rev.2.27:8", "sbl:Rev.2.27:8"], "plural")) else "CONFLICTS"),
 lrec(claim("W2-005", "device_notes", r"SBLGNT as RP in number \(another form of the verb, at a sign\)"), ["sbl:Rev.2.27:11", "rp:Rev.2.27:11"], LR(["sbl:Rev.2.27:11", "rp:Rev.2.27:11"]),
      "HOLDS" if (has(["sbl:Rev.2.27:11"], "3rd") and has(["sbl:Rev.2.27:11"], "singular") and words["sbl:Rev.2.27:11"]["token"] != words["rp:Rev.2.27:11"]["token"]) else "CONFLICTS"),
 lrec(claim("W2-005", "device_notes", r"RP and the WEB end the verse with a 1sg clause that SBLGNT prints at the head of its 2:28"), ["rp:Rev.2.27:14", "sbl:Rev.2.28:2"], LR(["rp:Rev.2.27:14", "sbl:Rev.2.28:2"]),
      "HOLDS" if (has(["rp:Rev.2.27:14", "sbl:Rev.2.28:2"], "1st") and has(["rp:Rev.2.27:14", "sbl:Rev.2.28:2"], "singular")) else "CONFLICTS"),
]
i33 = tokq("Rev.3.3", sl("rp", 3, 3, 9)); i34 = ["rp:Rev.3.4:2", "sbl:Rev.3.4:1"]
LAY["W2-006"] = [
 lrec(claim("W2-006", "strongest_rejected_alternative", r"the call to repent"), [i33, twin(i33)], LR([i33, twin(i33)]), "HOLDS" if has([i33, twin(i33)], "imperative") else "CONFLICTS"),
 lrec(claim("W2-006", "strongest_rejected_alternative", r"3:4 still speaks to the same assembly"), i34, LR(i34), "HOLDS" if (has(i34, "2nd") and has(i34, "singular")) else "CONFLICTS"),
]
i319 = tokq("Rev.3.19", sl("rp", 3, 19, 10)); iam = ["rp:Rev.3.14:10", "rp:Rev.3.14:11", "sbl:Rev.3.14:10", "sbl:Rev.3.14:11"]; itis = ["rp:Rev.3.20:8", twin("rp:Rev.3.20:8")]
LAY["W2-008"] = [
 lrec(claim("W2-008", "boundary_rationale", r"the speaker's self-designation [^()]*\(rp:Rev\.3\.14\)"), iam, LR(iam), "HOLDS" if (has(["rp:Rev.3.14:10", "sbl:Rev.3.14:10"], "nominative") and has(["rp:Rev.3.14:10", "sbl:Rev.3.14:10"], "masculine")) else "CONFLICTS"),
 lrec(claim("W2-008", "boundary_rationale", r"the first-person narrative verb of 4:1"), [], [{"row": "word rows of Rev.4.1", "field": OUTSIDE, "tier": "UNAVAILABLE", "src": "W2_word_study.v1.jsonl header verse_range"}], "UNAVAILABLE", f7),
 lrec(claim("W2-008", "boundary_evidence_refs", r"a first-person narrative verb, per rev_device_inventory\.json \(EXTRACTED\)"), [], [{"row": "word rows of Rev.4.1", "field": OUTSIDE, "tier": "UNAVAILABLE", "src": "W2_word_study.v1.jsonl header verse_range"}], "UNAVAILABLE", f7),
 lrec(claim("W2-008", "strongest_rejected_alternative", r"widen the address from the assembly to any hearer"), itis + ["rp:Rev.3.20:0", "sbl:Rev.3.20:0"], LR(itis + ["rp:Rev.3.20:0", "sbl:Rev.3.20:0"]) + [LEMR("G5100")], "HOLDS" if has(itis, "indefinite") or ("indefinite" in dsum(itis[0]).lower() and "indefinite" in lem["G5100"]["lexicon"]["tbesg"][0]["text"]) else "CONFLICTS"),
 lrec(claim("W2-008", "strongest_rejected_alternative", r"the call to repent that ends 3:19"), [i319, twin(i319)], LR([i319, twin(i319)]), "HOLDS" if has([i319, twin(i319)], "imperative") else "CONFLICTS"),
]
tiernote = {"W2-001": "Finding %s: a reading sliced from Rev_rp.txt at 2:4 is tiered INFERRED. " % f2, "W2-007": "Finding %s: a reading sliced from Rev_rp.txt at 3:11 is tiered INFERRED. " % f6, "W2-008": "Finding %s: a grammatical label at 4:1 stands under an EXTRACTED attribution to the inventory. " % f7}
rows_checked = []; items = []
for r in rows:
    rid = r["decision_id"]; sv = span_verses(r["span"]); n, nf, duty, sgn = greek_stats(r)
    nxt = ORDER[ORDER.index(sv[-1]) + 1]
    signs = [vs(*v) for v in sv if v in SIGNV]
    rowsigns = re.search(r"SBLGNT sign verses in this span: ([0-9:, ]+), per", r["device_notes"]).group(1).split(", ")
    fnv = [vs(*v) for v in sv if v in FN]; m = re.search(r"WEB footnote markers stand at ([0-9:, ]+) and", r["device_notes"]); rowfn = m.group(1).split(", ") if m else []
    starts = [vs(*v) for v in sv if v in STARTS]; mids = {vs(*v): MID[v] for v in sv if v in MID}
    mark_ok = all(("RP pilcrow at %s, verse-start" % s) in r["device_notes"] for s in starts) and all(("RP pilcrow at %s, mid-verse at recorded offset %d" % (s, o[0])) in r["device_notes"] for s, o in mids.items()) and ((("RP pilcrow at %s, verse-start" % vs(*nxt)) in r["device_notes"]) == (nxt in STARTS))
    devmiss = [(f, vs(*x)) for f, xs in fam7.items() for x in xs if x in sv and not any(s.startswith("%s %s" % (f, vs(*x))) for s in r["observed_substrate_signals"])]
    devbad = [s for s in r["observed_substrate_signals"] if re.match(r"[A-Z_]+ \d+:\d+", s) and (s.split()[0] + "_PAIRS") in csc and [int(x) for x in s.split()[1].split(":")] not in csc[s.split()[0] + "_PAIRS"]]
    lay = LAY[rid]
    checks = [
     {"step": "1 Splices", "result": "%d Greek runs in the row's string fields; %d failed byte collation against the verse each cites in Rev_rp.txt (or Rev_sbl.txt for an sbl: citation), span %s (s4_analyse.py, re-run in s6_build.py)." % (n, nf, r["span"])},
     {"step": "2 Witness differences", "result": "Sign verses of pmarks_Rev.json in the span: %s; the row lists %s (%s). RP quotations at a difference verse whose words meet a sign or are not contiguous in SBLGNT's skeleton: %s. RP quotations with a sign on a quoted word at a verse the witnesses do not differ in: %s (rule 10 asks only the bare location there, and the row lists it). %s" % (signs, rowsigns, "equal" if signs == rowsigns else "NOT equal", [{"verse": d[0], "contiguous_in_sbl": d[1], "sign_on_words": d[2], "sbl_token_in_row": d[3]} for d in duty] or "none", sorted(set(sgn)) or "none", ("Finding %s: the COMING_SOON hit claimed at 2:5 is RP's alone and SBLGNT's reading is not disclosed." % f1) if rid == "W2-001" else "Every duty listed is met by an sbl: entry of the row." if duty else "No disclosure duty arises.")},
     {"step": "3 Numbering and the standing clause", "result": "Span %s is written on the WEB face and tiles with its neighbours (check_tiling.py GREEN, 51 of 51 verses); citation_sweep.py REFS, TAIL REF and PROSE REF arms report 0 problems and 0 zone_ref_warns; the row holds neither 12:17 nor 13:1 and writes no token at 12:18, so rule 11 does not reach it." % r["span"]},
     {"step": "4 The seam in Greek, from both sides", "result": step4[rid]},
     {"step": "5 Marks in both directions", "result": "pmarks_Rev.json: RP verse-start pilcrows in the span %s; mid-verse pilcrows %s; verse after the row %s, RP verse-start pilcrow %s. Every one is stated in device_notes with its type and recorded offset: %s. WEB footnote verses in the span %s, row states %s (%s). check_marks.py GREEN, 0 flags. The recorded mid-verse offset is an offset in the RP body before pilcrow removal (pmarks note), not an index into Rev_rp.txt; see unresolved_uncertainty." % (starts or "none", mids or "none", vs(*nxt), nxt in STARTS, mark_ok, fnv or "none", rowfn or "none", "equal" if fnv == rowfn else "NOT equal")},
     {"step": "6 The versional face", "result": step6.get(rid, "No departure verse of rev_web_departures.v1.json lies in %s (its entries inside the part: %s); the row offers no WEB wording as evidence, and web_quotes is GREEN in the suite." % (r["span"], dep_part))},
     {"step": "7 Tiers on Greek claims", "result": "%sDevice signals against the inventory's pair sets: signals not in a pair set %s; pairs of the eight letter families inside the span that the signals omit %s%s. Counts and offsets the row gives are tiered EXTRACTED from pmarks_Rev.json and match it; judgments about a seam are tiered INFERRED." % (tiernote.get(rid, ""), devbad or "none", devmiss or "none", (" (finding %s)" % f4) if rid == "W2-003" else "")},
     {"step": "8 Layer re-check", "result": ("%d grammar, lemma or meaning claims re-checked against the W2 word-study extract: %s." % (len(lay), ", ".join("%s" % x["verdict"] for x in lay))) if lay else "The row makes no grammar, lemma or meaning claim: it names devices, quotes formulae and reports marks, and labels no form; layer_recheck is empty."},
    ]
    rec = {"row_id": rid, "checks": checks, "layer_recheck": lay}
    rows_checked.append(rec)
    items.append({"schema": "lane_item.v1", "reviewer_id": "L2_W2", "execution_id": "rev_review_l2_w2_a1#e1", "input_identities": {"W2_rows.jsonl": ROWS_SHA, "W2_word_study.v1.jsonl": EXT_SHA}, "unit": rec, "findings": [x for x in F if x["row_id"] == rid], "accepted": False})
with open(WK + r"\items.jsonl", "w", encoding="utf-8", newline="\n") as f:
    for i, it in enumerate(items):
        f.write(json.dumps(it, ensure_ascii=False) + "\n")
with open(WK + r"\cursor.json", "w", encoding="utf-8", newline="\n") as f:
    f.write(json.dumps({"next": "DONE", "saved": len(items)}) + "\n")
# ---------- target
open_ok = [r["decision_id"] for r in rows if span_verses(r["span"])[0] in pairs("LETTER_OPENING")]
close_ok = [r["decision_id"] for r in rows if span_verses(r["span"])[-1] in pairs("HEARING")]
target = {"target": "2:1-3:22 seven proclamations: the seven-part formula as the tier-1 seam law", "rows": [r["decision_id"] for r in rows], "follows_disposition": len(open_ok) == 7 and len(close_ok) == 7,
 "evidence": ["rev_device_inventory.json citation_sweep_constants, read by s6_build.py: rows whose first verse is a LETTER_OPENING pair: %s; rows whose last verse is a HEARING pair: %s. Each of P04 to P10 therefore has a first row opening at its commission verse and a last row ending at its hearing verse (C14); P07 is the one parent with two rows, W2-004 opening at 2:18 and W2-005 ending at 2:29." % (open_ok, close_ok),
  "Pair counts inside chapters 2 and 3: %s. Five families stand in all seven proclamations and ALLA_ECHO and REPENT in some, as the disposition says; COMING_SOON also stands in some." % {f: len(x) for f, x in fam7.items()},
  "Greek at the seven openings (Rev_rp.txt, sliced): 2:1 opens '%s' without a conjunction; the other six open '%s' and its like with the conjunction. The witnesses agree in these opening words; SBLGNT carries a sign before the article at 2:1, 2:8 and 2:18." % (g_on1, g_kai[(2, 8)]),
  "The one seam of the seven the strategy does not grade A is 1:20/2:1 (book_strategy_Rev.md parent table, P04, grade B; section 7 expects medium), and W2-001 carries confidence medium with the merge rival named. No row straddles a parent seam (check_tiling.py and the part validator GREEN)."]}
# ---------- end review
er = []
dis = []
for o in words.values():
    if o["witness"] == "rp" and o["twin"]["value"]:
        t = words[o["twin"]["value"]]
        if skel(o["token"]).strip() == skel(t["token"]).strip():
            a = o["parse_decoded"].get("value") or {}; b = t["parse_decoded"].get("value") or {}
            if isinstance(a, dict) and isinstance(b, dict):
                d = [x for x in ("case", "number", "gender") if x in a and x in b and str(a[x]).lower() != str(b[x]).lower()]
                if d: dis.append((o, t, d))
for o, t, d in dis:
    rid = [r["decision_id"] for r in rows if k(o["ref"]) in span_verses(r["span"])][0]
    er.append({"rule": "parse_disagreement", "row_id": rid, "tokens": [o["id"], t["id"]], "layer_rows": [o["id"], t["id"]],
      "what": "The same form at %s word %d is parsed %s (%s; Byzantine side, REPORTED, %s) and %s (%s; SBLGNT side, REPORTED, %s); they disagree in %s and this lane chooses neither. No claim of the row rests on the token." % (o["ref"], o["index"], o["parse_code"]["value"], dsum(o["id"]), o["parse_decoded"].get("src"), t["parse_code"]["value"], dsum(t["id"]), t["parse_decoded"].get("src"), ", ".join(d))})
unc = [
 {"what": "The mid-verse pilcrow offsets the rows repeat (41, 47, 48, 51, 48, 52, 50) are offsets in the RP body before pilcrow removal (pmarks_Rev.json rp_paragraph_midverse_note). Measured against Rev_rp.txt by s4_analyse.py, the offset falls exactly before the word after the commission at 2:1 and 3:1 and one character past its first letter at 2:8, 2:12, 2:18, 3:7 and 3:14, the five verses that also carry a verse-start pilcrow.", "why_it_matters": "The rows say 'recorded offset' and tier it EXTRACTED, which is accurate; a reader who uses the number as an index into Rev_rp.txt is off by one at five verses. Whether the rows should say which body the offset counts in is the BOSS's call; I filed no finding."},
 {"what": "At 2:27/2:28 a clause that RP and the WEB print at the end of 2:27 is printed by SBLGNT at the head of its 2:28 (W2-005 discloses it, with both quotations). web_greek_offset_map.json names two zones only, 12:18 and 13:1, and the toolkit says no verse moves.", "why_it_matters": "No verse moves, but a clause changes verse number between the witnesses inside W2-005. The row handles it by disclosure and keeps both verses in one row; whether the crosswalk or the strategy should name this site is outside this lane."},
 {"what": "Length as a reason. Beside finding %s (W2-002), W2-004 rejects the one-row rival because 'twelve verses exceed the nine-verse guidance' (with a second reason) and calls the guidance a 'nine-verse ceiling', and W2-005 rejects the merge 'as above the nine-verse guidance' alone. The strategy's Granularity paragraph says the range is guidance only and that length and balance license nothing; it also lets P07 take up to three rows." % f3, "why_it_matters": "This is the literary-form lens's ground, so I filed only the one case where a Greek signal at the rival seam goes unnamed. The BOSS may want the other two weighed under section 8 rule 14."},
 {"what": "Part-of-speech labels differ between the two parsing schemes on identical forms inside the rows' quotations (for example rp:Rev.2.25:4 %s against sbl:Rev.2.25:4 %s; rp:Rev.3.20:0 %s against sbl:Rev.3.20:0 %s, whose Strong's number is contested between G2400 and G3708)." % (dsum("rp:Rev.2.25:4"), dsum("sbl:Rev.2.25:4"), dsum("rp:Rev.3.20:0"), dsum("sbl:Rev.3.20:0")), "why_it_matters": "No harmonisation of the two schemes is staged, so I did not count these as parse disagreements and listed in end_review only same-form twins whose decoded case, number or gender differ (%d of the part's twin pairs). unit_02_parse_disagreements.json is not pinned to this lane, so I could not compare my list with its 18 pairs." % len(dis)},
 {"what": "Claims about Rev.1.19 and Rev.4.1 (the writing command; the first-person narrative verb) could not be re-checked: those verses lie outside the W2 extract.", "why_it_matters": "Their verdict is UNAVAILABLE, which is never evidence against the claim; the lanes on W1 and W3 hold those verses."},
 {"what": "The suite's register member printed FLAGS and the suite counts %d triage flags; hard_status is GREEN. I did not adjudicate the register flags one by one." % st["triage_flags"], "why_it_matters": "A triage flag is a question for the literary-form lens and the BOSS, not a verdict; none bears on a Greek quotation, a mark or a ref (those members are GREEN)."},
]
summary = {"defects": sum(1 for x in F if x["kind"] == "DEFECT"), "concerns": sum(1 for x in F if x["kind"] == "CONCERN"), "by_tier": {t: sum(1 for x in F if x["tier"] == t) for t in ("byte", "row", "tier", "wording")}}
D = {"attempt_id": "rev_review_l2_w2_a1", "execution_id": "rev_review_l2_w2_a1#e1", "book": "Rev", "lane": "L2", "part": "W2", "model_ordered": "Fable (blind CHECKER under OW-42, as the launch message orders)",
 "rows_file": {"path": "Rev/writer_landed/W2/W2_rows.jsonl", "sha256": ROWS_SHA}, "rows_reviewed": [r["decision_id"] for r in rows], "findings": F, "rows_checked": rows_checked, "target_answers": [target], "tool_runs": tool_runs,
 "greek_collation": None, "end_review": er, "summary": summary, "unresolved_uncertainty": unc,
 "e19_selfreport": "I ran no listing and no glob, and no existence check or recursive search: every file was opened by the exact path the brief names, and every Grep and Read call named one file.",
 "limit": "one lens; candidate-only, non-authorizing research review"}
def strings(o):
    if isinstance(o, str): yield o
    elif isinstance(o, list):
        for x in o: yield from strings(x)
    elif isinstance(o, dict):
        for x in o.values(): yield from strings(x)
runs = [m.group(0) for s in strings(D) for m in RUN.finditer(s)]
allrp = list(RP.values()); allsbl = list(SBL.values())
miss = [q for q in runs if not any(q in t for t in allrp) and not any(q in t for t in allsbl)]
D["greek_collation"] = {"strings_checked": len(runs), "all_found": not miss, "method": "s6_build.py: every Greek-script run in every string of this deliverable (the findings' old and new values included) tested as an exact substring of a verse line of Rev_rp.txt or Rev_sbl.txt; each string of my own was sliced from the witness by word index (function sl) and never typed, and each string inside a correction is the row's own, collated in step 1."}
txt = json.dumps(D, ensure_ascii=False, indent=1) + "\n"
assert "\r" not in txt
with open(OUT + r"\lens_L2_W2.json", "wb") as f:
    f.write(txt.encode("utf-8"))
print("FINDINGS", [(x["id"], x["row_id"], x["kind"], x["tier"]) for x in F])
print("SUMMARY", summary, "person_in_inventory", person_in_inventory)
print("LAYER", {rid: [x["verdict"] for x in v] for rid, v in LAY.items()})
print("END_REVIEW", len(er), [e["tokens"] for e in er])
print("TOOLS", json.dumps([(t["tool"], t["rc"], t["result"][:230]) for t in tool_runs[5:8]], ensure_ascii=False))
print("COLLATION", len(runs), "missing", miss)
print("STEP2 duties", {r["decision_id"]: greek_stats(r)[2:] for r in rows})
print("MARK_OK", [(x["row_id"], "True" in x["checks"][4]["result"].split("recorded offset: ")[1][:5], "NOT equal" in json.dumps(x["checks"])) for x in rows_checked])
print("SHA256", hashlib.sha256(txt.encode("utf-8")).hexdigest(), "bytes", len(txt.encode("utf-8")))
