"""Lane C1 final: remaining slices, defect list, strategy_check_c1.json, delta record, final_message.md, LF normalisation."""
import json, re, sys
sys.dont_write_bytecode = True
from c1_common import *
assert not verify_all()
al = load_actslib()
W = al.load_witnesses(); RP, SBL, WEB = W["rp"], W["sbl"], W["web"]
def k(s): c, v = s.split(":"); return (int(c), int(v))
U = {n: json.load(open(os.path.join(OUT, "unit_%s.json" % n), encoding="utf-8")) for n in ("tiling", "numbering", "witness", "devices", "audit")}
md = rt("md"); mdl = md.split("\n"); plan = rj("plan"); inv = rj("devinv")
X = {}
# remaining checks
l319 = mdl[318]; st15 = plan["scrutiny_targets"][14]
X["target15_md_equals_plan"] = l319 == "- **%s**: %s" % (st15["target"], st15["disposition"])
pars = [(c[0], c[1].split("-")[0], c[1].split("-")[1]) for c in ([x.strip() for x in l.strip().strip("|").split("|")] for l in mdl[236:277])]
def pof(v):
    for p, a, b in pars:
        if k(a) <= k(v) <= k(b): return p
X["contested_closures_inside_one_parent"] = {s: pof(s.split("/")[0]) == pof(s.split("/")[-1]) for s in ["2:41/2:42", "4:31/4:32", "4:37/5:1", "5:11/5:12", "8:1/8:2", "13:3/13:4", "18:22/18:23", "24:27/25:1"]}
pstarts = {a for p, a, b in pars}; pends = {b for p, a, b in pars}
we = [("16:10", "16:17"), ("20:5", "20:15"), ("21:1", "21:18"), ("27:1", "28:16")]
X["we_edges_at_parent_edges"] = {"onsets_at_parent_start": [a for a, b in we if a in pstarts], "ends_at_parent_end": [b for a, b in we if b in pends]}
X["logos_euxanen_formula"] = {"rp": inv["formulae"]["logos_euxanen"]["verses_rp"], "sbl": inv["formulae"]["logos_euxanen"]["verses_sbl"], "gap_sbl": inv["formulae"]["logos_gap_euxanen"]["verses_sbl"]}
X["sbl_19_20"] = SBL[(19, 20)]; X["rp_19_20"] = RP[(19, 20)]
X["edge_13_38_39"] = {"rp_13_39_head": RP[(13, 39)][:75], "sbl_13_38_tail": SBL[(13, 38)][-75:]}
src = {"2:16 Ἰωήλ": "Ἰωήλ" in RP[(2, 16)], "2:25 Δαυὶδ": "Δαυὶδ" in RP[(2, 25)], "8:28 Ἠσαΐαν": "Ἠσαΐαν" in RP[(8, 28)], "13:33 ψαλμῷ τῷ δευτέρῳ": "ψαλμῷ τῷ δευτέρῳ" in RP[(13, 33)],
       "15:15 τῶν προφητῶν": "τῶν προφητῶν" in RP[(15, 15)], "28:25 Ἠσαΐου τοῦ προφήτου": "Ἠσαΐου τοῦ προφήτου" in RP[(28, 25)]}
X["quotation_sources_named_by_text_rp"] = src
X["quotation_and_letter_edges_rp"] = {v: RP[k(v)][:45] for v in ["2:16", "2:25", "8:32", "13:33", "13:34", "13:35", "15:15", "15:16", "28:25", "28:26", "15:23", "23:26"]}
X["quotation_and_letter_tails_rp"] = {v: RP[k(v)][-40:] for v in ["2:21", "2:28", "8:33", "13:35", "15:18", "28:27", "15:29", "23:30"]}
X["md_names_quotation_sources"] = {w: md.count(w) for w in ("Joel", "Isaiah", "Amos", "psalm", "Psalm")}
chk = {"ἐδεξάμεθα@28:21": "ἐδεξάμεθα" in RP[(28, 21)], "Ἀξιοῦμεν@28:22": "Ἀξιοῦμεν" in RP[(28, 22)], "ἡμῶν@28:25": "ἡμῶν" in RP[(28, 25)], "ἡμῶν@20:21": "ἡμῶν" in RP[(20, 21)],
       "τῷ ἀριθμῷ@16:5": "τῷ ἀριθμῷ" in RP[(16, 5)], "ἐσχάτου τῆς γῆς@1:8": "ἐσχάτου τῆς γῆς" in RP[(1, 8)], "ἐσχάτου τῆς γῆς@13:47": "ἐσχάτου τῆς γῆς" in RP[(13, 47)],
       "uttermost parts of the earth@1:8": "uttermost parts of the earth" in WEB[(1, 8)], "uttermost parts of the earth@13:47": "uttermost parts of the earth" in WEB[(13, 47)]}
X["correction_slices_verified"] = chk
assert all(chk.values()), chk
FIND10 = "the same: RP 15:33 ends RP 15:33 «ἀδελφῶν πρὸς τοὺς ἀποστόλους.», and RP 15:35 opens RP 15:35 «"
FIND09 = "All 18 pinned inputs were verified by sha256 before use"
X["find_counts_extra"] = {FIND10: md.count(FIND10), FIND09: md.count(FIND09)}
MDF = "SP\\Acts\\strategy_candidate\\book_strategy_Acts.a1.md"
A = U["audit"]; N = U["numbering"]; Wt = U["witness"]; D = U["devices"]; T = U["tiling"]
nos = [x for x in A["measured_without_script"] if x[0] not in (409, 430)]
defects = [
 {"id": "C1-D01", "section": "md §2 (disclosure list), §3 shift table, §10 C9; plan for_fable_end_review; D2", "kind": "count_vs_definition",
  "finding": "The md says the two Greek witnesses divide eight adjacent pairs differently, by its own definition 'at least two words that one witness prints at the end of a verse and the other at the head of the next'. Measured over every adjacent pair both witnesses print: 4 pairs meet that definition exactly (2:10/2:11, 2:47/3:1, 3:19/3:20, 5:39/5:40); 3 more meet it only after alignment, with a variant inside the moved run (13:32/13:33, 13:38/13:39, 24:18/24:19); 25:7/25:8 does not meet it (both witnesses end 25:7 with the same words; τοῦ Παύλου stands mid-verse in RP 25:7 and at the head of SBLGNT 25:8), as the md's own row concedes ('a two-word variant, not a clean shift'). No further pair of two or more words was found.",
  "evidence": {"strict_exact": Wt["strict_shift_pairs"], "alignment_ge2": N["shift_pairs_ge2"], "alignment_artifacts_checked_by_slice": {"17:32/17:33": Wt["edges"]["17:32/17:33"], "21:5/21:6": Wt["edges"]["21:5/21:6"]}, "25:7/25:8": Wt["edges"]["25:7/25:8"], "13:38/13:39": X["edge_13_38_39"], "scripts": ["c1_s04_numbering.py", "c1_s05_witness.py"]},
  "judgement": {"options": ["(a) say seven adjacent pairs, restate the definition as 'after skeleton alignment, allowing a variant inside the moved run', and keep 25:7/25:8 as a separately labelled boundary-adjacent variant outside the count (edit §2 disclosure list, §3 line 152, §10 C9 and the plan's for_fable_end_review question)", "(b) keep eight but widen the stated definition so that it truly covers 25:7/25:8 (words standing in different verses near a boundary), and say so in every place the count appears", "either way, pin the measured list in a Phase 0 file before C9's check is built (the md already says this list must first be pinned)"]}},
 {"id": "C1-D02", "section": "md §2 lane S sweeps", "kind": "sweep_incomplete",
  "finding": "The ἀριθμός sweep lists RP 4:4 5:36 6:7 11:21; the stem ἀριθμ- also stands at 16:5 (τῷ ἀριθμῷ). The label reads as the lemma, so the list is incomplete; it holds only for the nominative form.",
  "evidence": {"arithm_stem_rp": Wt["sweeps"]["arithm_stem_rp"], "script": "c1_s05_witness.py"},
  "exact_correction": {"file": MDF, "find": "ἀριθμός (number): RP 4:4 5:36 6:7 11:21 (5:36 is inside Gamaliel's speech).", "replace": "ἀριθμός (number), nominative form: RP 4:4 5:36 6:7 11:21 (5:36 is inside Gamaliel's speech); the stem also stands at 16:5 (τῷ ἀριθμῷ), already a churches notice."}},
 {"id": "C1-D03", "section": "md §5 P32", "kind": "false_negative_claim",
  "finding": "'first-person plural resumes here after none in RP from 20:16 to 20:38 (MEASURED, s03)' is false as worded: RP 20:21 has ἡμῶν (inside Paul's speech). It holds only for the narrator's voice, which is INFERRED.",
  "evidence": {"first_plural_rp_20_16_to_20_38": Wt["sweeps"]["first_plural_rp_20_16_to_20_38"], "script": "c1_s05_witness.py"},
  "exact_correction": {"file": MDF, "find": "first-person plural resumes here after none in RP from 20:16 to 20:38 (MEASURED, s03; narrator use INFERRED)", "replace": "first-person plural narration resumes here; from 20:16 to 20:38 RP's only first-person plural form is ἡμῶν at 20:21, inside Paul's speech (MEASURED, s03; narrator use INFERRED)"}},
 {"id": "C1-D04", "section": "md §5 P41", "kind": "false_claim",
  "finding": "'28:16 ... the last first-person plural verb (MEASURED, s03)' is false as worded: RP 28:21 ἐδεξάμεθα and RP 28:22 Ἀξιοῦμεν are first-person plural verbs (the Roman Jews' speech). It holds only for the narrator.",
  "evidence": {"first_plural_rp_after_28_16": Wt["sweeps"]["first_plural_rp_after_28_16"], "rp_28_22_head": D["rp_28_22"][:40], "scripts": ["c1_s05_witness.py", "c1_s06_devices.py"]},
  "exact_correction": {"file": MDF, "find": "28:16 arrival in Rome; the last first-person plural verb (MEASURED, s03)", "replace": "28:16 arrival in Rome; the narrator's last first-person plural verb (MEASURED, s03; later first-person plural forms stand only in speech: ἐδεξάμεθα at 28:21, Ἀξιοῦμεν at 28:22, ἡμῶν at 28:25)"}},
 {"id": "C1-D05", "section": "md §1 rivals (geographic)", "kind": "overstated_claim",
  "finding": "'\"Judea and Samaria\" co-occur only at 1:8 and 8:1' overstates: the phrase stands only there, but 9:31, a panel notice, also names both (RP Ἰουδαίας καὶ Γαλιλαίας καὶ Σαμαρείας; WEB 'Judea, Galilee, and Samaria'). The rival test should see 9:31.",
  "evidence": {"judea_samaria_rp": Wt["sweeps"]["judea_samaria_rp"], "judea_and_samaria_web_phrase": Wt["sweeps"]["judea_and_samaria_web"], "web_9_31_head": A["web_9_31"][:60], "script": "c1_s05_witness.py"},
  "exact_correction": {"file": MDF, "find": "\"Judea and Samaria\" co-occur only at 1:8 and 8:1", "replace": "\"Judea and Samaria\" stands as a phrase only at 1:8 and 8:1 (9:31, a panel notice, also names both, with Galilee between)"}},
 {"id": "C1-D06", "section": "md §1 weaknesses (12:25)", "kind": "tier_stronger_than_evidence",
  "finding": "'the stem διακονι- at 11:29 and 12:25 makes an inclusio with the famine mission (MEASURED)' tiers an interpretation as MEASURED and implies the stem is distinctive; it stands in 8 verses (1:17, 1:25, 6:1, 6:4, 11:29, 12:25, 20:24, 21:19). The occurrences are MEASURED; the inclusio is INFERRED.",
  "evidence": {"diakoni_stem_rp": Wt["sweeps"]["diakoni_stem_rp"], "script": "c1_s05_witness.py"},
  "exact_correction": {"file": MDF, "find": "the stem διακονι- at 11:29 and 12:25 makes an inclusio with the famine mission (MEASURED)", "replace": "the stem διακονι- at 11:29 and 12:25 (MEASURED; it also stands at 1:17, 1:25, 6:1, 6:4, 20:24 and 21:19) is read as an inclusio with the famine mission (INFERRED)"}},
 {"id": "C1-D07", "section": "md §1 rivals (geographic)", "kind": "quotation_not_a_witness_slice",
  "finding": "'\"end of the earth\"' is set in quotation marks but is not the WEB's wording (WEB 1:8 and 13:47 read 'uttermost parts of the earth'); the measured fact is the Greek ἐσχάτου τῆς γῆς at 1:8 and 13:47, which holds.",
  "evidence": {"eschatou_tes_ges_rp": Wt["sweeps"]["eschatou_tes_ges_rp"], "web_1_8_tail": A["web_1_8"][-35:], "slices_verified": {k2: v for k2, v in chk.items() if "earth" in k2 or "γῆς" in k2}, "script": "c1_s05_witness.py"},
  "exact_correction": {"file": MDF, "find": "\"end of the earth\" occurs only at 1:8 and 13:47 (MEASURED)", "replace": "ἐσχάτου τῆς γῆς (WEB \"uttermost parts of the earth\") occurs only at 1:8 and 13:47 (MEASURED)"}},
 {"id": "C1-D08", "section": "md passim (OW-18 provenance)", "kind": "measured_without_script",
  "finding": "%d MEASURED claims name no script (the tier legend names four lane-S scripts collectively, so which one measured each claim is not stated); 'MEASURED by slicing', 'MEASURED from pmarks_Acts.json' and '(MEASURED, §5 check)' name a method or source, not a script." % len(nos),
  "evidence": {"lines": nos, "script": "c1_s07_audit.py"},
  "judgement": {"options": ["(a) append the measuring script to each listed claim (s03, s04, s05 or gen_strategy.py)", "(b) add one sentence under the tier legend stating which script measured every claim that names none, if one script did", "(c) re-tier as EXTRACTED those that read an inventory (e.g. line 190's tallies are read from pmarks_Acts.json)"]}},
 {"id": "C1-D09", "section": "md Provenance and limits", "kind": "number_neither",
  "finding": "'All 18 pinned inputs' is a number of two or more digits that is neither an Acts measurement nor labelled lineage (it counts lane S's own pin table, which is not pinned to this lane).",
  "evidence": {"line": 491, "script": "c1_s07_audit.py"},
  "exact_correction": {"file": MDF, "find": FIND09, "replace": "All 18 inputs pinned in lane S's brief were verified by sha256 before use (REPORTED by lane S)"}},
 {"id": "C1-D10", "section": "md §3 zone slices", "kind": "garbled_text",
  "finding": "The 15:33-35 bullet repeats its references ('RP 15:33 ends RP 15:33', 'RP 15:35 opens RP 15:35'); the quotations themselves are true slices.",
  "evidence": {"line": 140, "rp_15_33_tail": Wt["slices"]["rp_15_33_tail"], "rp_15_35_head": Wt["slices"]["rp_15_35_head"]},
  "exact_correction": {"file": MDF, "find": FIND10, "replace": "the same: the RP verse before ends RP 15:33 «ἀδελφῶν πρὸς τοὺς ἀποστόλους.», and the verse after opens RP 15:35 «"}},
 {"id": "C1-D11", "section": "md §2 CITATION row, §10 C4", "kind": "quotation_extent_unstated",
  "finding": "The md names ten CITATION formula verses (1:20 2:16 2:25 2:34 7:42 7:48 13:35 15:15 23:5 28:25) but states a quotation extent only for six spans (C4: 2:16-2:21, 2:25-2:28, 8:32-8:33, 13:33-13:35, 15:15-15:18, 28:25-28:27); 1:20, 2:34, 7:42, 7:48 and 23:5 get no extent, and no quotation records the source the text itself names (RP names Joel at 2:16, David at 2:25, Isaiah at 8:28 and 28:25, the second psalm at 13:33, the prophets at 15:15). The six stated spans and both letters (15:23-15:29, 23:26-23:30) lie in one parent each (measured).",
  "evidence": {"citation_pairs": "SP inventory CITATION_PAIRS (10)", "same_parent_spans": D["same_parent_spans"], "sources_in_rp": src, "md_mentions": X["md_names_quotation_sources"], "scripts": ["c1_s06_devices.py", "c1_s08_final.py"]},
  "judgement": {"options": ["(a) extend C4 with sliced extents for the quotations at 1:20, 2:34, 7:42, 7:48 and 23:5 and add the source the text names to each C4 span", "(b) state that C4 is not exhaustive and that every other quotation follows §2 rule 6 with its extent argued by the rows, each row recording the source the text names"]}},
]
dk = {}; NX = sum(1 for d in defects if "exact_correction" in d); NJ = sum(1 for d in defects if "judgement" in d)
for d in defects: dk[d["kind"]] = dk.get(d["kind"], 0) + 1
numbers_audit = []
L = {"c1_s03_tiling.py": set(range(237, 278)) | set(range(362, 374)) | {20, 41, 197, 198, 375}, "c1_s06_devices.py": {38, 45, 49, 52, 53, 78, 172, 191, 192, 193, 194, 279, 297},
     "c1_s04_numbering.py": {114, 115, 116}}
for ln, num, ctx in A["numbers"]:
    cls, scr = None, None
    for s, lines in L.items():
        if ln in lines: cls, scr = "acts_measured", s
    if ln == 12: cls, scr = "acts_measured", "c1_s05_witness.py (99 guillemet slices) + c1_s03_tiling.py (41 WEB opening words) = 140"
    if ln in (36, 119, 139, 313): cls = "reference (chapter or verse number; also checked: %s)" % ("c1_s05_witness.py" if ln == 36 else "c1_s03_tiling.py" if ln == 119 else "c1_s05_witness.py")
    if ln in (356, 390, 399, 466, 467, 468, 469, 470, 471, 473): cls = "locator (list ordinal, section or method-record line; not a figure; method record not pinned)"
    if ln == 491: cls = "neither (DEFECT C1-D09)"
    numbers_audit.append({"line": ln, "number": num, "class": cls or "UNCLASSIFIED", "script": scr})
unclassified = [x for x in numbers_audit if x["class"] == "UNCLASSIFIED"]
out = {
 "lane": "C1", "attempt_id": "acts_strategy_check_c1_a1", "execution_id": "acts_strategy_check_c1_a1#e1", "model": "claude-opus-5-5", "grader_role": "grader_fallback (OW-25), authority OW-48",
 "verdict": "not_fit",
 "verdict_basis": "%d DEFECTs stand (%d with an exact correction, %d for judgement); structure, tiling, numbering zones, tokens, device tables, mark tallies, coverage and plan-md agreement all re-measure clean." % (len(defects), NX, NJ),
 "validator": {"runs": 1, "command": "python -B Acts/_validate_strategy_acts.py --md Acts/strategy_candidate/book_strategy_Acts.a1.md --plan Acts/strategy_candidate/strategy_plan_Acts.a1.json (cwd SP)", "verdict": "GREEN", "problems": [], "exit": 0, "parents": 41, "parts": 12, "parent_seam_straddles_all_disclosed": 29, "off_face_token_lines": 0, "unreal_token_refs": 0, "note": "GREEN is structural; it did not and cannot catch C1-D01..D11, which are claims about the text"},
 "tiling": {"script": "c1_s03_tiling.py", "web_face_from_web_file_equals_actslib_WEB_VERSES": T["web_file_equals_actslib_WEB_VERSES"], "web_verses": T["web_file_verse_lines"], "empty_markers": T["web_file_empty_markers"], "chapters_count_ne_last_verse": T["chapters_count_ne_last_verse"],
            "parents_tile_1004_exactly_once": T["parents_tile_exactly_once"], "parts_tile_1004_exactly_once": T["parts_tile_exactly_once"], "parent_and_part_counts_all_equal_set_membership": not T["problems"], "parents_md_vs_plan_mismatch": T["parents_md_vs_plan_mismatch"], "parts_md_vs_plan_mismatch": T["parts_md_vs_plan_mismatch"],
            "internal_parent_seams_measured_equal_declared": all(p[5] for p in T["parts_measured"]), "parts_break_no_parent": all(not p[4] for p in T["parts_measured"]), "panels": T["panels"], "spans_running_across_empty_markers": T["parents_running_across_empty_markers"],
            "contested_closures_inside_one_parent": X["contested_closures_inside_one_parent"], "row_boundary_inside_a_verse": "none: every span is whole-verse C:V and no row is pre-placed", "problems": T["problems"]},
 "numbering": {"script": "c1_s04_numbering.py", "identity_throughout": N["offmap_identity_throughout"], "ref_offset_zero_throughout": N["offmap_ref_offset_zero_throughout"], "zones": N["offmap_zones"], "zone_kind_counts": N["offmap_zone_kind_counts"],
               "counts": N["counts"], "every_zone_disposed": not N["offmap_zone_refs_not_disposed"], "md_zone_kinds_equal_offmap": all(v[0] for v in N["md_zone_kinds_vs_offmap"].values()), "md_zone_text_equals_plan": all(N["md_zone_text_equals_plan"].values()),
               "dispositions_true": "measured true: P10/W04 and P20/W07 run across 8:37 and 15:34 with counts excluding them; P37 excludes 24:7; 19:41 closes P29; 28:29 inside P41",
               "tagged_tokens": N["tagged_tokens"], "token_violations": N["tagged_token_violations"], "untagged_Acts_refs": "only the seven zone keys in md §3 and the plan's zone_dispositions", "dual_or_mt_oshb_tokens": "none (the word 'dual' appears only in the two 'no dual' rules, lines 118 and 347)",
               "D2_measure": {"strict_exact": Wt["strict_shift_pairs"], "alignment_ge2": N["shift_pairs_ge2"], "alignment_ge2_rejected_by_slice": ["17:32/17:33 (only καί crosses)", "21:5/21:6 (verb variant, no common run)"], "named_pairs": N["md_named_shift_pairs_found"], "one_word_alignment_hits_unverified": N["shift_pairs_eq1"], "phase0_pinned_files_mention_shifts": N["phase0_pinned_files_shift_mentions"]}},
 "witnesses_and_language": {"scripts": ["c1_s05_witness.py", "c1_s06_devices.py", "c1_s08_final.py"], "guillemet_quotations": Wt["md_guillemet_quotes"], "quotation_checks": Wt["quotes_checked"], "quotation_failures": [q for q in Wt["quote_failures"] if q[1] != "UNATTRIBUTED"], "non_quotation_guillemet": "line 394 «quotation» (a word, not a slice)",
                            "slice_count_140": "99 guillemet slices + 41 WEB opening words = 140 (true)", "named_differences": {v: {"diff": d["in_pmarks_diff"], "sign": d["sign"], "ops": d["ops"]} for v, d in Wt["named_diffs"].items()},
                            "zone_slices": {kk: Wt["slices"][kk] for kk in ("rp_8_36_tail", "rp_8_38_head", "rp_15_33_tail", "rp_15_35_head", "rp_19_41", "sbl_19_40_tail", "rp_24_6", "rp_24_7", "rp_24_8_head", "sbl_24_6", "sbl_24_8_head", "sbl_28_28_tail", "sbl_28_30_head", "web_raw_markers")},
                            "zone_statements_true": True, "act24_untestable": "ACT24.csv's own 24:6 and 24:8 are not pinned; Acts_rp.txt holds 24:7 (1005 lines) consistent with the merge claim; the md tiers the separate file's text UNAVAILABLE (true)",
                            "unstaged_claims_tiered_MEASURED": A["measured_on_unstaged"], "growth_formula_sbl": X["logos_euxanen_formula"], "rp_19_20": X["rp_19_20"], "sbl_19_20": X["sbl_19_20"],
                            "quotation_letter_edges_rp": X["quotation_and_letter_edges_rp"], "quotation_letter_tails_rp": X["quotation_and_letter_tails_rp"],
                            "web_division_24_18": "WEB 24:18 holds 'certain Jews from Asia', so WEB divides 24:18/24:19 as RP; the md's 'not determinable from the slices' is honest but determinable (note, not a defect)", "sweeps": Wt["sweeps"]},
 "devices_and_marks": {"script": "c1_s06_devices.py", "family_table_equals_inventory": D["family_table"], "formulae": [D["inv_total_formulae"], D["inv_formulae_len"]], "edges_measured_equal_md_line_101": D["edges_measured"], "same_parent_pairs": D["same_parent_pairs"], "same_parent_spans": D["same_parent_spans"],
                       "nt_claims": D["nt_claims"], "speech_address_claims": D["speech_address_claims"], "angel_8_26_in_vision_angel_control": D["angel_8_26_in_vision_angel_control"], "rp_9_43_starts_egeneto_de": D["rp_9_43_starts_egeneto_de"],
                       "tallies": {kk: D[kk] for kk in ("rp_starts", "rp_mid_n", "web_starts", "web_starts_on_printed", "web_starts_off", "web_mid", "overlap", "rp_only", "web_only_printed", "sign_verses", "diff_verses", "sign_no_diff", "diff_no_sign", "fn_verses", "fn_on_empty")},
                       "independence_check": T["independence"], "speech_address_at_parent_start": D["speech_address_at_parent_start"], "we_overlay": D["we_overlay"], "we_edges_at_parent_edges": X["we_edges_at_parent_edges"],
                       "mark_types_conflated": "no", "e23": "no seam rests on WEB paragraphing, a footnote, a sign site, chapter division, capitals or punctuation; WEB-paragraph mentions in §5 are absences only (8:4, 12:25, 18:24, 21:27, 22:30); chapter-first notes say the pilcrow silence is no evidence. Note: P32, P39 and P41 list a first-person-plural change in seam evidence without the 'no ground' tag P23 carries; §2 rule 5 forbids it as ground, so adding that tag would remove the ambiguity (not counted as a defect)",
                       "pilcrow_role": "an RP pilcrow is cited beside an independent onset at every non-chapter-first parent onset; none stands alone (24 of 40; the other 16 are chapter-first)"},
 "numbers_audit": {"script": "c1_s07_audit.py", "count": len(numbers_audit), "unclassified": unclassified, "neither": [x for x in numbers_audit if x["class"].startswith("neither")], "items": numbers_audit},
 "coverage": {"script": "c1_s07_audit.py", "scrutiny_targets_verbatim": A["scrutiny_targets_verbatim_equal_readiness"], "scrutiny_targets_in_md7": {**A["md7_targets_present"], "28:17-31 (28:25-28; 28:29; open ending)": X["target15_md_equals_plan"]}, "scrutiny_text_equals_plan": {**A["md7_text_equals_plan"], "28:17-31 (28:25-28; 28:29; open ending)": X["target15_md_equals_plan"]},
              "scrutiny_disposition_lengths": A["scrutiny_disposition_lengths"], "device_items_verbatim": A["device_items_verbatim"], "device_items_sections": A["device_items_sections"], "device_items_in_md2_equal_plan": A["device_items_disp_equal_md"], "device_items_disposition_lengths": A["device_items_disposition_lengths"],
              "hardness_boundary_risks_in_section7": A["hardness_risks_in_section7"], "dispositions_say_something": True},
 "provenance": {"script": "c1_s07_audit.py", "measured_tags": A["measured_total"], "measured_without_script": nos, "stronger_than_evidence": ["C1-D03", "C1-D04", "C1-D05", "C1-D06", "C1-D07", "D1 wording 'membership defect' (see phase0_defect_claims)"]},
 "plan_md_agreement": {"parents": not T["parents_md_vs_plan_mismatch"], "parts": not T["parts_md_vs_plan_mismatch"], "internal_parent_seams": True, "lens": A["plan_lens"], "md_lens_line": A["md_lens_line"], "zone_dispositions": all(N["md_zone_text_equals_plan"].values()), "cal_no_onset_verses": A["cal_no_onset_verses"], "md_rule2": A["md_rule2_line"], "agree": True},
 "phase0_defect_claims": {
   "D1": {"value": "partly true", "evidence": "By the inventory's stated rule (a family's pairs are the RP hits of its member formulae, closed skeleton patterns), 13:36 is in (προσετέθη matches member prosetethe; RP 13:36 is David's burial, 'was added to his fathers') and 2:47 is out (RP 2:47 reads the active προσετίθει, which matches no member pattern). Both facts are true; the rule is applied correctly, so the 'membership defect' lies in the rule's reach (a semantic false positive and an uncovered form), not in a misapplication. The inventory itself lists 13:36 under SUMMARY_NOTICE pairs_without_web_trigger.", "script": "c1_s06_devices.py"},
   "D2": {"value": "partly true", "evidence": "13:32/13:33 and 5:39/5:40 are true re-divisions. Full measured list: exact 2:10/2:11, 2:47/3:1, 3:19/3:20, 5:39/5:40; after alignment with internal variants 13:32/13:33, 13:38/13:39, 24:18/24:19; 25:7/25:8 does not meet the stated definition. No pinned Phase 0 file records verse-division shifts (0 mentions in pmarks, offset map, device inventory, verse check, verse inventory); unpinned Phase 0 files not checked.", "scripts": ["c1_s04_numbering.py", "c1_s05_witness.py"]},
   "D3": {"value": "true", "evidence": "pmarks_Acts.json rp_paragraph_starts and rp_paragraph_midverse hold no verse-1 entry: 0 of 28 chapter-first verses (1:1 included). Acts_rp.txt carries no pilcrow at all (0 ¶ characters; removed at staging), so it cannot re-measure D3 independently; whether the silence is an edition fact or a staging artefact needs the RP source CSV, which is not pinned.", "script": "c1_s06_devices.py"}},
 "defects": defects, "defect_count_by_kind": dk,
 "extra_checks": {"correction_slices_verified": chk, "find_strings_unique": {**A["find_counts"], **X["find_counts_extra"]}},
 "what_i_could_not_verify": ["lane S's scripts and outputs (s03_measure.py, s04_more.py, s05_shifts.py, gen_strategy.py, s03_out.json, s05_out.json) and report.json (tested_shapes, phase0_defects): not pinned to this lane", "BIBLE_CHUNKING_METHOD.v9.md line numbers 230-234 and 316 and their sliced first words (§10 table): not pinned", "ACT24.csv's own 24:6 and 24:8 text and the RP source CSV's chapter-start pilcrows (D3 artefact question)", "the SBLGNT apparatus, the Western text, Codex Bezae and the ancient versions: not staged; the md tiers no claim about them MEASURED", "Luke 24:36-53 and the Pauline parallels: not staged; the md tiers them REPORTED", "INFERRED narrative descriptions in §5 close-side cells: the other lane's method, not mine", "one-word alignment hits (14 pairs) were not sliced; they are below the md's two-word threshold"],
 "e19_selfreport": "I ran no listing and no glob, no recursive search and no existence check; every file was opened by its exact path from the brief or by a name I wrote in OUT. Grep was used only on two exact file paths (acts_lib.py, greek_lib.py) with no glob or type filter. One inline python -B -c command read strategy_check_c1.json inside OUT to confirm counts, a deviation from the brief rule that scripts live in OUT; it read nothing else and wrote nothing.",
 "tool_calls_used": 51, "limit": "about 55 tool calls, at most 2 validator runs (1 used)",
}
sha_check = wjson("strategy_check_c1.json", out)
delta = {"schema": "m8_review_delta.v1", "reviewer_id": "lane_C1", "execution_id": "acts_strategy_check_c1_a1#e1",
         "input_identities": {kk: v[1] for kk, v in P.items()}, "previous": None,
         "completed_units": [{"id": n, "file": "unit_%s.json" % n, "sha256": sha(open(os.path.join(OUT, "unit_%s.json" % n), "rb").read())} for n in ("tiling", "numbering", "witness", "devices", "audit")] + [{"id": "final", "file": "strategy_check_c1.json", "sha256": sha_check}],
         "next_cursor": None, "pending_checks": [], "status": "ready_for_final_check", "accepted": False}
wjson("delta_001.json", delta)
fm = "\n".join([
 "# Lane C1 final message (acts_strategy_check_c1_a1#e1, claude-opus-5-5, grader_fallback OW-25, authority OW-48)",
 "- Verdict: not_fit (%d DEFECTs stand: %d with an exact correction, %d for judgement)." % (len(defects), NX, NJ),
 "- DEFECTs by kind: " + ", ".join("%s %d" % (a, b) for a, b in dk.items()) + ".",
 "- Validator: GREEN, no problems (1 run); it is structural and did not reach these text claims.",
 "- Clean on re-measure: tiling (41 parents, 12 parts, 1004 WEB verses once each, set counts), seams, panels, zones and tokens, device table, mark tallies, coverage, plan-md agreement; all 140 slices true.",
 "- Phase 0 claims: D1 partly true; D2 partly true (7 pairs re-divide, 25:7/25:8 fails the stated definition); D3 true on pmarks, untestable on Acts_rp.txt.",
 "- strategy_check_c1.json sha256 %s" % sha_check,
 "- I ran no listing and no glob.",
 ""])
wout("final_message.md", fm)
names = ["c1_common.py", "c1_s01_pins.py", "c1_show.py", "c1_s02_struct.py", "c1_s02b_peek.py", "c1_s03_tiling.py", "c1_s04_numbering.py", "c1_s05_witness.py", "c1_s06_devices.py", "c1_s07_audit.py", "c1_s07_finds_gen.py", "c1_s08_final.py",
         "validator_run1.txt", "md_111_300.txt", "md_301_495.txt", "peek.txt", "s05_out.txt", "s06_out.txt", "s07_out.txt", "finds.json", "unit_tiling.json", "unit_numbering.json", "unit_witness.json", "unit_devices.json", "unit_audit.json", "strategy_check_c1.json", "delta_001.json", "final_message.md"]
crs = {}
for nm in names:
    p = os.path.join(OUT, nm)
    b = open(p, "rb").read()
    if b.count(b"\r"):
        open(p, "wb").write(b.replace(b"\r\n", b"\n").replace(b"\r", b"\n"))
    crs[nm] = open(p, "rb").read().count(b"\r")
print("CR after normalise", sum(crs.values()), "files", len(crs))
print("unclassified numbers", len(unclassified), unclassified[:5])
print("strategy_check_c1.json", sha_check, "final_message lines", len(fm.strip().split("\n")))
print(fm)
