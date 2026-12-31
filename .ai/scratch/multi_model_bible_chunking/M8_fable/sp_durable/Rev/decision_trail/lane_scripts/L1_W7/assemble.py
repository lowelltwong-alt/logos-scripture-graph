"""Assemble lens_L1_W7.json: findings with exact corrections (old asserted unique), rows_checked, targets, collation."""
import hashlib, importlib.util, json, re, collections
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1_W7"
W = OUT + r"\work"
spec = importlib.util.spec_from_file_location("rev_lib", SP + r"\Rev\tools\rev_lib.py")
rl = importlib.util.module_from_spec(spec); spec.loader.exec_module(rl)
wit = rl.load_witnesses()
rows_path = W + r"\W7_rows.jsonl"
rows_sha = hashlib.sha256(open(rows_path, "rb").read()).hexdigest()
assert rows_sha == "bd314dc22277ad7b6bb473d59c0770ccec19f0fe8fc70174e36b97c5dbc5a629"
rows = [json.loads(l) for l in open(rows_path, encoding="utf-8") if l.strip()]
R = {r["decision_id"]: r for r in rows}
GR = re.compile(r"[\u0370-\u03FF\u1F00-\u1FFF\u2E00-\u2E05](?:[\u0370-\u03FF\u1F00-\u1FFF\u0300-\u036F\u2E00-\u2E05 ,·\u0387;.'’]*[\u0370-\u03FF\u1F00-\u1FFF\u0300-\u036F\u2E00-\u2E05])?")

def rp_tok(c, v, i, j):
    s = " ".join(wit["rp"][(c, v)].split()[i:j]).rstrip(",·;.")
    assert s in wit["rp"][(c, v)]; return s
def row_quote(rid, field, ref):
    s = R[rid][field]; k = s.index(" (" + ref + ")")
    runs = [m for m in GR.finditer(s[:k])]; q = runs[-1].group(0)
    c, v = map(int, ref.split(":")[1].split(".")[1:]); assert q in wit[ref.split(":")[0]][(c, v)], q; return q
def seg(rid, field, start, end_marker):
    s = R[rid][field]; i = s.index(start); j = s.index(end_marker, i) + len(end_marker); return s[i:j]

findings = []
def add(rid, field, kind, tier, evidence, old=None, new=None, reason=None, list_sub=None):
    cur = R[rid][field]
    if list_sub is not None:
        sub_old, sub_new = list_sub
        hits = [i for i, e in enumerate(cur) if sub_old in e]; assert len(hits) == 1, (rid, sub_old)
        assert cur[hits[0]].count(sub_old) == 1
        newlist = list(cur); newlist[hits[0]] = cur[hits[0]].replace(sub_old, sub_new)
        corr = {"field": field, "old": cur, "new": newlist}
    elif old is not None:
        assert isinstance(cur, str) and cur.count(old) == 1, (rid, field, old[:60])
        corr = {"field": field, "old": old, "new": new}
    else:
        corr = None
    f = {"id": f"L1-W7-{len(findings) + 1:03d}", "row_id": rid, "field": field, "kind": kind, "tier": tier,
         "evidence": evidence, "exact_correction": corr}
    if corr is None: f["no_correction_reason"] = reason
    findings.append(f)

RULE9 = "book_strategy_Rev.md §8 rule 9: 'conclude nothing from the absence of a pilcrow at a chapter's first verse (no chapter's first verse carries one in this staging; the cause is UNAVAILABLE)'"
NOPIL = "check.py (MEASURED) over pmarks_Rev.json rp_paragraph_starts: RP pilcrow starts on a chapter's first verse = 0"
NOCH = "No chapter's first verse carries an RP pilcrow in pmarks_Rev.json and the cause is UNAVAILABLE, so the row concludes nothing from that gap (EXTRACTED)."
RPZERO = "check.py (MEASURED) over SP/Rev/Rev_rp.txt: U+00B6 pilcrow count = 0; TOOLKIT.md: 'RP's paragraph marks were removed into ../pmarks_Rev.json'"

# 1. chapter-opening cause asserted (W7-001, W7-015)
for rid, cv in (("W7-001", "14:1"), ("W7-015", "17:1")):
    add(rid, "boundary_rationale", "CONCERN", "tier",
        [RULE9, NOPIL, f"The row states a cause for the absent pilcrow at {cv} with INFERRED where the binding strategy records the cause as UNAVAILABLE; its conclusion (the gap decides nothing) is right."],
        old="A chapter opening accounts for that gap, so the gap decides nothing (INFERRED).", new=NOCH)

# 2. class-level WARRANT tier pattern (recorded once, on W7-001)
pat = re.compile(r"\[WARRANT-(?:onset|close):(?:near|far)\][^()]*?\b(ends?|completes?|closes?|brings|heads a new|heads a hearing|begins|is the charge|is the refusal|is the effect)\b[^()]*\(EXTRACTED\)")
cls = [f"{r['decision_id']}:{e.split(' ')[0]}" for r in rows for e in r["boundary_evidence_refs"] if pat.search(e)]
add("W7-001", "boundary_evidence_refs", "CONCERN", "tier",
    ["W7-001 boundary_evidence_refs: 'rp:Rev.14.5 [WARRANT-close:near] ... ends the description in Rev_rp.txt (EXTRACTED)' while its boundary_rationale tiers the same claim '...which ends the description (INFERRED)'",
     f"assemble.py (MEASURED) over the 15 rows: {len(cls)} WARRANT entries tier a seam reading (ends/completes/closes/brings/heads a new/begins) as EXTRACTED: " + ", ".join(cls),
     "book_strategy_Rev.md §8 rule 3: a tier word names the true tier; the quoted words are EXTRACTED, the reading that they end or open a unit is the writer's (INFERRED)"],
    reason="class-level: the same pattern stands in many WARRANT entries across W7-001..W7-015 (listed in evidence); whether each entry is split into 'EXTRACTED as to the words; INFERRED as to the seam' is one class ruling for the BOSS, and a per-entry rewrite of every list would be an unreviewable bulk change")

# 3. W7-002 rule 6 at 14:11/14:12
q1412 = rp_tok(14, 12, 0, 6); q1413 = rp_tok(14, 13, 0, 2)
add("W7-002", "boundary_rationale", "DEFECT", "row",
    ["book_strategy_Rev.md §8 rule 6: 'Where two endings remain possible, or no signal stands where a speech may end (14:11/14:12; 18:23/18:24), say so and name the signal for each.'",
     "W7-002 boundary_rationale says the end 'at 14:11 or at 14:12, stays open' but names no signal for either ending",
     f"Rev_rp.txt Rev.14.12 opens '{q1412}' with no speech formula; Rev_rp.txt Rev.14.13 opens '{q1413}', a first-person narrative verb (INFERRED as to the label)"],
    old="Where the third angel's speech ends, at 14:11 or at 14:12, stays open, and the row holds both verses either way (INFERRED).",
    new=f"Where the third angel's speech ends, at 14:11 or at 14:12, stays open (§8 rule 6): an end at 14:11 has no signal of rule 6 at the head of 14:12, whose {q1412} (rp:Rev.14.12) carries no speech formula; an end at 14:12 rests on the first-person narrative verb {q1413} (rp:Rev.14.13); the row holds both verses either way (INFERRED).")

# 4. W7-002 interior pilcrows 14:8, 14:9 without a stated conclusion
q148 = rp_tok(14, 8, 0, 5); q149 = rp_tok(14, 9, 0, 6)
o = "In RP a pilcrow stands at 14:6, 14:8, 14:9 and 14:13, per pmarks_Rev.json (EXTRACTED)."
add("W7-002", "boundary_rationale", "CONCERN", "row",
    ["pmarks_Rev.json rp_paragraph_starts holds Rev.14.8, Rev.14.9 and Rev.14.13 inside the span (check.py, MEASURED)",
     "book_strategy_Rev.md §8 rule 9: disclose every interior mark and 'say what you conclude from each separately'; the row states a conclusion for 14:13 (in its rival) but none for 14:8 or 14:9"],
    old=o, new=o + f" The pilcrows at 14:8 and 14:9 stand where the second and third angels enter, {q148} (rp:Rev.14.8) and {q149} (rp:Rev.14.9); from each the row concludes a new speaker inside the parent, not a row seam, since the verb ties each angel to the one before (INFERRED).")

# 5. wrong file for pilcrow facts
REPL = [("as Rev_rp.txt shows", "as pmarks_Rev.json records"),
        ("Rev_rp.txt has an RP pilcrow", "pmarks_Rev.json records an RP pilcrow"),
        ("Rev_rp.txt shows no RP pilcrow", "pmarks_Rev.json records no RP pilcrow"),
        (" in Rev_rp.txt (EXTRACTED)", " per pmarks_Rev.json (EXTRACTED)"),
        ("per Rev_rp.txt", "per pmarks_Rev.json")]
SENT = re.compile(r"[^.]*?pilcrow[^.]*?Rev_rp\.txt[^.]*?\(EXTRACTED\)\.?|[^.]*?Rev_rp\.txt[^.]*?pilcrow[^.]*?\(EXTRACTED\)\.?")
for r in rows:
    for field in ("boundary_rationale", "strongest_rejected_alternative"):
        s = r[field]
        ms = [m for m in SENT.finditer(s)]
        if not ms: continue
        a, b = ms[0].start(), ms[-1].end()
        old = s[a:b].strip(); new = old
        for x, y in REPL: new = new.replace(x, y)
        assert "Rev_rp.txt" not in new, (r["decision_id"], new)
        verses = sorted(set(re.findall(r"\b1[4-7]:\d+\b", old)))
        add(r["decision_id"], field, "DEFECT", "byte",
            [RPZERO, f"The row tiers RP pilcrow facts at {', '.join(verses)} as EXTRACTED from Rev_rp.txt, a file whose bytes hold no pilcrow; the positions themselves agree with pmarks_Rev.json rp_paragraph_starts (check.py, MEASURED), so only the named source is wrong"],
            old=old, new=new)

# 6. rule 9: conclusion drawn from the absent pilcrow at a chapter's first verse
for rid, cv in (("W7-004", "15:1"), ("W7-005", "15:1"), ("W7-007", "16:1"), ("W7-008", "16:1")):
    add(rid, "boundary_rationale", "DEFECT", "row",
        [RULE9, NOPIL, f"The row concludes from the absent RP pilcrow at {cv}, a chapter's first verse, that the gap 'informs the seam weakly'"],
        old="That gap coincides with a chapter opening and informs the seam weakly (INFERRED).", new=NOCH)

# 7. W7-004 event-order wording
add("W7-004", "boundary_rationale", "CONCERN", "wording",
    ["book_strategy_Rev.md §8 rule 4: 'Describe the order in which the text narrates. Do not say that one vision's events come before, after, during or again with another's'",
     "W7-004 treats 14:14-14:16 and 14:17-14:20 as two units and places the agent of 14:17 'after the reaping of 14:16'"],
    old="a new agent after the reaping of 14:16 (INFERRED)", new="a new agent in the verse the text narrates next to the reaping of 14:16 (INFERRED)")

# 8. W7-006 rival rejection contradicts the row's own reading of 15:2
aid = rp_tok(15, 3, 1, 2); leg = row_quote("W7-006", "boundary_rationale", "rp:Rev.15.3")
eid = rp_tok(15, 5, 3, 4)
o = seg("W7-006", "strongest_rejected_alternative", "and it falls because the hymn stays with its introduction at 15:2", "(INFERRED).")
add("W7-006", "strongest_rejected_alternative", "CONCERN", "row",
    ["W7-006 boundary_rationale: '15:2 lacks a speech verb to head a hymn row (INFERRED)' and the speech form stands at 15:3; the rival is rejected because 'the hymn stays with its introduction at 15:2'",
     "book_strategy_Rev.md §6 notes: 'A hymn is a row of its own only when its introduction verse opens it and a narrative verb closes the scene after it; otherwise it stays in the row of the scene it answers.'",
     f"Rev_rp.txt Rev.15.3 holds '{aid}' and '{leg}'; Rev_rp.txt Rev.15.5 holds '{eid}' (assemble.py slices, MEASURED): a 15:3-15:4 row meets that form test, so the rejection needs another ground"],
    old=o, new=f"and it meets the form test of book_strategy_Rev.md §6 for a hymn row of its own, since {aid} and {leg} (rp:Rev.15.3) stand in its first verse and the narrative verb {eid} (rp:Rev.15.5) follows its last (EXTRACTED); it falls because {aid} (rp:Rev.15.3) names no new subject, so the singers are the victors of 15:2 and the hymn stays in the row of the scene it answers (INFERRED).")

# 9. W7-007 case label tiered EXTRACTED
add("W7-007", "boundary_evidence_refs", "DEFECT", "tier",
    ["book_strategy_Rev.md §8 rule 3: 'A grammatical label (mood, tense, person, case) is your reading of the bytes and is INFERRED: no morphology layer is staged.'",
     "W7-007 boundary_evidence_refs rp:Rev.15.7 entry: '... inside a genitive phrase in Rev_rp.txt (EXTRACTED)'"],
    list_sub=("inside a genitive phrase in Rev_rp.txt (EXTRACTED)", "in Rev_rp.txt (EXTRACTED), inside a phrase read as genitive (INFERRED: a case label, §8 rule 3)"))

# 10. W7-008 AUDITION carried as the onset device at a verse outside cal_no_onset
add("W7-008", "boundary_evidence_refs", "CONCERN", "row",
    ["strategy_plan_Rev.json cal_no_onset verses_web (67 verses) does not hold 16:1 (check.py, MEASURED); rev_device_inventory.json citation_sweep_constants family_role: AUDITION = 'evidence'",
     "book_strategy_Rev.md §10 C1: 'a row's first verse, when it claims an onset device, is in cal_no_onset verses_web'",
     "book_strategy_Rev.md device table, AUDITION line: 'evidence: opens a row only with a new speaker or scene; alone at 16:1 it opens P28 (graded C)'",
     "W7-008's WARRANT-onset:near entry names AUDITION as the onset device; its rationale's 'Opening face' sentence gives the new speech act from the sanctuary, which is the ground the strategy allows"],
    list_sub=("heads the verse, AUDITION in rev_device_inventory.json (EXTRACTED)",
              "heads the verse, AUDITION in rev_device_inventory.json, an evidence family and none of the onset families of cal_no_onset, whose verse list lacks 16:1; the onset rests on the new speaker from the sanctuary, as book_strategy_Rev.md allows for AUDITION at 16:1 (EXTRACTED as to the files; INFERRED as to the new speaker)"))

# 11. ordinals attributed to the device inventory
_dev0 = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))["formulae"]["bowl_execheen_phialen"]
_bq = sorted(set(_dev0["quotes_rp"].values())); assert len(_bq) == 1 and all(_bq[0] in wit["rp"][rl._k(r)] for r in _dev0["verses_rp"])
ORD = ["rev_device_inventory.json formulae.bowl_execheen_phialen: patterns " + " and ".join(_dev0["pattern"]) + f"; quotes_rp {_bq[0]} at all {len(_dev0['verses_rp'])} verses (probe3.py and assemble.py, MEASURED): no numeral in the pattern or the quotes",
       "rev_device_inventory.json how_these_are_used: 'Numerals are not counted, so a member's ordinal is read in the text, not here'"]
add("W7-010", "boundary_rationale", "DEFECT", "tier", ORD,
    old="the BOWL formula with its ordinal in rev_device_inventory.json (EXTRACTED)", new="the BOWL formula in rev_device_inventory.json, with its ordinal read in Rev_rp.txt (EXTRACTED)")
add("W7-010", "boundary_evidence_refs", "DEFECT", "tier", ORD,
    list_sub=("is BOWL with ordinal in rev_device_inventory.json (EXTRACTED)", "is BOWL in rev_device_inventory.json, its ordinal read in Rev_rp.txt (EXTRACTED)"))
add("W7-010", "strongest_rejected_alternative", "DEFECT", "tier", ORD,
    old="because the ordinal and the BOWL formula at 16:4 start a new member, per rev_device_inventory.json (EXTRACTED)",
    new="because the ordinal at 16:4 in Rev_rp.txt and the BOWL formula at 16:4 in rev_device_inventory.json start a new member (EXTRACTED as to both files; INFERRED as to the new member)")
add("W7-011", "boundary_rationale", "DEFECT", "tier", ORD,
    old="BOWL with its ordinal in rev_device_inventory.json (EXTRACTED)", new="BOWL in rev_device_inventory.json, with its ordinal read in Rev_rp.txt (EXTRACTED)")
add("W7-011", "boundary_evidence_refs", "DEFECT", "tier", ORD,
    list_sub=("is BOWL with ordinal in rev_device_inventory.json (EXTRACTED)", "is BOWL in rev_device_inventory.json, its ordinal read in Rev_rp.txt (EXTRACTED)"))
add("W7-012", "strongest_rejected_alternative", "DEFECT", "tier", ORD,
    old="because bowl five has its own ordinal and formula at 16:10, per rev_device_inventory.json (EXTRACTED)",
    new="because bowl five has its own ordinal at 16:10 in Rev_rp.txt and its own BOWL formula there in rev_device_inventory.json (EXTRACTED)")

# 12. W7-011 departure sentence without tier word or RP quotation
q164 = row_quote("W7-010", "strongest_rejected_alternative", "rp:Rev.16.4")
o = "RP and SBLGNT have a 3sg verb of becoming with no stated subject after the rivers and springs; the WEB has 'they became'."
add("W7-011", "device_notes", "DEFECT", "tier",
    ["book_strategy_Rev.md §8 rule 3 (every reading and denial carries its tier word; a grammatical label is INFERRED) and rule 10 (where the WEB departs in person or number, quote RP, disclose the WEB wording)",
     "rev_web_departures.v1.json departure_list Rev.16.4 disclosure_line is this sentence byte for byte (probe2.py, MEASURED); the row gives it no tier word, no file and no RP slice",
     "run_validator_suite.py universals flag: [10].device_notes 'with no stated subject after the rivers and spr'",
     f"Rev_web_clean.txt Rev.16.4 holds 'they became' (check.py, rev_lib.web_quote_found, MEASURED); Rev_rp.txt Rev.16.4 holds '{q164}'"],
    old=o, new=f"rev_web_departures.v1.json records at 16:4 that RP and SBLGNT have a 3sg verb of becoming with no stated subject after the rivers and springs, RP {q164} (rp:Rev.16.4), while the WEB has 'they became' (web:Rev.16.4) (EXTRACTED as to the file and the wording; the person and number are INFERRED).")

# 13. W7-011 rival rejection overstated against the strategy's hymn-row test
q165 = rp_tok(16, 5, 0, 2); q168 = rp_tok(16, 8, 0, 3); q166 = row_quote("W7-011", "boundary_rationale", "rp:Rev.16.6")
o = "It falls because the hymn names the judgement of 16:4 as its theme and so cannot stand apart from it (INFERRED)."
add("W7-011", "strongest_rejected_alternative", "CONCERN", "row",
    ["book_strategy_Rev.md §6 notes: 'A hymn is a row of its own only when its introduction verse opens it and a narrative verb closes the scene after it; otherwise it stays in the row of the scene it answers.'",
     f"Rev_rp.txt Rev.16.5 opens '{q165}'; Rev_rp.txt Rev.16.8 opens '{q168}', a narrative verb with a new subject follows in that verse (assemble.py slices, MEASURED): the rival meets the form test, so 'cannot stand apart' is stronger than the row's evidence"],
    old=o, new=f"The rival meets the form test of book_strategy_Rev.md §6 for a hymn row, since {q165} (rp:Rev.16.5) heads its first verse and {q168} (rp:Rev.16.8) brings a new subject after its last (EXTRACTED). It falls on content: {q166} (rp:Rev.16.6) answers the blood of 16:4, so the hymn stays in the row of the scene it answers (INFERRED).")

# 14. W7-014 inference tiered EXTRACTED
o = seg("W7-014", "boundary_rationale", "The saying at 16:15 breaks in", "as Rev_rp.txt reads (EXTRACTED).")
n = o.replace(", so the verb of 16:14 frames the interjection, as Rev_rp.txt reads (EXTRACTED).", ", as Rev_rp.txt reads (EXTRACTED); so the verb of 16:14 frames the interjection (INFERRED).")
assert n != o
add("W7-014", "boundary_rationale", "CONCERN", "tier",
    ["book_strategy_Rev.md §8 rule 3: the tier word names the true tier; 'so the verb of 16:14 frames the interjection' is the writer's reading, tiered EXTRACTED with the quoted words"], old=o, new=n)

# 15. W7-015 the voice of 16:17: end signal not named
gg = row_quote("W7-015", "boundary_rationale", "rp:Rev.16.17").split()[-1]; eg = rp_tok(16, 18, 1, 2)
assert gg in wit["rp"][(16, 17)]
o = seg("W7-015", "boundary_rationale", "At 16:18 the THEOPHANY_CATALOGUE", "(INFERRED).")
add("W7-015", "boundary_rationale", "CONCERN", "row",
    ["book_strategy_Rev.md §8 rule 6: 'A speech's end is argued from these signals, each named in the row where it stands'",
     f"Rev_rp.txt Rev.16.17 ends the voice's speech with '{gg}'; Rev_rp.txt Rev.16.18 opens with the verb '{eg}' and a new subject (assemble.py slices, MEASURED); the row names the catalogue at 16:18 but not the end signal of the speech"],
    old=o, new=o + f" The voice's speech {gg} (rp:Rev.16.17) ends where the narrative verb {eg} (rp:Rev.16.18) brings a new subject (INFERRED).")

# ---------- rows_checked
dev = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
pm = json.load(open(SP + r"\Rev\pmarks_Rev.json", encoding="utf-8"))
starts = set(pm["rp_paragraph_starts"]); signs = set(pm["sbl_variant_sites"])
def greek_count(r):
    n = 0
    for v in r.values():
        for s in ([v] if isinstance(v, str) else v if isinstance(v, list) else []):
            if isinstance(s, str): n += len(GR.findall(s))
    return n
NOTES = json.load(open(W + r"\notes.json", encoding="utf-8"))
STEPS = ["1 seam from both sides", "2 devices", "3 hymns, speech extent and speakers", "4 series, transitions and proclamations",
         "5 parents, typing and confidence", "6 narrated order, reception and allusions", "7 quotations and tiers"]
fid = collections.defaultdict(list)
for f in findings: fid[f["row_id"]].append(f["id"])
rows_checked = []
items = open(W + r"\items.jsonl", "w", encoding="utf-8", newline="\n")
for i, r in enumerate(rows):
    rid = r["decision_id"]; nt = NOTES[rid]
    checks = [{"step": STEPS[k], "result": nt[k]} for k in range(6)]
    checks.append({"step": STEPS[6], "result": f"{greek_count(r)} Greek runs in the row collate byte-exact at their cited RP or SBLGNT verse (check.py, MEASURED); " + nt[6] + (f" Findings: {', '.join(fid[rid])}." if fid[rid] else " No finding on this row.")})
    rec = {"row_id": rid, "checks": checks}
    rows_checked.append(rec)
    items.write(json.dumps({"reviewer": "L1", "execution_id": "rev_review_l1_w7_a1#e1", "rows_sha256": rows_sha, **rec,
                            "finding_ids": fid[rid], "accepted": False}, ensure_ascii=False) + "\n")
    items.flush()
    json.dump({"next": rows[i + 1]["decision_id"] if i + 1 < len(rows) else "DONE", "saved": i + 1},
              open(W + r"\cursor.json", "w", encoding="utf-8", newline="\n"))
items.close()

T = json.load(open(W + r"\targets.json", encoding="utf-8"))
tool_runs = json.load(open(W + r"\tool_runs.json", encoding="utf-8"))
rep = json.load(open(W + r"\W7_rows.jsonl.validator_report.json", encoding="utf-8"))
regc = collections.Counter(f.get("class") for f in rep["register"]["flags"])
for t in tool_runs:
    if t["tool"] == "run_validator_suite.py": t["result"] += f"; register flag classes {dict(regc)}"

summary = {"defects": sum(f["kind"] == "DEFECT" for f in findings), "concerns": sum(f["kind"] == "CONCERN" for f in findings),
           "by_tier": {k: sum(f["tier"] == k for f in findings) for k in ("byte", "row", "tier", "wording")}}
deliv = {"attempt_id": "rev_review_l1_w7_a1", "execution_id": "rev_review_l1_w7_a1#e1", "book": "Rev", "lane": "L1", "part": "W7",
         "model_ordered": "claude-opus-5-5",
         "rows_file": {"path": "Rev/writer_landed/W7/W7_rows.jsonl", "sha256": rows_sha},
         "rows_reviewed": [r["decision_id"] for r in rows], "findings": findings, "rows_checked": rows_checked,
         "target_answers": T, "tool_runs": tool_runs, "greek_collation": None, "summary": summary,
         "unresolved_uncertainty": json.load(open(W + r"\uncertain.json", encoding="utf-8")),
         "e19_selfreport": "This lane ran no listing and no glob: no directory listing, no Glob tool, no recursive search, no shell wildcard; every Read and Grep named one exact file path from the brief, and every script opened pinned files by exact path. The work\\ directory the brief said existed was not found when the row copy was first attempted (DirectoryNotFoundException); it was created inside the authorized OUT with New-Item -Force, without any existence check or listing.",
         "limit": "one lens; candidate-only, non-authorizing research review"}
# Greek collation over the whole deliverable: each run must be a substring of an RP or SBLGNT verse 13:18-17:1
def all_strings(o):
    if isinstance(o, str): yield o
    elif isinstance(o, dict):
        for v in o.values(): yield from all_strings(v)
    elif isinstance(o, list):
        for v in o: yield from all_strings(v)
hay = [t for w in ("rp", "sbl") for (c, v), t in wit[w].items() if (13, 18) <= (c, v) <= (17, 1)]
inv_patterns = set(p for p in dev["formulae"]["bowl_execheen_phialen"]["pattern"])
n = 0; miss = []
for s in all_strings(deliv):
    for m in GR.finditer(s):
        q = m.group(0).rstrip(" ,.;·'’")
        if not q: continue
        n += 1
        if not any(q in h for h in hay) and q not in inv_patterns:
            miss.append(q)
deliv["greek_collation"] = {"strings_checked": n, "all_found": not miss, "misses": miss,
    "method": "assemble.py: every Greek-script run in this deliverable (including the rows' own text inside exact_correction old/new) matched as an exact substring of a Rev_rp.txt or Rev_sbl.txt verse line in 13:18-17:1 loaded by rev_lib.load_witnesses (the device-inventory's unaccented BOWL pattern strings are matched against rev_device_inventory.json instead); every Greek string added by this lane was sliced from Rev_rp.txt tokens or copied from a row quotation already collated at its cited verse by check.py"}
data = json.dumps(deliv, ensure_ascii=False, indent=1)
assert "\r" not in data
open(OUT + r"\lens_L1_W7.json", "w", encoding="utf-8", newline="\n").write(data + "\n")
print("findings", len(findings), summary, "greek", n, "miss", len(miss), "sha256", hashlib.sha256((data + "\n").encode("utf-8")).hexdigest())
