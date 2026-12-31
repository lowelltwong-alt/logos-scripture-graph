p = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_w\lane_W4\work\gen_w4_rows.py"
s = open(p, encoding="utf-8").read()
R = [
    ("book_strategy_Rev.md section 2 counts KAI_EDOTHE as texture that opens no unit, and 6:11 answers",
     "book_strategy_Rev.md section 2 lists KAI_EDOTHE as row-internal evidence, and 6:11 answers"),
    ("but rule 6 of section 8 in book_strategy_Rev.md keeps an acclamation with the scene it answers, and 7:11 heads with no formula",
     "but item 3 of section 2 in book_strategy_Rev.md keeps a hymn in the row of the scene it answers, and 7:11 heads with no formula"),
    ('''"I reject it because that grouping would make the seventh seal's row hold the giving of the trumpets, and section 1 with rule 12 of section 8 in book_strategy_Rev.md keeps a row from saying what a series member contains beyond its formula (EXTRACTED).",''',
     '''"Section 1 of book_strategy_Rev.md leaves open whether a septet contains what stands between its members, and rule 12 of section 8 there keeps a series row to its ordinal and the register (EXTRACTED).",
     "I reject the rival because joining 8:2 to the seventh seal would assert by grouping that the giving of the trumpets belongs to that seal, a containment claim those rules keep out of the rows (INFERRED).",'''),
    ('''"I reject it because it would put the giving of the trumpets in the seventh seal's row, which the row may not assert under section 1 and rule 12 of section 8 in book_strategy_Rev.md, and it would sever 8:2 from the 8:6 that resumes it (EXTRACTED).",''',
     '''"By section 1 of book_strategy_Rev.md the spine says nothing of what a septet contains between its members, and its section 8 rule 12 keeps a series row from saying what the series contains (EXTRACTED).",
     "I reject this rival because it would put the giving of the trumpets in the seventh seal's row, a containment claim made by grouping, and would part 8:2 from the 8:6 that resumes it (INFERRED).",'''),
    ("and the vision formula at the head of 8:2 is a row onset in the cal_no_onset list of strategy_plan_Rev.json (EXTRACTED)",
     "and 8:2 stands in the cal_no_onset list of strategy_plan_Rev.json, where a vision formula at the head of its verse may open a row (EXTRACTED)"),
    ("which the device-onset rule of strategy_plan_Rev.json counts as a row onset when what precedes it has closed",
     "and the device-onset rule of strategy_plan_Rev.json lets such a formula open a row when what precedes it has closed"),
    ('''"The reading rules of rev_device_inventory.json call kai eidon frequent and weak evidence alone, so this onset is weak (EXTRACTED).",''',
     '''"The usage notes of rev_device_inventory.json call the bare vision formula frequent and weak evidence alone (EXTRACTED).",
     "This onset therefore rests on that weak formula together with the new participants (INFERRED).",'''),
    ("a narrative verb with a new subject that ends the elder's speech under rule 6 of section 8 in book_strategy_Rev.md (EXTRACTED)",
     "a narrative verb with a new subject, one of the speech-ending signals that rule 6 of section 8 in book_strategy_Rev.md names (EXTRACTED)"),
    ('''out = WORK + r"\\W4_rows.work.jsonl"''',
     '''QV = ["gen_w4_rows.py re-checks the quotations of this row against the witness files: %d Greek runs and %d WEB quotes, %d of %d found byte-exact (MEASURED).",
      "Re-check by gen_w4_rows.py: of %d Greek runs and %d WEB quotes in this row, %d of %d match Rev_rp.txt, Rev_sbl.txt or Rev_web_clean.txt byte for byte (MEASURED).",
      "For the %d Greek runs and %d WEB quotes here, gen_w4_rows.py finds %d of %d byte-exact in the witness texts (MEASURED)."]
ALLG = list(RP.values()) + list(SBL.values())
ALLW = [t.replace("[fn]", "") for t in WEB.values()]
for k, r in enumerate(rows):
    blob = " ".join([r["boundary_rationale"], r["strongest_rejected_alternative"], r["device_notes"]] + r["boundary_evidence_refs"])
    gr = [m.group(0).strip(" ,.\\u00b7\\u0387;") for m in R.GREEK_RUN.finditer(blob)]
    gr = [x for x in gr if len(x) >= 2]
    wq = re.findall("\\u201c([^\\u201d]+)\\u201d", blob)
    okg = sum(1 for x in gr if any(x in v for v in ALLG))
    okw = sum(1 for x in wq if any(x in v for v in ALLW))
    tot, ok = len(gr) + len(wq), okg + okw
    assert ok == tot, (r["decision_id"], ok, tot)
    sent = QV[k % 3] % (len(gr), len(wq), ok, tot)
    r["device_notes"] = r["device_notes"].replace(ATTR_G + ".", sent + " " + ATTR_G + ".", 1)
    review.append("QCHK %s greek=%d web=%d ok=%d" % (r["decision_id"], len(gr), len(wq), ok))

out = WORK + r"\\W4_rows.work.jsonl"'''),
]
for a, b in R:
    c = s.count(a)
    assert c == 1, (a[:70], c)
    s = s.replace(a, b)
open(p, "w", encoding="utf-8", newline="\n").write(s)
print("patched", len(R))
