import json, re, hashlib, copy
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUTD = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1_W6"
W = OUTD + r"\work"
def tsv(p):
    d = {}
    for line in open(p, encoding="utf-8", newline=""):
        line = line.rstrip("\n")
        if line:
            r, t = line.split("\t", 1); m = re.match(r"Rev\.(\d+)\.(\d+)$", r); d[(int(m[1]), int(m[2]))] = t
    return d
RP = tsv(SP + r"\Rev\Rev_rp.txt"); SBL = tsv(SP + r"\Rev\Rev_sbl.txt"); WIT = {"rp": RP, "sbl": SBL}
pm = json.load(open(SP + r"\Rev\pmarks_Rev.json", encoding="utf-8"))
rows = {json.loads(l)["decision_id"]: json.loads(l) for l in open(W + r"\W6_rows.jsonl", encoding="utf-8") if l.strip()}
ROWS_SHA = hashlib.sha256(open(W + r"\W6_rows.jsonl", "rb").read()).hexdigest()
GL = "\u0370-\u03FF\u1F00-\u1FFF"
RUN = "[" + GL + "\u2E00-\u2E05](?:[" + GL + "\u0300-\u036F\u2E00-\u2E05 ,.\u00B7\u0387;\u2019\u02BC]*[" + GL + "\u0300-\u036F\u2E00-\u2E05\u2019\u02BC])?"
def extract(text, start, end):
    i = text.index(start); j = text.index(end, i) + len(end); s = text[i:j]
    assert text.count(s) == 1, ("not unique", s[:60]); return s
def before(text, ref):
    p = text.index("(" + ref + ")"); m = re.search("(" + RUN + r")\s*$", text[:p]); return m.group(1)
def wsl(wit, k, run):
    t = WIT[wit][k]; i = t.find(run); assert i >= 0, ("not in witness", wit, k, run); return t[i:i + len(run)]
r1, r3, r4, r5, r6, r7 = (rows[x] for x in ("W6-001", "W6-003", "W6-004", "W6-005", "W6-006", "W6-007"))
F = []
def add(row, field, kind, tier, ev, old=None, new=None, reason=None):
    cur = row[field]
    if old is not None:
        if isinstance(cur, str): assert isinstance(old, str) and cur.count(old) == 1, ("old not once", row["decision_id"], field)
        else: assert old == cur
        corr = {"field": field, "old": old, "new": new}
    else: corr = None
    f = {"id": None, "row_id": row["decision_id"], "field": field, "kind": kind, "tier": tier, "evidence": ev, "exact_correction": corr}
    if corr is None: f["no_correction_reason"] = reason
    F.append(f)
# ---- W6-001
v1114 = RP[(11, 14)]; notice = v1114.split("\u00B7")[0]; ann = v1114.split("\u00B7")[1].strip().rstrip(".")
assert wsl("rp", (11, 14), notice) == notice and wsl("rp", (11, 14), ann) == ann
o = extract(r1["boundary_rationale"], "The verse before it ends on the notice", "(EXTRACTED).")
add(r1, "boundary_rationale", "DEFECT", "byte",
    [f"Rev_rp.txt Rev.11.14 reads in full: {v1114}", "s7_pos.py: RP 11:14 ends on the WOE_DEPARTED notice = False; the notice opens the verse and the verse ends on the third-woe announcement",
     "rev_device_inventory.json formulae woe_apelthen: positions_rp Rev.11.14 = sentence_start (s6_more.py)"],
    o, f"The verse before it opens with the notice {notice} (rp:Rev.11.14), which rev_device_inventory.json lists as WOE_DEPARTED (EXTRACTED). That verse ends on the announcement {ann} (rp:Rev.11.14), as Rev_rp.txt prints it (EXTRACTED).")
refs = r1["boundary_evidence_refs"]; i = [n for n, e in enumerate(refs) if e.startswith("rp:Rev.11.14 [WARRANT-onset:far]")][0]
newrefs = copy.deepcopy(refs); newrefs[i] = refs[i].replace("closes the verse before", "opens the verse before, which ends on the announcement of the third woe")
assert newrefs[i] != refs[i]
add(r1, "boundary_evidence_refs", "CONCERN", "wording",
    [f"boundary_evidence_refs[{i}] says the notice 'closes the verse before'; Rev_rp.txt Rev.11.14 ends on {ann}, not on the notice (s7_pos.py)",
     "the same position error stands in boundary_rationale (finding L1-W6-001); if 'closes' means 'closes P19', the entry does not say so"], refs, newrefs)
add(r1, "strongest_rejected_alternative", "DEFECT", "wording",
    ["book_strategy_Rev.md headings: §1 at line 5, §2 'Device matrix' at line 30, §3 at line 102 (Grep of the pinned file)",
     "the rule that transition verses are argued from both sides stands at line 12, item 2 of §1 ('Which way each verse inside them faces is a row question, argued from both sides (§7)'), and at line 243 in §7 ('11:19 is argued from both sides inside P20'); no 'both sides' line falls in lines 30-101 (§2)"],
    "and in §2 asks that the transition verses be argued from both sides (EXTRACTED)", "and in §1 asks that the transition verses be argued from both sides (EXTRACTED)")
# ---- W6-003
o = extract(r3["boundary_rationale"], "At 12:8 RP prints", "(EXTRACTED).")
q1 = wsl("rp", (12, 8), before(o, "rp:Rev.12.8")); q2 = wsl("sbl", (12, 8), before(o, "sbl:Rev.12.8")); q3 = wsl("rp", (12, 7), before(o, "rp:Rev.12.7"))
add(r3, "boundary_rationale", "DEFECT", "tier",
    ["book_strategy_Rev.md §8 rule 3: 'A grammatical label (mood, tense, person, case) is your reading of the bytes and is INFERRED: no morphology layer is staged.'",
     "the sentence puts 'with one subject, the dragon' under '(EXTRACTED)' sourced to Rev_rp.txt and Rev_sbl.txt; the bytes show the words, not their number or referent",
     "rev_web_departures.v1.json Rev.12.8 disclosure_line: 'RP has a 3sg verb and a 3sg pronoun (one subject)' (the EXTRACTED source for the number)"],
    o, f"At 12:8 RP prints {q1} (rp:Rev.12.8), where SBLGNT prints {q2} (sbl:Rev.12.8), as Rev_rp.txt and Rev_sbl.txt show (EXTRACTED). rev_web_departures.v1.json reads RP's verb and pronoun at 12:8 as 3sg, with one subject (EXTRACTED). That subject is the dragon of {q3} (rp:Rev.12.7) (INFERRED).")
add(r3, "device_notes", "CONCERN", "row",
    ["book_strategy_Rev.md §2 line 80: 'The hymn at 12:10-12:12 is hit by no hymn family (the other nine hymns the hardness entry lists are each hit by at least one; MEASURED). A speech-introducing participle stands at 12:10.'",
     "strategy_plan_Rev.json for_fable_end_review: hymn extent conventions 'including the hymn at 12:10-12:12 that no hymn family hits' (s4_check.py)",
     "rev_device_inventory.json formulae of family hymn hit only 11:15 and 11:17 in 11:14-14:1 (s6_more.py), so the absence is measured, but the strategy reports it as a known gap, not as evidence of type"],
    "The speech therefore stays with its scene in a narrative row (INFERRED).",
    "book_strategy_Rev.md §2 nonetheless counts 12:10-12:12 among the hymns and records that no hymn family hits it, with a speech-introducing participle at 12:10 (EXTRACTED). The family's absence decides nothing; the speech stays with its scene because its ground clause answers 12:9, as the rationale argues (INFERRED).")
add(r3, "device_notes", "CONCERN", "wording",
    ["book_strategy_Rev.md §5 series register (copied in the brief): 'Woes: announced at 8:13; notices of passing (WOE_DEPARTED) at 9:12 and 11:14.'",
     "the row calls 8:13 a woe notice; the register calls it the announcement"],
    "The series register in book_strategy_Rev.md lists woe notices at 8:13, 9:12 and 11:14 (EXTRACTED).",
    "The series register in book_strategy_Rev.md lists the woes as announced at 8:13, with notices of passing at 9:12 and 11:14 (EXTRACTED).")
# ---- W6-004
GLOSS = "'and he stood on the sand of the sea'"; assert GLOSS in pm["sbl_only_note"] and "in the first person" in pm["sbl_only_note"]
o = extract(r4["boundary_rationale"], "SBLGNT prints one more verse before 13:1", "(EXTRACTED).")
assert o.count(", in the third person,") == 1
add(r4, "boundary_rationale", "DEFECT", "tier",
    ["book_strategy_Rev.md §8 rule 3: a person label is INFERRED unless taken from a file that states it",
     "the sentence sources 'in the third person' to Rev_sbl.txt under (EXTRACTED); pmarks_Rev.json sbl_only_note states it, glossing SBLGNT 12:18 as " + GLOSS],
    o, o.replace(", in the third person,", ",") + f" Its verb is in the third person, as pmarks_Rev.json's sbl_only_note glosses it, {GLOSS} (EXTRACTED).")
add(r4, "strongest_rejected_alternative", "CONCERN", "row",
    ["the rival rests on 'SBLGNT's order: SBLGNT sets sbl:Rev.12.18 directly after 12:17'; the clause stands between 12:17's words and the vision formula on both faces, so only the verse division and the verb differ (TOOLKIT.md Numbering: 'the rest of RP's 13:1 equals SBLGNT's 13:1')",
     "book_strategy_Rev.md §8 rule 9: chapter and verse numbers are never evidence; §8 rule 2: SBLGNT is quoted to disclose and for nothing else",
     "book_strategy_Rev.md §5 P22 against cell: 'the standing clause (§3): sbl:Rev.12.18 reads it in the third person; the dragon continues in 13:2 and 13:4; no pilcrow'",
     "s4_check.py over Rev_rp.txt: the dragon is named at 12:13, 12:16, 12:17, 13:2, 13:4 and 13:11 in 12:13-13:18, so the participant of this row returns inside the vision that 13:1 opens; neither W6-004 nor W6-005 weighs that against the C-graded seam",
     "the same ground stands in boundary_evidence_refs ('SBLGNT prints the clause as a verse of its own after 12:17'); that token is the one FXB F03/F05 places on the row ending 12:17, so only its wording is in question"],
    extract(r4["strongest_rejected_alternative"], "Rival seam on SBLGNT's order:", "(EXTRACTED)."),
    "Rival seam after the standing clause: book_strategy_Rev.md §5 records against the seam 12:17/13:1 that sbl:Rev.12.18 reads the clause in the third person and that the dragon continues in 13:2 and 13:4 (EXTRACTED). On the RP face the dragon is named at 13:2 and 13:4, inside the vision that 13:1 opens, as a token sweep of Rev_rp.txt finds (MEASURED, s4_check.py of review lane L1). SBLGNT's verse number for the clause is no evidence under §8 rule 9 of book_strategy_Rev.md (EXTRACTED).")
add(r4, "device_notes", "CONCERN", "wording",
    ["rev_device_inventory.json citation_sweep_constants: no *_PAIRS set has a verse in 12:13-12:17 (s4_check.py)",
     "rev_device_inventory.json formulae enoixen_any (family septet_seal_control) verses_rp include Rev.12.16, position internal (s6_more.py); a control key, but one of the file's 20 families"],
    "rev_device_inventory.json lists none of its families in 12:13-12:17 (EXTRACTED).",
    "rev_device_inventory.json lists no device-family pair in 12:13-12:17 (EXTRACTED). Its one formula hit there is the control key enoixen_any at 12:16, of the family septet_seal_control (EXTRACTED).")
add(r4, "device_notes", "DEFECT", "wording",
    ["T3B ruling writer_brief_bindings[1]: \"write a denial only as 'no pilcrow', 'no RP pilcrow', 'no WEB paragraph', 'no SBL sign', 'no critical sign' or '<mark> is absent'.\"",
     "W6-004 device_notes writes 'no SBLGNT sign at 12:13', a form outside that list; the fact holds (pmarks_Rev.json: 12:13 is in rp_sbl_differences and not in sbl_variant_sites, s4_check.py)"],
    "pmarks_Rev.json lists no SBLGNT sign at 12:13 (EXTRACTED).", "pmarks_Rev.json lists no SBL sign at 12:13 (EXTRACTED).")
# ---- W6-005
o = extract(r5["boundary_rationale"], "The seam 13:4/13:5 is weak", "(INFERRED).")
add(r5, "boundary_rationale", "DEFECT", "row",
    ["s4_check.py token sweep of Rev_rp.txt 12:13-13:18 for word forms of the dragon: 12:13, 12:16, 12:17, 13:2, 13:4, 13:11; none in 13:5-13:10",
     f"Rev_rp.txt Rev.13.5 reads: {RP[(13, 5)]}",
     "the row gives 'the dragon and the beast of 13:2-13:4 stay the participants after it' as the reason the seam 13:4/13:5 is weak and for the low confidence; the bytes name only the beast's side after 13:4",
     "book_strategy_Rev.md §5 P22 against cell places the dragon's continuing in 13:2 and 13:4 against the seam 12:17/13:1, not against 13:4/13:5"],
    o, "The seam 13:4/13:5 is weak, since the beast of 13:2-13:4 stays the participant after it, and the confidence is low for that reason and for the clause (INFERRED). The dragon is named at 13:2 and 13:4 of Rev_rp.txt (MEASURED, s4_check.py of review lane L1). It is named in no verse of 13:5-13:10 (MEASURED, s4_check.py of review lane L1). book_strategy_Rev.md §5 records the dragon's continuing in 13:2 and 13:4 as evidence against the seam 12:17/13:1 (EXTRACTED).")
o = extract(r5["boundary_rationale"], "Before it RP prints the standing clause in the first person", "(EXTRACTED).")
assert o.count(" in the first person,") == 1 and o.count(" in the third person,") == 1
add(r5, "boundary_rationale", "DEFECT", "tier",
    ["book_strategy_Rev.md §8 rule 3: a person label is INFERRED unless taken from a file that states it",
     "the sentence sources 'in the first person' and 'in the third person' to Rev_rp.txt and Rev_sbl.txt under (EXTRACTED); pmarks_Rev.json sbl_only_note states both (RP and WEB print the clause 'in the first person'; SBLGNT glossed " + GLOSS + ")"],
    o, o.replace(" in the first person,", ",").replace(" in the third person,", ",") + f" pmarks_Rev.json's sbl_only_note says that RP prints the clause in the first person and glosses SBLGNT's form as {GLOSS} (EXTRACTED).")
add(r5, "boundary_evidence_refs", "CONCERN", "wording",
    ["FXB ruling writer_brief_bindings[2]: 'F03/F05: the rival pairs 12.17/12.18 and 12.18/13.1 are tokened only in an sbl:Rev.12.18 entry (near side of 12.17/12.18 on the row opening 13:1; far side of 12.18/13.1 on the row ending 12:17).'",
     "W6-005 (the row opening 13:1) carries 'sbl:Rev.12.18 [WARRANT-rival:far] 12.18/13.1', the pair and side the binding assigns to the row ending 12:17; W6-004 carries the same token",
     "role_tokens GREEN and citation_sweep GREEN (zone_ref_warns lists the entry): neither tool tests this binding's row assignment"],
    reason="The binding's near/far semantics for the row opening 13:1 need a BOSS reading: retokening to 12.17/12.18 near would also reverse the rival the annotation describes, which is prose this lane cannot ground.")
# ---- W6-006
o = extract(r6["boundary_rationale"], "At 13:8 RP prints", "(EXTRACTED).")
q1 = wsl("rp", (13, 8), before(o, "rp:Rev.13.8")); q2 = wsl("sbl", (13, 8), before(o, "sbl:Rev.13.8"))
add(r6, "boundary_rationale", "DEFECT", "tier",
    ["book_strategy_Rev.md §8 rule 3: a grammatical label is INFERRED unless taken from a file that states it",
     "the sentence puts 'with a plural relative after the dwellers' under (EXTRACTED) sourced to Rev_rp.txt and Rev_sbl.txt",
     "rev_web_departures.v1.json Rev.13.8 disclosure_line: \"RP's relative pronoun after the dwellers is plural\" (the EXTRACTED source)"],
    o, f"At 13:8 RP prints {q1} (rp:Rev.13.8), where SBLGNT prints {q2} (sbl:Rev.13.8), as Rev_rp.txt and Rev_sbl.txt show (EXTRACTED). rev_web_departures.v1.json reads RP's relative after the dwellers as plural and SBLGNT's as singular (EXTRACTED).")
add(r6, "frontier_flag_considered", "CONCERN", "row",
    ["W6-005 boundary_rationale calls the shared seam 13:4/13:5 weak and sets confidence low with frontier_flag_considered true; its forward-merge rival 13:1-13:10 is 'declined at low confidence'",
     "W6-006 weighs the same merge (rp:Rev.13.1-Rev.13.4 [WARRANT-rival:merge] 13.4/13.5) and sets frontier_flag_considered false",
     "pmarks_Rev.json: no RP pilcrow at 13:5 (rp_paragraph_starts in 11:14-14:1 are 11:14 11:15 11:19 12:7 12:13 13:11, s4_check.py); W6-006 does not state this for its own first verse",
     "W6-001 shows the row grammar's use of the flag: 'The rival stays live, and the frontier flag is set for that reason'"],
    False, True)
# ---- W6-007
add(r7, "device_notes", "CONCERN", "row",
    ["rev_device_inventory.json citation_sweep_constants KAI_EDOTHE_PAIRS include 13:15 (s4_check.py); formulae kai_edothe positions_rp Rev.13.15 = sentence_start (s6_more.py)",
     f"Rev_rp.txt Rev.13.15 opens: {RP[(13, 15)].split(',')[0]}",
     "book_strategy_Rev.md §2 line 51: KAI_EDOTHE 'evidence: row-internal'; W6-006 names the family at 13:5 and 13:7 and argues from it, W6-007 names neither the hit nor its status"],
    "rev_device_inventory.json lists VISION at 13:11 and, after the row, VISION and KAI_IDOU at 14:1 (EXTRACTED).",
    "rev_device_inventory.json lists VISION at 13:11, KAI_EDOTHE at 13:15 and, after the row, VISION and KAI_IDOU at 14:1 (EXTRACTED). book_strategy_Rev.md §2 types KAI_EDOTHE as row-internal evidence, so the grant at the head of 13:15 opens no row here (INFERRED).")
for n, f in enumerate(F, 1): f["id"] = f"L1-W6-{n:03d}"
json.dump(F, open(W + r"\findings_stage.json", "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
print("findings", len(F))
