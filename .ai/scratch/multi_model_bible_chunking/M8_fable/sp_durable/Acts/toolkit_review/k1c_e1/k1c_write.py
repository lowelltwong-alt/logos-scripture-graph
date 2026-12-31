"""K1C record writer. Usage: k1c_write.py s4|s5|s6 TOOL_CALLS. Rewrites OUT/toolkit_review_k1c.json at each stage (E-29)."""
import hashlib, json, os, sys
OUT = os.path.dirname(os.path.abspath(__file__))
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
A = os.path.join(SP, "Acts"); K = os.path.join(A, "toolkit_review", "k1_e1")
stage, calls = sys.argv[1], int(sys.argv[2])
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
TKT = open(os.path.join(A, "tools", "TOOLKIT.md"), encoding="utf-8").read()
K1 = json.load(open(os.path.join(K, "toolkit_review_k1.json"), encoding="utf-8"))
NU = json.load(open(os.path.join(OUT, "k1c_numbers.json"), encoding="utf-8"))
RU = json.load(open(os.path.join(OUT, "k1c_rules.json"), encoding="utf-8"))
ids = {}
for rel in (r"Acts\tools\TOOLKIT.md", r"Acts\toolkit_review\k1_e1\toolkit_review_k1.json", r"Acts\toolkit_review\k1_e1\k1_measured.json",
            r"Acts\toolkit_review\k1_e1\k1_strategy.json", r"Acts\toolkit_review\k1_e1\k1_numbers.py", r"Acts\acts_start_readiness.v1.json",
            r"Acts\Acts_rp.txt", r"Acts\Acts_sbl.txt", r"Acts\Acts_web_clean.txt", r"Acts\pmarks_Acts.json", r"Acts\web_greek_offset_map.json",
            r"Acts\verse_inventory.json", r"Acts\acts_device_inventory.json", r"Acts\acts_stage_report.json", r"Acts\tools\acts_lib.py",
            r"Acts\phase0_lanes\BRIEF_K1.md", r"Acts\phase0_lanes\BRIEF_K1C.md", r"campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md"):
    ids[rel.replace("\\", "/")] = sha(os.path.join(SP, rel))
scripts = {n: sha(os.path.join(OUT, n)) for n in ("k1c_pins.py", "k1c_peek.py", "k1c_first.py", "k1c_probe.py", "k1c_rules.py", "k1c_numbers.py", "k1c_write.py")}
D1 = {"id": "K1C-D1", "section": "4_numbers",
      "finding": "Line 256 (check_universals.py row) carries the number 8 in the example \"of the 8 verses\". It is not an Acts figure re-measured anywhere, it is not labelled as lineage, and it is not a setting of the tool (it illustrates input the rule ignores). Under the brief every `neither` number is a DEFECT; it also leaves line 14's claim (no figure from another book unless labelled lineage) unbacked for this number.",
      "evidence": "k1c_numbers.py: 292 numbers audited (digits and spelled numerals); 222 acts_measured, 69 tool_setting, 1 neither (L256 '8'), 0 mismatches.",
      "exact_correction": {"find": "a domain-size digit (\"of the 8 verses\") does not count", "replace": "a domain-size digit (as in \"of the N verses\", N written in digits) does not count"}}
o1f = "(RP participle against SBLGNT finite verb; 'of Jesus' in SBLGNT only; MEASURED by measure_a2_acts.py)"
o1r = "(RP participle against SBLGNT finite verb; 'of Jesus' in SBLGNT only; each difference MEASURED by measure_a2_acts.py, the participle and finite-verb reading INFERRED)"
o2f = "At 26:28 the witnesses differ in the infinitive (MEASURED by measure_a2_acts.py)"
o2r = "At 26:28 the witnesses differ in one verb and RP has one word more (each difference MEASURED by measure_a2_acts.py; that the differing verb is an infinitive in both is INFERRED)"
D2 = {"id": "K1C-D2", "section": "6_provenance",
      "finding": "Two scrutiny targets put a grammatical classification under MEASURED: line 184 (16:6, 'RP participle against SBLGNT finite verb ... MEASURED by measure_a2_acts.py') and line 187 (26:28, 'differ in the infinitive (MEASURED ...)'). The word-level differences reproduce on the bytes, but the toolkit's own rule (line 293: no morphology layer is staged; a grammatical claim is the author's reading, not a measured fact) and its own practice at 7:14-7:43 (line 178, 'its kind INFERRED') and 13:48 (line 182, 'that the difference is the verb's number is INFERRED') make the classification INFERRED. The label is stronger than its evidence (OW-18).",
      "evidence": "k1c_rules.py at acts_lib.skeleton: 16:6 RP-only ['διελθοντεσ', 'την'] vs SBLGNT-only ['διηλθον']; 26:28 RP-only ['εφη', 'γενεσθαι'] vs SBLGNT-only ['ποιησαι'] (RP Unlicense; SBLGNT CC BY 4.0). Both find strings occur once in TOOLKIT.md. The scrutiny text is generated from the plan (line 113: the plan is the contract), so a toolkit-only edit would part it from the plan.",
      "judgement": {"options": [
          "A (recommended): amend the two scrutiny texts in strategy_plan_Acts.json / book_strategy_Acts.md, re-run _validate_strategy_acts.py, and regenerate TOOLKIT.md with gen_toolkit_acts.py; the regenerated lines should read as in option B.",
          "B: guarded toolkit-only edits, recording the divergence from the plan: find " + json.dumps(o1f, ensure_ascii=False) + " replace " + json.dumps(o1r, ensure_ascii=False) + "; find " + json.dumps(o2f, ensure_ascii=False) + " replace " + json.dumps(o2r, ensure_ascii=False) + ".",
          "C: rule that line 293's duty binds only where a grammatical claim carries a boundary (these two are disclosures), and accept the wording with a recorded note; this leaves the tier inconsistent with lines 178 and 182."]}}
defects = list(K1["defects"]) + [D1] + ([D2] if stage == "s6" else [])
finds = {d["id"]: d["exact_correction"]["find"] for d in defects if "exact_correction" in d}
finds.update({"K1C-D2/option_B_1": o1f, "K1C-D2/option_B_2": o2f})
uniq = {k: TKT.count(v) for k, v in finds.items()}
r = RU
rules = {"method": "each rule's data premise re-measured on the pinned bytes by k1c_rules.py (acts_lib.skeleton for Greek comparison; witness bytes never normalized)", "checked": [
 {"line": "54-55", "rule": "no chapter 29, no verse 0 (REFS arm RED outside the ranges)", "measured": {k: r[k] for k in ("R.range.RP", "R.range.SBL", "R.range.WEB")}, "result": "consistent"},
 {"line": "25, 104, 259", "rule": "WEB ref = RP ref; sweep.py RP refs carry their WEB counterpart, RP 24:7 none (null)", "measured": r["R.sets"], "result": "consistent: RP-WEB = {24:7}, WEB-RP = {}"},
 {"line": "26, 56-58, 240, 254", "rule": "8:37 and 15:34 are no verse on any face; a web: ref at an empty marker names no WEB verse", "measured": {"web_fn_only_markers": r["R.web_fn_only_markers"], "sets": r["R.sets"]}, "result": "consistent: neither verse in RP, SBLGNT or the WEB verse set; the three WEB marker lines carry only [fn]"},
 {"line": "59-62, 104, 242, 255", "rule": "SBLGNT prints no 19:41, 24:7, 28:29: an sbl: ref there is a fabrication; an absence claim there passes", "measured": r["R.sets"], "result": "consistent: WEB-SBL = {19:41, 28:29}; 24:7 in neither WEB nor SBLGNT"},
 {"line": "30, 198", "rule": "a row holding 28:29 quotes RP and discloses SBLGNT's absence", "measured": r["P.28:29"], "result": "consistent"},
 {"line": "243", "rule": "check_role_tokens: the RP zone is 24:7, the WEB zone is empty", "measured": r["R.sets"], "result": "consistent"},
 {"line": "74-76", "rule": "a sign's presence at a verse is in pmarks sbl_variant_sites", "measured": r["R.sign_sites_eq_bytes"], "result": "consistent: 677 = 677, sets equal"},
 {"line": "77-78", "rule": "RP carries no critical sign, double bracket, U+037E or pilcrow", "measured": r["R.rp_marks_absent"], "result": "consistent: none found"},
 {"line": "239", "rule": "no language_zones member: Acts is Greek at every verse and every zone is at offset 0", "measured": {"greek": r["R.greek_every_verse"], "offsets": r["R.offset_values"]}, "result": "consistent"},
 {"line": "254", "rule": "NEIGHBOR-ONLY WARN inert: no chapter has an offset", "measured": r["R.offset_values"], "result": "consistent"},
 {"line": "220, 243, 255", "rule": "verse_inventory.json is on the WEB face (check_role_tokens and check_refs_mirror refuse otherwise)", "measured": r["R.face_fields"].get("verse_inventory.json", [])[:1], "result": "consistent: numbering_face=WEB"},
 {"line": "240", "rule": "DEVICE arm reads 10 _PAIRS families from the inventory; claim arms on 2, the other 8 named", "measured": r["R.pairs_families"], "result": "consistent on the inventory side; that the code arms exactly those 2 is deferred to code review"},
 {"line": "246", "rule": "ngram7 fails closed unless attribution.greek and attribution.english are non-blank strings; none of four docstring keys is an inventory key", "measured": {"attribution": r["R.attribution_lines"], "keys_present": r["R.top_keys_absent"]}, "result": "consistent: both lines present; all four keys absent"},
 {"line": "196, 217", "rule": "the merged RP sequence joins two RP files (ACT.csv, ACT24.csv)", "measured": r["R.stage_two_rp_files"], "result": "consistent (named in the stage report)"},
 {"line": "200", "rule": "(2) growth notices with logos and euxanen at 6:7, 12:24, 19:20 (rule itself INFERRED, for Fable)", "measured": r["P.growth_notices"], "result": "premise consistent: both words in each RP verse"},
 {"line": "184", "rule": "the 16:15/16:16 seam rests on Egeneto de", "measured": r["P.16:16_open"], "result": "consistent: RP and SBLGNT 16:16 open with it"}],
 "defects": 0, "not_byte_checkable": ["governance rules (lines 36-37, 65-73, 82, 101-103, 296-330): rulings, not data premises", "lines 63-64, 195, 197: that the staged RP 24:6 and 24:8 are the main file's text (ACT.csv and ACT24.csv are not pinned)"]}
prov = {"method": "every MEASURED / EXTRACTED / verified label in TOOLKIT.md re-measured from the pinned bytes by k1c_rules.py (independent of K1's provenance_measures, which agree)", "checked": [
 {"line": 177, "claim": "4:25 SBLGNT's skeleton is the longer", "measured": r["P.4:25"], "result": "reproduced (114 > 83 chars)"},
 {"line": 177, "claim": "'at the apostles' feet' at 4:35, 4:37, 5:2", "measured": r["P.apostles_feet"], "result": "reproduced in RP and SBLGNT"},
 {"line": 178, "claim": "7:14 word order; 7:16, 7:43 names (kind INFERRED)", "measured": {k: r["P." + k] for k in ("Acts.7.14", "Acts.7.16", "Acts.7.43")}, "result": "reproduced; tiering correct"},
 {"line": 180, "claim": "9:7 no RP/SBLGNT difference; 22:9 RP adds a clause", "measured": {"9:7": r["P.Acts.9.7"], "9:7_bytes": NU["aux_section6"], "22:9": r["P.Acts.22.9"]}, "result": "reproduced at the skeleton, the level line 37 defines for an RP/SBLGNT difference (9:7 is not in rp_sbl_differences); the bytes differ in edition formatting (capitalisation at least). Not a defect: no wording difference."},
 {"line": 182, "claim": "13:32/13:33 verse-division shift; 13:48 verb (number INFERRED)", "measured": {"13:32/33": r["P.13:32/33"], "13:48": r["P.Acts.13.48"]}, "result": "reproduced; tiering correct"},
 {"line": 183, "claim": "RP closes a sentence at 15:17, full 15:18; SBLGNT runs 15:17 into a short 15:18", "measured": {"ends": r["P.15:17_end_chars"], "15:18": r["P.Acts.15.18"]}, "result": "reproduced (RP 15:17 ends with a full stop; 15:18 10 vs 3 skeleton words)"},
 {"line": 184, "claim": "16:6 RP participle vs SBLGNT finite verb; 'of Jesus' SBLGNT only (MEASURED)", "measured": {"16:6": r["P.Acts.16.6"], "16:7": r["P.Acts.16.7"]}, "result": "word differences reproduced; the grammatical classification is under MEASURED: DEFECT K1C-D2"},
 {"line": 185, "claim": "17:26 RP 'blood' absent from SBLGNT", "measured": r["P.17:26_blood"], "result": "reproduced"},
 {"line": 186, "claim": "20:28 RP 'of the Lord and God', SBLGNT 'of God'", "measured": r["P.Acts.20.28"], "result": "reproduced"},
 {"line": 187, "claim": "26:28 the witnesses differ in the infinitive (MEASURED)", "measured": r["P.Acts.26.28"], "result": "word difference reproduced (RP also has one word more); the classification is under MEASURED: DEFECT K1C-D2"},
 {"line": 188, "claim": "27:14 wind's name; 28:16 RP reads more; diasoth- chain across 27:44/28:1", "measured": {"27:14": r["P.Acts.27.14"], "28:16": r["P.Acts.28.16"], "diasoth": r["P.διασωθ"]}, "result": "reproduced"},
 {"line": 189, "claim": "28:31 carries no growth formula", "measured": r["P.28:31_growth"], "result": "reproduced"},
 {"line": 198, "claim": "28:29 RP and WEB print it; SBLGNT does not", "measured": r["P.28:29"], "result": "reproduced"},
 {"line": 202, "claim": "Acts scores 3 on connections (EXTRACTED, readiness record)", "measured": r["R.readiness"], "result": "reproduced: track.scores.connections = 3"},
 {"line": 202, "claim": "one call told three times, Cornelius's story twice (MEASURED sweeps)", "measured": r["P.web_sweeps"], "result": "reproduced by WEB phrase sweeps ('Saul, Saul' 9:4, 22:7, 26:14; 'kill and eat' 10:13, 11:7); the sweeps are not named in the toolkit"},
 {"line": 246, "claim": "none of the four docstring keys is an inventory key (MEASURED by this generator)", "measured": r["R.top_keys_absent"], "result": "reproduced"},
 {"line": "29, 38, 92", "claim": "MEASURED here / the file's own count / the file's own report", "measured": "K1 sections 1-2 (NUM.19_41_skel, WIT.dev_sign_pairs, DEV.reading_sa)", "result": "tiers honest; carried from K1"},
 {"line": "18, 44-45, 329", "claim": "Book facts 'verified'; every byte-level absence byte-swept", "measured": "K1 sections 1-2", "result": "holds except the sentence K1-D1 already corrects; no new defect"},
 {"line": 14, "claim": "no figure from another book unless labelled lineage", "measured": NU["summary"], "result": "holds for every number except L256 '8' (K1C-D1)"}],
 "defects": ["K1C-D2"]}
deferred = {}
for n in NU["numbers"]:
    if n["class"] == "tool_setting":
        deferred.setdefault(n["tool"], []).append({"line": n["line"], "value": n["value"], "setting": n["setting"]})
deferred_notes = ["L252 'n up to 12': book figure measured (plan W01-W12); that the test's REAL-arm loop bound is 12 is code.",
    "L240: that citation_sweep.py arms exactly RESURRECTION_KERYGMA and VISION (inventory side measured).",
    "Generator-act claims (gen_toolkit_acts.py not pinned): L13 'no figure there was typed in'; L44-45 the generator byte-swept every absence and refuses on failure; L248 'this generator asserts each set'; L253 'This generator asserts that every NEW text stands'; L290 'this generator runs it on probe strings'; L246 'MEASURED by this generator' (premise reproduced here)."]
nums = [{k: n.get(k) for k in ("text", "line", "class", "script", "measured", "value", "basis", "tool", "setting", "spelled") if n.get(k) is not None} for n in NU["numbers"]]
by_sec = {"1_book_facts": 1, "2_data_files_and_encoding": 1, "3_strategy": 0, "4_numbers": 1, "5_rules": 0, "6_provenance": 1 if stage == "s6" else None}
rec = {"schema": "acts_toolkit_review_k1c.v1", "attempt_id": "acts_toolkit_review_k1c_a1", "execution_id": "acts_toolkit_review_k1c_a1#e1",
 "model": "claude-opus-5-5", "grader_role": "grader_fallback (OW-25)", "authority": "OW-48 (ledger lines 4165-4224); authorization_ref lowell_chat_2026-12-09_m8_opus_orchestration_acts_mark_luke",
 "status": "ready_for_final_check" if stage == "s6" else "partial", "accepted": False,
 "verdict": "not_fit" if stage == "s6" else "PENDING",
 "verdict_basis": "fit_to_accept only if no DEFECT stands (BRIEF_K1 verdict rule). Standing: K1-D1, K1-D2 (carried), K1C-D1 (section 4), K1C-D2 (section 6).",
 "defect_count_by_section": by_sec,
 "carried_from_k1": {"record": "SP/Acts/toolkit_review/k1_e1/toolkit_review_k1.json", "sha256": ids["Acts/toolkit_review/k1_e1/toolkit_review_k1.json"], "defect_ids": [d["id"] for d in K1["defects"]], "sections_done_by_k1": ["1_book_facts", "2_data_files_and_encoding", "3_strategy"], "k1_lane_incident": "K1-INC-1 (empty inline heredoc; hard stop)"},
 "input_identities": ids, "scripts": scripts,
 "numbers_audit": nums, "numbers_audit_summary": NU["summary"], "numbers_audit_rules": {
   "classes": "acts_measured (re-measured by a named script, value given; enumeration counts in the same sentence count as measured, as in K1) / lineage / neither (DEFECT) / tool_setting (a number the toolkit's own sentence ties to a named tool; not a defect; deferred)",
   "excluded": "verse and chapter refs, dates, digests, ledger ids (brief), plus identifiers and labels (P01, W01, S1-S5, Phase 0, claude-opus-5-5, PYTHONUTF8=1, file names); excluded_digits_by_category counts matched spans, not numbers",
   "spelled": "spelled numerals audited because the E-65 floor cannot see a number written in words (TOOLKIT line 324); determiners, pronouns, mark names and OW-19 ruling wording are excluded and listed",
   "k1_first_pass_fixes": ["licence-string enumeration cut fixed (now 2 = 2)", "Phase 0 / PYTHONUTF8=1 / claude-opus-5-5 / Acts.C.1 / 1..last-number / bare '29' in '15:20, 29' excluded", "offset 0 (L239) and 2 / 8 families (L240) measured", "code-line locations audited as tool_setting instead of excluded", "first-1 in [first-1, last+1] recovered as tool_setting"]},
 "spelled_excluded": NU["spelled_excluded"],
 "deferred_to_code_review": {"tool_settings_by_tool": deferred, "notes": deferred_notes},
 "rules": rules if stage in ("s5", "s6") else "PENDING (section 5)",
 "provenance": prov if stage == "s6" else "PENDING (section 6)",
 "defects": defects, "find_uniqueness_in_TOOLKIT_md": uniq,
 "what_i_could_not_verify": ["Tool settings and code facts (69 tool_setting numbers; L239 HARD set; L231-233 'state it from the code'): the code lane reads the code.",
   "Generator-act claims (L13, L44-45, L248, L253, L290): gen_toolkit_acts.py is not pinned to this lane.",
   "Lines 27, 63-64, 195, 197: the RP merge provenance and that the staged RP 24:6/24:8 are the main file's text (ACT.csv, ACT24.csv not pinned).",
   "Line 202 'opening overlaps Luke 24:36-53' (REPORTED; Luke not staged) and 'speeches cite scripture at length' (qualitative, no figure).",
   "Lines 231-233: the Rom V1 clearance by the main M8 session on 2026-12-09 is campaign history, not in the pinned bytes.",
   "9:7: the byte difference was confirmed but not characterised beyond capitalisation of the first word."],
 "e19_selfreport": "This lane ran no listing, no glob, no recursive search and no existence probe; the Glob and Grep tools were not used. Every pinned path was opened by the exact path in BRIEF_K1C.md; OUT files are this lane's own. Three tool outputs over the display limit were read back from the harness's own tool-results files, whose paths the harness printed. No inline Python: every Python run named a script file in OUT.",
 "tool_calls_used": calls, "limit": "about 35 (BRIEF_K1C)",
 "next_cursor": {"s4": "section_5_rules", "s5": "section_6_provenance", "s6": "none: sections 4-6 complete; status ready_for_final_check (not acceptance)"}[stage]}
p = os.path.join(OUT, "toolkit_review_k1c.json")
with open(p, "w", encoding="utf-8", newline="\n") as f:
    json.dump(rec, f, ensure_ascii=False, indent=1); f.write("\n")
print(stage, "verdict", rec["verdict"], "defects", [d["id"] for d in defects], "uniq", uniq, "numbers", len(nums), "sha256", sha(p))
