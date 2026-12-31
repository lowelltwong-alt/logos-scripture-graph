"""K1C section 4 (E-65): every number in TOOLKIT.md, digits AND spelled numerals, classified
acts_measured / lineage / neither / tool_setting. Fixed copy of K1's k1_numbers.py (pinned, read-only, never run in place):
- reads K1's pinned k1_measured.json / k1_strategy.json read-only from k1_e1 (sections 1-3 stand);
- new exclusions first: Phase N, PYTHONUTF8=1, claude-opus-5-5, Acts.C.1, 1..last-number, bare verse '29' in '15:20, 29';
- licence-string enumeration fixed (K1 cut at the first ')');
- code-line locations are NOT excluded: they are tool_setting rows (gen_toolkit_acts.py census);
- spelled numerals audited (the E-65 floor cannot see a number written in words, TOOLKIT line 324).
Writes OUT/k1c_numbers.json. Aux: 9:7 byte comparison for section 6."""
import collections, json, os, re
OUT = os.path.dirname(os.path.abspath(__file__))
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
A = os.path.join(SP, "Acts"); K = os.path.join(A, "toolkit_review", "k1_e1")
TK = open(os.path.join(A, "tools", "TOOLKIT.md"), encoding="utf-8").read().split("\n")
claims = json.load(open(os.path.join(K, "k1_measured.json"), encoding="utf-8"))["claims"]
sj = json.load(open(os.path.join(K, "k1_strategy.json"), encoding="utf-8")); claims += sj["claims"]
PMm = sj["provenance_measures"]; CL = {c["id"]: c for c in claims}
RU = json.load(open(os.path.join(OUT, "k1c_rules.json"), encoding="utf-8"))
def kc(cid): c = CL[cid]; return ("ok" if c["ok"] else "DIFF") + ":" + json.dumps(c["measured"], ensure_ascii=False)[:60]
EXCL = [
    ("identifier", r"\bPhase \d+"), ("identifier", r"PYTHONUTF8=\d"), ("identifier", r"claude-opus-\d+-\d+"),
    ("verse_ref", r"Acts\.C\.\d+"), ("verse_ref", r"\b1\.\.last"), ("verse_ref", r"(?<=15:20, )29\b"),
    ("digest", r"(?<![0-9a-f])(?=[0-9a-f]*\d)(?=[0-9a-f]*[a-f])[0-9a-f]{12,64}(?![0-9a-f])"),
    ("date", r"\d{4}-\d{2}-\d{2}(?:T[\d:.]+Z?)?"), ("ledger_id", r"\b(?:E|OW|L)-\d+"),
    ("code_point", r"U\+[0-9A-Fa-fX]{4,5}"),
    ("verse_ref", r"(?:(?:web|rp|sbl):)?Acts\.\d+\.\d+(?:-(?:\d+\.)?\d+)?"),
    ("verse_ref", r"\b\d+:\d+[ab]?(?:[-\u2013/]\d+(?::\d+)?[ab]?)*"), ("verse_ref", r"\[v\] \d+"),
    ("chapter_ref", r"\b\d+:(?=\s\d)"), ("chapter_ref", r"\[19, 24, 28\]"),
    ("chapter_ref", r"\bchapters? \d+(?:(?:, | and )\d+)*"), ("chapter_ref", r"Longest chapter: \d+|then \d+ \(|Shortest: \d+"),
    ("verse_ref", r"\bverse 0\b"), ("other_book_ref", r"\bLuke \d+|\b1 Cor\b"), ("identifier", r"\bCC BY \d\.\d\b"),
    ("identifier", r"\b[A-Z]+(?:-[A-Z]+)*-\d+\b"), ("identifier", r"\b[A-Za-z]+-\d+\b"), ("identifier", r"#e\d+|§\d+"),
    ("identifier", r"[A-Za-z_]+\d+(?:-[A-Za-z]*\d+)*\w*"), ("identifier", r"\b\d+[A-Za-z_]\w*"), ("identifier", r"\(\d\)|\brung \d\b"),
]
NUM = re.compile(r"\d+(?:\.\d+)?%?")
excl = collections.defaultdict(list)
by_line = collections.defaultdict(list)
for c in claims:
    by_line[c["line"]].append((c["id"], [w for w in c["written"] if re.fullmatch(r"\d+", w)], c["ok"], c.get("script", "k1_measure.py")))
ALIAS = {84: [83], 221: [24], 247: [31], 283: [213, 282], 316: [], 25: [25]}
def pool_of(line):
    return [[v, cid, ok, scr] for ln in [line] + ALIAS.get(line, []) for cid, vals, ok, scr in by_line.get(ln, []) for v in vals]
def seg(line, start, end): s = TK[line - 1]; a = s.index(start) + len(start); return s[a:s.index(end, a)]
pairs_fam = RU["R.pairs_families"]
MANUAL = {
    (239, "11", 1): ("enumeration in the same sentence (members listed)", len(re.findall(r"[a-z_0-9]+", seg(239, "runs 11 members (", ")"))), "k1c_numbers.py"),
    (246, "2", 1): ("enumeration in the same sentence (licence strings listed; K1 cut fixed)", len(re.findall(r"\"[^\"]+\"", seg(246, "the 2 licence strings (", "), any 7-gram"))), "k1c_numbers.py"),
    (246, "16", 1): ("enumeration in the same sentence (keys listed)", len(re.findall(r"`[a-z_]+`", seg(246, "16 structural keys (", "listed in"))), "k1c_numbers.py"),
    (246, "78", 1): ("formula keys of acts_device_inventory.json containing '_' (K1 provenance measure)", PMm["formula keys with _"], "k1_strategy.py"),
    (252, "12", 1): ("the plan's part count W01-W12 (also the test's loop bound: deferred)", CL["STR.parts_eq_plan"]["measured"][0], "k1_strategy.py"),
    (273, "10", 1): ("enumeration in the same sentence (files listed with lines)", len(re.findall(r"`[^`]+\.py` \(lines", TK[272])), "k1c_numbers.py"),
    (315, "36", 1): ("enumeration in the same sentence (JSON paths listed)", len(re.findall(r"`[A-Za-z0-9]+/[^`]+\.json`", TK[314])), "k1c_numbers.py"),
    (316, "2", 1): ("enumeration in the same sentence (toolkits listed)", len(re.findall(r"`[A-Za-z0-9]+/tools/TOOLKIT\.md`", TK[315])), "k1c_numbers.py"),
    (202, "3", 2): ("acts_start_readiness.v1.json already_settled_for_acts.track.scores.connections", RU["R.readiness"]["connections"], "k1c_rules.py"),
    (239, "0", 1): ("web_greek_offset_map.json: every zone offset value (9 zones) and ref_offset_zero_throughout", 0 if set(RU["R.offset_values"]) == {"ref_offset_zero_throughout=true", "offset=0"} else "DIFF", "k1c_rules.py"),
    (240, "2", 1): ("claim-arm candidates in citation_sweep_constants (K1 DEV.csc: RESURRECTION_KERYGMA, VISION)", 2 if CL["DEV.csc"]["ok"] else "DIFF", "k1_measure.py + k1c_rules.py"),
    (240, "8", 1): ("10 <FAMILY>_PAIRS families minus the 2 claim-arm families; the 10 names equal the inventory's", pairs_fam["n"] - 2 if pairs_fam["eq_named_10"] else "DIFF", "k1c_rules.py"),
}
TOOLSET = {(239, "2"): ("run_validator_suite.py", "exit status"), (241, "2"): ("normalize_greek_in_json.py", "exit status"),
    (245, "2"): ("check_placeholders.py", "exit status"), (246, "7"): ("ngram7.py", "n-gram size"), (246, "10"): ("ngram7.py", "RED gate (rows sharing a gram)"),
    (252, "10"): ("_test_ngram7_mask.py", "rows per synthetic case"), (252, "0"): ("_test_ngram7_mask.py", "exit status"),
    (253, "3"): ("_adapt_tools_acts_spec_ngm.py", "SUBS entry count"), (253, "1"): ("_adapt_tools_acts_spec_ngm.py", "KEEP entry count"),
    (254, "5"): ("check_web_quotes.py", "A6 run length (words)"), (254, "1"): ("check_web_quotes.py", "exit status"),
    (255, "1"): ("check_refs_mirror.py", "worklist window [first-1, last+1] / exit status"), (256, "1"): ("check_universals.py", "exit status"),
    (257, "60"): ("check_register.py", "mark_as_agent window (characters)"), (257, "1"): ("check_register.py", "exit status"),
    (258, "1"): ("check_tiling.py", "exit status"), (260, "15%"): ("check_atomic_isolation.py", "stride sample share"),
    (260, "8"): ("check_atomic_isolation.py", "review cluster size"), (261, "1"): ("_punct_boundary_sweep.py", "exit status"),
    (273, "24"): ("gen_toolkit_acts.py", "write-call census: tool files scanned (24 = 10 + 14)"), (274, "14"): ("gen_toolkit_acts.py", "write-call census: files with no write call"),
    (318, "30"): ("_toolkit_selfcheck.py", "Acts Python files named for the E-65 floor")}
numbers = []
for i, s in enumerate(TK, 1):
    masked = s
    if i == 255:
        for m in re.finditer(r"\[first-1, last\+1\]", s):
            for v in ("1", "1"):
                numbers.append({"line": i, "value": v, "text": s[max(0, m.start() - 30):m.end() + 10], "class": "tool_setting", "tool": "check_refs_mirror.py", "setting": "worklist window [first-1, last+1]", "script": None, "measured": None})
            masked = masked[:m.start()] + " " * (m.end() - m.start()) + masked[m.end():]
    if i == 273:
        for m in re.finditer(r"`([^`]+\.py)` \((lines? [\d, ]+)\)", s):
            for v in re.findall(r"\d+", m.group(2)):
                numbers.append({"line": i, "value": v, "text": m.group(0)[:70], "class": "tool_setting", "tool": m.group(1), "setting": "write-call line location (gen_toolkit_acts.py census)", "script": None, "measured": None})
            masked = masked[:m.start()] + " " * (m.end() - m.start()) + masked[m.end():]
    for cat, rx in EXCL:
        def blank(m, cat=cat):
            if NUM.search(m.group(0)): excl[cat].append(m.group(0))
            return " " * len(m.group(0))
        masked = re.sub(rx, blank, masked)
    pool, occ = pool_of(i), collections.Counter()
    table_row = re.match(r"^\| (P\d\d|W\d\d) \|", s)
    for m in NUM.finditer(masked):
        v = m.group(0); occ[v] += 1
        rec = {"line": i, "value": v, "text": s[max(0, m.start() - 40):m.end() + 25]}
        if table_row and v == re.split(r" \| ", s)[2]:
            rec.update({"class": "acts_measured", "script": "k1_strategy.py", "measured": v, "basis": "WEB verse recount of the span (K1 STR.parent_counts / STR.part_counts_seams)"})
        elif (i, v, occ[v]) in MANUAL:
            b, meas, scr = MANUAL[(i, v, occ[v])]
            rec.update({"class": "acts_measured", "basis": b, "measured": str(meas), "script": scr})
            if str(meas) != v: rec["mismatch"] = True
        elif (i, v) in TOOLSET:
            t, st = TOOLSET[(i, v)]; rec.update({"class": "tool_setting", "tool": t, "setting": st, "script": None, "measured": None})
        else:
            hit = next((p for p in pool if p[0] == v), None)
            if hit:
                pool.remove(hit)
                rec.update({"class": "acts_measured", "script": hit[3], "measured": v if hit[2] else "DIFF in " + hit[1], "basis": "K1 claim " + hit[1]})
                if not hit[2]: rec["mismatch"] = True
            else:
                rec.update({"class": "neither", "script": None, "measured": None, "basis": "no Acts measurement, no lineage label, not a tool setting"})
        numbers.append(rec)
# ---- spelled numerals
W = r"\b(zero|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|twenty|thirty|forty|fifty|hundred|thousand|twice|thrice|double|triple|single)\b"
sw = RU["P.web_sweeps"]; ss = RU["R.sets"]
M = lambda b, v, scr: ("acts_measured", b, str(v), scr)
T = lambda tool, st: ("tool_setting", tool, st)
D = lambda why: ("excluded", why)
SPELL = {
 (10, "one", 1): D("determiner ('one of the five books')"), (10, "five", 1): M("enumeration in the sentence: Acts, Hebrews, Matthew, Mark, Luke (OW-48 ledger agrees)", sum(n in TK[9] for n in ("Acts", "Hebrews", "Matthew", "Mark", "Luke")), "k1c_numbers.py"),
 (25, "three", 1): M("enumeration in the sentence: `web:`, `rp:`, `sbl:`", len(re.findall(r"`(?:web|rp|sbl):`", TK[24])), "k1c_numbers.py"),
 (32, "three", 1): M("witness files measured: RP, SBLGNT, WEB", len([k for k in RU if k.startswith("R.range.")]), "k1c_rules.py"),
 (39, "double", 1): D("mark name ('double bracket')"), (45, "one", 1): D("pronoun ('if one fails')"),
 (48, "three", 1): M("the three extracts named on lines 44-45", len(set(re.findall(r"`\.\./Acts_(?:rp|sbl|web_clean)\.txt`", TK[43] + TK[44]))), "k1c_numbers.py"),
 (48, "zero", 1): M("Hebrew code points (K1 WIT.hebrew " + kc("WIT.hebrew") + ")", 0, "k1_measure.py"),
 (48, "zero", 2): M("'selah' in WEB (K1 FAB.selah_web " + kc("FAB.selah_web") + ")", 0, "k1_measure.py"),
 (49, "zero", 1): M("raw string in RP/SBLGNT (K1 FAB.sela_greek " + kc("FAB.sela_greek") + "; implication defect K1-D1 carried)", 0, "k1_measure.py"),
 (52, "one", 1): D("pronoun ('a HARD one')"), (55, "three", 1): M("ref spaces web/rp/sbl (as line 25)", 3, "k1c_numbers.py"),
 (77, "double", 1): D("mark name ('double bracket')"),
 (82, "two", 1): M("the two paragraph inventories compared (K1 DIS.rp_starts, DIS.web_starts)", 2, "k1_measure.py"),
 (82, "one", 1): M("WEB start keyed at 8:37 (K1 DIS.web_start_8_37 " + kc("DIS.web_start_8_37") + ")", 1, "k1_measure.py"),
 (102, "one", 1): D("pronoun ('never decide one')"),
 (123, "seven", 1): M("plan title (K1 STR.parents_eq_plan); WEB 6:3 contains 'seven'", 7 if sw["6:3 seven"] else "DIFF", "k1c_rules.py"),
 (134, "double", 1): D("content reading inside a plan title (title equals the plan: K1 STR.parents_eq_plan); not a figure"),
 (143, "twelve", 1): M("WEB 19:7 contains 'twelve'", 12 if sw["19:7 twelve"] else "DIFF", "k1c_rules.py"),
 (175, "forty", 1): M("WEB 1:3 contains 'forty'", 40 if sw["1:3 forty"] else "DIFF", "k1c_rules.py"),
 (175, "forty", 2): M("WEB 1:3 contains 'forty'", 40 if sw["1:3 forty"] else "DIFF", "k1c_rules.py"),
 (176, "one", 1): D("determiner in a ruling ('stays in one row')"), (177, "one", 1): D("determiner ('one sequence')"),
 (179, "one", 1): D("determiner in a ruling ('stays in one row')"), (189, "one", 1): D("determiner in a ruling ('stays in one row')"),
 (180, "triple", 1): M("WEB 'Saul, Saul' at " + ",".join(sw["saul, saul"]), len(sw["saul, saul"]), "k1c_rules.py"),
 (180, "three", 1): M("WEB 'Saul, Saul' at " + ",".join(sw["saul, saul"]), len(sw["saul, saul"]), "k1c_rules.py"),
 (181, "double", 1): M("WEB 'kill and eat' at " + ",".join(sw["kill and eat"]), len(sw["kill and eat"]), "k1c_rules.py"),
 (181, "one", 1): M("P13 and P14 both in W05 (K1 STR.part_counts_seams " + kc("STR.part_counts_seams")[:12] + ")", 1, "k1_strategy.py"),
 (181, "one", 2): D("determiner in a ruling ('one reviewer')"),
 (196, "two", 1): M("acts_stage_report.json names ACT.csv and ACT24.csv", sum(RU["R.stage_two_rp_files"].values()), "k1c_rules.py"),
 (200, "five", 1): M("verses listed in rule (2)", len(re.findall(r"\b\d+:\d+\b", seg(200, "(2)", "(3)"))), "k1c_numbers.py"),
 (200, "one", 1): D("pronoun ('whether one closes')"),
 (202, "two", 1): M("readiness lens_requirement_under_OW19.floor", RU["R.readiness"]["floor"], "k1c_rules.py"),
 (202, "one", 1): D("determiner ('one call')"),
 (202, "three", 1): M("WEB 'Saul, Saul' at " + ",".join(sw["saul, saul"]), len(sw["saul, saul"]), "k1c_rules.py"),
 (202, "twice", 1): M("WEB 'kill and eat' at " + ",".join(sw["kill and eat"]), len(sw["kill and eat"]), "k1c_rules.py"),
 (202, "one", 2): D("OW-19 ruling wording ('one correlated voice'), not a book figure"),
 (215, "one", 1): M("one [v] line per verse (K1 DF.web_lines " + kc("DF.web_lines")[:20] + ")", 1, "k1_measure.py"),
 (222, "three", 1): M("witness files measured: RP, SBLGNT, WEB", 3, "k1c_rules.py"),
 (240, "single", 1): T("citation_sweep.py", "CROSS list: no single capital matches"),
 (241, "one", 1): T("normalize_greek_in_json.py", "--write trigger: at least one fixed run"),
 (242, "three", 1): T("check_marks.py", "claim types (3 named in the sentence)"),
 (242, "three", 2): M("verses RP prints and SBLGNT does not", len(ss["RP-WEB"]) + len(ss["WEB-SBL"]), "k1c_rules.py"),
 (243, "zero", 1): T("check_role_tokens.py", "refuses a file with zero refs entries"),
 (246, "double", 1): D("quote-mark name ('curly double quotes')"),
 (246, "four", 1): M("keys listed in the sentence; each measured absent from the inventory's top level", len(RU["R.top_keys_absent"]), "k1c_rules.py"),
 (246, "two", 1): M("attribution.greek and attribution.english present in acts_device_inventory.json", sum(RU["R.attribution_lines"].values()), "k1c_rules.py"),
 (247, "one", 1): T("cap_sweep.py", "span exactly one whole WEB chapter"),
 (249, "one", 1): D("pronoun ('one another')"), (249, "one", 2): T("_toolkit_selfcheck.py", "--absent-ok declares one named input"),
 (254, "one", 1): T("check_web_quotes.py", "one verse of slack each side"), (254, "one", 2): T("check_web_quotes.py", "one-word curly quote flagged"),
 (254, "double", 1): D("quote-mark name"), (254, "three", 1): T("check_web_quotes.py", "e15c: three or more English words"), (254, "double", 2): D("quote-mark name"),
 (255, "one", 1): D("pronoun ('one with a verse')"), (255, "one", 2): D("pronoun ('one wholly outside')"),
 (256, "one", 1): T("check_universals.py", "spelled numerals one to ten count as sweep citations"), (256, "ten", 1): T("check_universals.py", "spelled numerals one to ten count as sweep citations"),
 (258, "one", 1): D("determiner ('or one verse')"), (259, "one", 1): T("sweep.py", "a verse counts with at least one hit"),
 (306, "single", 1): D("OW-19 ruling wording ('Single review'), not a book figure"),
 (306, "two", 1): M("readiness lens_requirement_under_OW19.floor", RU["R.readiness"]["floor"], "k1c_rules.py"),
 (306, "one", 1): D("OW-19 ruling wording ('one voice'), not a book figure"),
 (314, "three", 1): T("_toolkit_selfcheck.py", "E-65 floor: integers of three or more digits"),
 (320, "one", 1): T("_toolkit_selfcheck.py", "blind to numbers of one or two digits"), (320, "two", 1): T("_toolkit_selfcheck.py", "blind to numbers of one or two digits"),
 (323, "one", 1): T("_toolkit_selfcheck.py", "comma-joined digits read as one thousands figure"),
}
WORDVAL = {"one": "1", "two": "2", "three": "3", "four": "4", "five": "5", "seven": "7", "ten": "10", "twelve": "12", "forty": "40", "zero": "0", "twice": "2", "double": "2", "triple": "3", "single": "1"}
spelled_excluded, unmapped = [], []
for i, s in enumerate(TK, 1):
    occ = collections.Counter()
    for m in re.finditer(W, s, re.I):
        w = m.group(0).lower(); occ[w] += 1
        e = SPELL.get((i, w, occ[w])); ctx = s[max(0, m.start() - 35):m.end() + 25]
        if e is None: unmapped.append((i, w, ctx)); continue
        if e[0] == "excluded": spelled_excluded.append({"line": i, "word": m.group(0), "why": e[1], "text": ctx}); continue
        rec = {"line": i, "value": m.group(0), "spelled": True, "text": ctx}
        if e[0] == "acts_measured":
            rec.update({"class": "acts_measured", "basis": e[1], "measured": e[2], "script": e[3]})
            if e[2] != WORDVAL.get(w): rec["mismatch"] = True
        else:
            rec.update({"class": "tool_setting", "tool": e[1], "setting": e[2], "script": None, "measured": None})
        numbers.append(rec)
numbers.sort(key=lambda r: r["line"])
summ = collections.Counter(r["class"] for r in numbers)
pm = json.load(open(os.path.join(A, "pmarks_Acts.json"), encoding="utf-8"))
RPt = {l.split("\t")[0]: l.rstrip("\n").split("\t", 1)[1] for l in open(os.path.join(A, "Acts_rp.txt"), encoding="utf-8") if "\t" in l}
SBt = {l.split("\t")[0]: l.rstrip("\n").split("\t", 1)[1] for l in open(os.path.join(A, "Acts_sbl.txt"), encoding="utf-8") if "\t" in l}
aux = {"9:7_bytes_equal": RPt["Acts.9.7"] == SBt["Acts.9.7"], "9:7_in_rp_sbl_differences": bool(re.search(r"Acts\.9\.7(?!\d)", json.dumps(pm.get("rp_sbl_differences")))),
       "9:7_rp_head": RPt["Acts.9.7"][:50], "9:7_sbl_head": SBt["Acts.9.7"][:50]}
summary = {"total": len(numbers), "by_class": dict(summ), "mismatches": sum(1 for r in numbers if r.get("mismatch")),
           "excluded_digits_by_category": {k: len(v) for k, v in excl.items()}, "spelled_excluded": len(spelled_excluded), "spelled_unmapped": len(unmapped)}
json.dump({"numbers": numbers, "summary": summary, "spelled_excluded": spelled_excluded, "excluded_digit_tokens": {k: sorted(set(v)) for k, v in excl.items()}, "aux_section6": aux},
          open(os.path.join(OUT, "k1c_numbers.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
print("SUMMARY", json.dumps(summary))
for r in numbers:
    if r["class"] in ("neither", "lineage") or r.get("mismatch"):
        print("L%d %s [%s%s] %s" % (r["line"], r["value"], r["class"], "/MISMATCH" if r.get("mismatch") else "", r["text"][:80]))
for u in unmapped: print("UNMAPPED", u)
print("AUX", json.dumps(aux, ensure_ascii=False))
print("IDENT sample:", " ".join(sorted(set(excl["identifier"])))[:900])
