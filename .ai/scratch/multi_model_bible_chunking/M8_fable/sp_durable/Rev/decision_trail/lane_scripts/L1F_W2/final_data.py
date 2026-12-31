# Lane L1F W2: the prose parts of the deliverable (ASCII only; no Greek is typed here).
import json

SPREV = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev"
WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1F_W2\work"
MODEL = "Fable"
E19 = ("I ran no listing and no glob. Every Read, Grep and script open named one exact file path given in the brief or a file of my own under OUT\\work; "
       "no directory was passed as a path, no wildcard stood in any shell command, and no transcript, .output or compaction-summary path was opened. "
       "The harness persisted one oversized stdout of my own setup script to a tool-results file; I did not open it and re-ran the script with its output sent to OUT\\work. "
       "One disclosure: a shell line of mine chained sha256sum, wc and cat on my own three output paths (the deliverable, items.jsonl, cursor.json) after a build step that had failed before writing them, "
       "so those three exact paths were reported absent; that was not meant as an existence check, named no directory and used no wildcard.")
S = ["1 seam from both sides", "2 devices", "3 hymns, speech extent and speakers", "4 series, transitions and proclamations",
     "5 parents, typing and confidence", "6 narrated order, reception and allusions", "7 quotations and tiers"]
NOHYMN = "No hymn row and no verse of the speaker spans of strategy section 8 rule 7 (22:6-22:21, 1:7-1:8, 16:15, 19:9-19:10, 21:5-21:8) lies in %s; the row calls the voice 'the speaker' of the speech opened at 1:17 and rests nothing on WEB quotation marks."
LEX = ("Lexical scan of the row (s2_checks.py section H): none of rule 4's order words, no school name, no other biblical book and no allusion claim in %s; "
       "the figures of the verses are not identified with anyone. The one personal name in the row is in the layer label 'words-of-Jesus layer' of device_notes, which names no speaker of these verses.")


def row(rid, texts):
    assert len(texts) == 7
    return {"row_id": rid, "checks": [{"step": S[i], "result": texts[i]} for i in range(7)]}


def rows_checked(c):
    n = c["runs"]
    q = lambda rid: ("Greek runs in the row: %d, each byte-exact in the verse its token cites (s2_checks.py section A and s4_build.py; the suite's normalizer reports ok=%d fixed=0 defects=0 over the file). "
                     "Both attribution lines of strategy section 3 end device_notes and equal the inventory's attribution strings (s3_followup.py section 4). " % (n[rid], c["norm_o"]["ok"]))
    return [
        row("W2-001", [
            "Onset 1:20/2:1: 1:20 has no inventory family and no RP paragraph start; 2:1 is in the LETTER_OPENING, LETTER_COMMISSION, TADE_LEGEI and GRAPSON pairs and in cal_no_onset, with a mid-verse pilcrow only. The row says the seam rests on the commission of 2:1 alone inside the speech running from 1:17, and names the merge rival with GRAPSON at 1:19 (parent seam graded B in strategy section 5; section 7 expects medium). Close 2:7/2:8: HEARING and VICTOR pairs at 2:7; LETTER_OPENING pair and an RP verse-start pilcrow at 2:8. Both faces of both seams are argued.",
            "Inventory pairs in 2:1-2:7: 10, all listed in observed_substrate_signals; none listed that the inventory lacks. COMING_SOON at 2:5 is a hit in RP and not in SBLGNT (coming_soon_any witness_disagreements) and the row names it with no RP words and no SBLGNT reading: finding L1F-W2-001.",
            NOHYMN % "2:1-2:7",
            "C14: the only row of P04 opens at the commission verse 2:1 (LETTER_OPENING pair) and ends at the hearing verse 2:7 (HEARING pair); at 2:7 the hearing formula heads the verse and the victor saying follows in the same verse. The row cites the series register's Proclamations line for 2:1 and gives no ordinal.",
            "Span 2:1-2:7 equals parent P04; unit_type proclamation is in the section 6 list; 7 verses in one row; confidence medium on the B-graded opening seam, with the rival named, matches the medium that section 7 expects at 1:20/2:1 and is not above the row's evidence.",
            LEX % "2:1-2:7",
            q("W2-001") + "No WEB quotation. Tier: a sliced RP reading at 2:4 carries INFERRED where the file is the evidence (finding L1F-W2-002); the denial 'No narrative verb stands between that speech's opening and 4:1' stands in its own sentence as EXTRACTED from the strategy (section 7 says it of 1:17 to 4:1).",
        ]),
        row("W2-002", [
            "Onset 2:7/2:8: HEARING and VICTOR pairs at 2:7; LETTER_OPENING pair and RP verse-start pilcrow at 2:8 (parent seam graded A). Close 2:11/2:12: HEARING and VICTOR pairs at 2:11; LETTER_OPENING pair and RP verse-start pilcrow at 2:12. Both faces of both seams carry a formula family.",
            "Inventory pairs in 2:8-2:11: 7 (four at 2:8, OIDA at 2:9, VICTOR and HEARING at 2:11), all listed; no family has a pair at 2:10, which bears out the row's denial 'No device family stands at the head of 2:10'.",
            (NOHYMN % "2:8-2:11") + " Inside the row 2:10 moves from the second person singular to the plural and back (extract rows rp:Rev.2.10:1 V-PNM-2S, :12 P-2GP, :16 V-APS-2P, :18 V-FAI-2P, :22 V-PNM-2S; tier REPORTED, src A:REV.csv, decoded by C:TEGMC) and no seam is taken there, in line with section 8 rule 6.",
            "C14: the only row of P05 opens at the commission verse 2:8 and ends at the hearing verse 2:11, where the victor saying follows the hearing formula in the same verse. Register cited for 2:8; no ordinal given.",
            "Span 2:8-2:11 equals P05; unit_type proclamation; 4 verses in one row; confidence high with a formula family on both faces of both A-graded seams is borne by that evidence. The 2:9/2:10 rival is rejected on a verse count, which section 8 rule 14 bars: findings L1F-W2-003 and its field mirror L1F-W2-004.",
            (LEX % "2:8-2:11") + " 'commands about coming suffering' describes the content of 2:10 and states no order between visions.",
            q("W2-002") + "No WEB quotation. Tiers: device claims EXTRACTED from the inventory; the rival's turn INFERRED; the mark denials each in their own sentence.",
        ]),
        row("W2-003", [
            "Onset 2:11/2:12: HEARING and VICTOR pairs at 2:11; LETTER_OPENING pair and RP verse-start pilcrow at 2:12 (grade A). Close 2:17/2:18: HEARING and VICTOR pairs at 2:17; LETTER_OPENING pair and RP verse-start pilcrow at 2:18. Both faces argued.",
            "Inventory pairs in 2:12-2:17: 10; 9 are listed. COMING_SOON has a pair at 2:16 and the RP bytes carry the formula there, after the REPENT word that heads the verse; the family name stands nowhere in the row: finding L1F-W2-005. OIDA at 2:13 is named without a quotation; the inventory records that the longer OIDA formula (letter_oida_ta_erga_sou) hits RP only at 2:13 while the family (oida_any) stands in both witnesses, so the family claim holds.",
            NOHYMN % "2:12-2:17",
            "C14: the only row of P06 opens at the commission verse 2:12 and ends at the hearing verse 2:17, where the victor saying follows the hearing formula in the same verse. Register cited for 2:12; no ordinal given.",
            "Span 2:12-2:17 equals P06; unit_type proclamation; 6 verses in one row; confidence high on A-graded seams with families on both faces. The 2:13/2:14 rival (ALLA_ECHO, an evidence family, row-internal in strategy section 2) is rejected on the argument's continuity into the REPENT word of 2:16, not on length.",
            LEX % "2:12-2:17",
            q("W2-003") + "No WEB quotation. At the difference verse 2:14 the row quotes RP's elided form and discloses SBLGNT's full form with an sbl: token (rule 10). Tiers as claimed.",
        ]),
        row("W2-004", [
            "Onset 2:17/2:18: HEARING and VICTOR pairs at 2:17; LETTER_OPENING pair and RP verse-start pilcrow at 2:18 (grade A). Close 2:23/2:24 is a seam inside P07: no inventory family at 2:24 and no RP pilcrow at 2:24, both disclosed. Near side 2:23 ends in a first-person future with second-person-plural pronouns (rp:Rev.2.23:21 V-FAI-1S, :22 P-2DP, :27 P-2GP); far side 2:24 opens with the same plural pronoun, a particle and a first-person verb (rp:Rev.2.24:0 P-2DP, :2 V-PAI-1S) and names a group (tier REPORTED, src A:REV.csv, decoded by C:TEGMC). The plural address begins before the seam and the row does not weigh it: finding L1F-W2-009.",
            "Inventory pairs in 2:18-2:23: 6, all listed. REPENT has no pair at 2:21 or 2:22 (its pairs are 2:5 2:16 3:3 3:19), so the row rightly lists none there. 'speech formula 2:24 (far side)' in observed_substrate_signals is the row's own label: no inventory family stands at 2:24, and the hit of section 2's legein pattern in 2:24 is the finite third-person form at rp:Rev.2.24:22, not the first-person verb.",
            (NOHYMN % "2:18-2:23") + " The row says the change of addressee at 2:24 'ends no speech', as section 8 rule 6 requires of a speech that goes on.",
            "C14: the first row of P07 opens at the commission verse 2:18; the parent's last row (W2-005) ends at the hearing verse 2:29; no row ends at the victor verse 2:26 (section 2 ruling 1). Register cited for 2:18; no ordinal given.",
            "Span 2:18-2:23 lies inside P07 and straddles no parent seam; unit_type proclamation (the list's 'or a part of one'); P07's 12 verses are taken as two rows of 6 where section 6 allows up to three; confidence medium, with the internal seam named as an end-review question. 'nine-verse ceiling' misstates section 6 (finding L1F-W2-006); the one-row rival is rejected in part on a verse count (findings L1F-W2-007 and its field mirror L1F-W2-008).",
            (LEX % "2:18-2:23") + " The woman of 2:20 is neither named nor identified in the row's own voice.",
            q("W2-004") + "No WEB quotation. SBLGNT's wording is disclosed at the difference verse 2:20; the two RP quotations at the difference verse 2:23 are byte-identical in SBLGNT's 2:23 (s2_checks.py section A), so rule 10 asks nothing more there. The row's statement that RP and SBLGNT differ at 2:20 and 2:23 equals pmarks rp_sbl_differences for the span.",
        ]),
        row("W2-005", [
            "Onset 2:23/2:24: the same internal seam as W2-004's close; 2:24 is not in cal_no_onset and the row claims no onset device, resting the onset on a change of addressee inside the continuing speech (finding L1F-W2-009 weighs that warrant). Close 2:29/3:1: HEARING pair at 2:29; LETTER_OPENING pair at 3:1, which carries a mid-verse pilcrow and no verse-start pilcrow (a chapter's first verse; the row concludes nothing from it); parent seam graded A.",
            "Inventory pairs in 2:24-2:29: 2 (VICTOR 2:26, HEARING 2:29), both listed; no family at 2:24 or 2:25. 'speech formula 2:24 (onset)' is the row's own label (see W2-004 step 2).",
            (NOHYMN % "2:24-2:29") + " The row states that its opening verse belongs to no onset family and that the speech goes on.",
            "C14: the last row of P07 ends at the hearing verse 2:29; the victor saying opens at 2:26, three verses before it, and no row ends there. The row cites the register as continuing the proclamation opened at 2:18 and gives no ordinal.",
            "Span 2:24-2:29 lies inside P07; unit_type proclamation; 6 verses; confidence medium. The merge rival is rejected on a verse count alone (findings L1F-W2-011 and its field mirror L1F-W2-012).",
            LEX % "2:24-2:29",
            q("W2-005") + "WEB quotation at 2:27 is verbatim in Rev_web_clean.txt (exact and folded). The departure line for 2:27 stands byte for byte as rev_web_departures.v1.json gives it. SBLGNT's wording is disclosed at 2:27 and 2:28: RP's 2:27 ends with the clause that opens SBLGNT's 2:28 (measured in s4_build.py: " + str(c["clause_ok"]) + "). Tier: one sentence joins a denial and an inference under EXTRACTED (finding L1F-W2-010).",
        ]),
        row("W2-006", [
            "Onset 2:29/3:1: HEARING pair at 2:29; LETTER_OPENING pair at 3:1 with a mid-verse pilcrow before the TADE_LEGEI words and no verse-start pilcrow (a chapter's first verse; nothing concluded); grade A. Close 3:6/3:7: HEARING pair at 3:6; LETTER_OPENING pair and RP verse-start pilcrow at 3:7. Both faces argued.",
            "Inventory pairs in 3:1-3:6: 8, all listed (OIDA shares 3:1 with the commission; REPENT 3:3; VICTOR 3:5; HEARING 3:6); none listed that the inventory lacks.",
            NOHYMN % "3:1-3:6",
            "C14: the only row of P08 opens at the commission verse 3:1 and ends at the hearing verse 3:6; the victor saying stands at 3:5, one verse before it, and the row does not end there. Register cited for 3:1; no ordinal given.",
            "Span 3:1-3:6 equals P08; unit_type proclamation; 6 verses in one row; confidence high on A-graded seams. The 3:3/3:4 rival is rejected because it 'would cut the charge from its exception'; 'three-verse halves' describes the halves and is not the reason given.",
            LEX % "3:1-3:6",
            q("W2-006") + "No WEB quotation. Tiers as claimed; mark denials each in their own sentence.",
        ]),
        row("W2-007", [
            "Onset 3:6/3:7: HEARING pair at 3:6; LETTER_OPENING pair and RP verse-start pilcrow at 3:7 (grade A). Close 3:13/3:14: HEARING pair at 3:13; LETTER_OPENING pair and RP verse-start pilcrow at 3:14. Both faces argued.",
            "Inventory pairs in 3:7-3:13: 8, all listed. COMING_SOON at 3:11 heads its verse in RP and is weighed as the chief rival and rejected; strategy section 2 lists COMING_SOON among the texture signals that never open a parent.",
            NOHYMN % "3:7-3:13",
            "C14: the only row of P09 opens at the commission verse 3:7 and ends at the hearing verse 3:13; the victor saying stands at 3:12, one verse before it. Register cited for 3:7; no ordinal given.",
            "Span 3:7-3:13 equals P09; unit_type proclamation; 7 verses in one row; confidence high on A-graded seams. The 3:10/3:11 rival is rejected because the tail would be 'cut off from its commission'; 'three-verse' describes the tail.",
            LEX % "3:7-3:13",
            q("W2-007") + "No WEB quotation. Tier: a sliced RP reading at 3:11 carries INFERRED where the file is the evidence (finding L1F-W2-013).",
        ]),
        row("W2-008", [
            "Onset 3:13/3:14: HEARING pair at 3:13; LETTER_OPENING pair and RP verse-start pilcrow at 3:14 (grade A). Close 3:22/4:1: HEARING pair at 3:22; 4:1 is in the VISION_META_TAUTA, VISION and KAI_IDOU pairs and has no RP pilcrow (a chapter's first verse; nothing concluded). The row names the first-person narrative verb of 4:1 as the end signal of the speech opened at 1:17 (section 8 rule 6); section 5 grades P11's opening A.",
            "Inventory pairs in 3:14-3:22: 9, all listed. AMEN at 3:14 is a closing-family member away from the verse head (one of C1's four not-barred verses), disclosed as a self-designation that closes nothing. Of the three families at 4:1 the row names VISION_META_TAUTA, the one at the verse head.",
            "Speech end named with its signal at 4:1; no hymn row; 3:14-3:22 lies outside the speaker spans of section 8 rule 7; WEB quotation marks decide nothing in the row.",
            "C14: the only row of P10 opens at the commission verse 3:14 and ends at the hearing verse 3:22; the victor saying stands at 3:21, one verse before it. Register cited for 3:14; no ordinal given.",
            "Span 3:14-3:22 equals P10; unit_type proclamation; 9 verses in one row where section 6 allows up to three; confidence medium, with the one-row choice named as an end-review question. The reason given is content ('the interior turns stay inside one argument to one assembly'), not length. A turn the row itself describes as widening the address (3:19/3:20) is kept inside this row, while the turn at 2:24 divides P07: see finding L1F-W2-009.",
            LEX % "3:14-3:22",
            q("W2-008") + "WEB quotations at 4:1 and 3:20 are verbatim in Rev_web_clean.txt (exact and folded). Tiers as claimed; the strategy's denial about narrative verbs is carried as EXTRACTED in its own sentence.",
        ]),
    ]


def target_answers(c):
    inv = json.load(open(SPREV + "\\rev_device_inventory.json", encoding="utf-8"))["citation_sweep_constants"]
    cnt = {}
    for f in ("LETTER_OPENING", "LETTER_COMMISSION", "TADE_LEGEI", "OIDA", "VICTOR", "HEARING", "ALLA_ECHO", "REPENT"):
        vs = sorted(tuple(p) for p in inv[f + "_PAIRS"] if (2, 1) <= tuple(p) <= (3, 22))
        cnt[f] = "%d (%s)" % (len(vs), " ".join("%d:%d" % p for p in vs))
    assert all(cnt[f].startswith("7 ") for f in ("LETTER_OPENING", "LETTER_COMMISSION", "TADE_LEGEI", "OIDA", "VICTOR", "HEARING"))
    assert cnt["ALLA_ECHO"].startswith("3 ") and cnt["REPENT"].startswith("4 ")
    return [{
        "target": "2:1-3:22 seven proclamations: the seven-part formula as the tier-1 seam law",
        "rows": ["W2-001", "W2-002", "W2-003", "W2-004", "W2-005", "W2-006", "W2-007", "W2-008"],
        "follows_disposition": True,
        "evidence": [
            "C14, measured (s2_checks.py section F on the private copy and rev_device_inventory.json): each of P04 to P10 has a first row that opens at a LETTER_OPENING pair verse (2:1 2:8 2:12 2:18 3:1 3:7 3:14) and a last row that ends at a HEARING pair verse (2:7 2:11 2:17 2:29 3:6 3:13 3:22): 7 of 7. _validate_writer_part_rev.py --part W2 reports no C14 problem.",
            "Parents: the eight rows tile 2:1-3:22 exactly (51 verses; check_tiling.py GREEN) and none straddles one of the six internal parent seams; six parents are one row each and P07 is two rows (W2-004, W2-005), both typed proclamation.",
            "Formula parts, measured in s4_build.py from citation_sweep_constants inside 2:1-3:22: LETTER_OPENING " + cnt["LETTER_OPENING"] + "; LETTER_COMMISSION and TADE_LEGEI on the same seven verses; OIDA " + cnt["OIDA"] + "; VICTOR " + cnt["VICTOR"] + "; HEARING " + cnt["HEARING"] + "; ALLA_ECHO " + cnt["ALLA_ECHO"] + "; REPENT " + cnt["REPENT"] + ". That is five parts in all seven and two in some, as the disposition says; each of these hits is listed by the row that holds it.",
            "Order of the close: the hearing formula shares its verse with the victor saying at 2:7, 2:11 and 2:17 and follows it at 2:26/2:29, 3:5/3:6, 3:12/3:13 and 3:21/3:22; no row ends on a victor verse that a hearing verse follows (section 2 ruling 1).",
            "Grades, EXTRACTED from the section 5 table of book_strategy_Rev.md: P04 [B]; P05 to P10 [A], six of seven. W2-001, on the B-graded seam 1:20/2:1, is medium and names its rival; the four rows that are high (W2-002, W2-003, W2-006, W2-007) stand on A-graded seams with a formula family on both faces.",
            "Limit of this answer: the disposition rules the commission and hearing edges only. The one row seam inside a proclamation, 2:23/2:24, is outside it and is weighed in finding L1F-W2-009; three rows argue from a verse count that section 8 rule 14 bars (findings L1F-W2-003, -007, -011 with their field mirrors), which touches no commission or hearing edge.",
        ],
    }]


def tool_runs(c):
    pins = json.load(open(WORK + "\\pin_check.json", encoding="utf-8"))
    ok = sum(1 for p in pins if p["match"])
    pp, po = c["part_p"], c["part_o"]
    return [
        {"tool": "sha256sum (Git Bash)", "args": "BRIEF_L1F_W2.md REVIEWER_CONTINUATION_CONTRACT.v1.md", "rc": 0, "result": "both digests equal the launch message's (eba7f065... and 4577a873...)"},
        {"tool": "work/s1_setup.py", "args": "(none)", "rc": 0, "result": "pins matched 26 of 26; private copy of W2_rows.jsonl has the pinned sha256, 0 CR bytes, 8 rows, 23 fields in every row"},
        {"tool": "work/s2_checks.py", "args": "(none)", "rc": 0, "result": "Greek runs 140, byte-found 140; WEB quotations 3, exact 3; inventory pairs in the eight spans 60, listed 59, listed-but-absent 0; SBLGNT sign lists equal pmarks in 8 of 8 rows; WEB footnote lists equal in 8 of 8; RP starts in 1:17..4:2 are 2:8 2:12 2:18 3:7 3:14; tiling exact, 51 verses; C14 holds for 7 of 7 parents; the 2:27 departure line stands verbatim in W2-005"},
        {"tool": "SP/Rev/tools/run_validator_suite.py", "args": "work/W2_rows.jsonl", "rc": 0, "result": "hard_status " + str(c["suite"]["hard_status"]) + "; 10 members GREEN; register FLAGS " + str(c["reg_o"]) + " (governance_tooling 197, staged_file_stem 69: every flag is a file name inside a tier clause); normalizer ok=" + str(c["norm_o"]["ok"]) + " fixed=0 defects=0; dead_members none"},
        {"tool": "SP/Rev/tools/check_tiling.py", "args": "work/W2_rows.jsonl --range Rev.2.1-Rev.3.22", "rc": 0, "result": "GREEN; verses_expected 51, verses_covered 51, decisions 8, problems 0"},
        {"tool": "SP/Rev/tools/citation_sweep.py", "args": "work/W2_rows.jsonl", "rc": 0, "result": "GREEN; problems 0; nfd_degraded 0; sbl_sigla_stripped 0; zone_ref_warns 0"},
        {"tool": "SP/Rev/tools/check_marks.py", "args": "work/W2_rows.jsonl", "rc": 0, "result": "GREEN; rows_checked 8, flags 0, warns 0"},
        {"tool": "SP/Rev/writer_lanes/_validate_writer_part_rev.py", "args": "work/W2_rows.jsonl --part W2", "rc": 0, "result": "verdict " + str(po["verdict"]) + "; problems " + str(len(po["problems"])) + "; warnings " + str(len(po["warnings"])) + ", all T3B-2 on the dotted rival pairs of refs entries (hand-inspect class)"},
        {"tool": "work/s3_followup.py", "args": "(none)", "rc": 0, "result": "suite report read member by member; coming_soon_any disagreement at Rev.2.5 (rp true, sbl false); pmarks mid-verse note read; extract parse rows read for 2:9, 2:10, 2:20, 2:23, 2:24, 2:25; attribution lines equal the inventory's in 8 of 8 rows"},
        {"tool": "work/s4_build.py", "args": "stage (first run)", "rc": 1, "result": "AssertionError in a sentence pattern of my own script (no data fault); pattern fixed"},
        {"tool": "work/s4_build.py", "args": "stage", "rc": 0, "result": "13 findings staged; each exact_correction validated (old occurs once in its string field, or equals the whole list value); patched private copy written"},
        {"tool": "run_validator_suite.py, _validate_writer_part_rev.py, check_marks.py", "args": "work/W2_rows_patched.jsonl (first wording of the corrections)", "rc": 1, "result": "part validator RED with 1 problem (FXB-F02 on my first wording of the W2-002 refs correction); suite hard GREEN with universals FLAGS 2 on two of my wordings; I reworded three corrections"},
        {"tool": "run_validator_suite.py, _validate_writer_part_rev.py, check_marks.py", "args": "work/W2_rows_patched.jsonl (the corrections as delivered)", "rc": 0, "result": "suite hard_status " + str(c["suite_p"]["hard_status"]) + ", universals " + str(c["per_p"]["universals"]) + ", register FLAGS " + str(c["reg_p"]) + " (file names), normalizer ok=" + str(c["norm_p"]["ok"]) + " fixed=0 defects=0; part validator verdict " + str(pp["verdict"]) + ", problems " + str(len(pp["problems"])) + ", warnings " + str(len(pp["warnings"])) + "; check_marks GREEN"},
        {"tool": "Grep and Read on exact file paths", "args": "_validate_writer_part_rev.py (docstring lines 1-75, the FXB-F02 arm at 728-739, two pattern greps); my own patched report (one grep)", "rc": 0, "result": "read the F02 and universals predicates that had flagged my first wordings"},
        {"tool": "work/s1_setup.py", "args": "(re-run after the interruption)", "rc": 0, "result": "pins matched " + str(ok) + " of " + str(len(pins)) + "; the brief's digest was re-hashed and equals the launch message's"},
        {"tool": "work/s4_build.py", "args": "final (first run)", "rc": 1, "result": "AssertionError on a token range of my own (the slice for the last clause of RP 2:27 was mis-indexed); nothing was written; range fixed to words 12 to 18"},
        {"tool": "work/s4_build.py", "args": "final (first run)", "rc": 1, "result": "AssertionError on a token range of my own (the slice for the last clause of RP 2:27 was mis-indexed); nothing was written; range fixed to words 12 to 18"},
        {"tool": "work/s4_build.py", "args": "final", "rc": 0, "result": "items.jsonl (8 records) and cursor.json (next DONE, saved 8) written, then this deliverable; every Greek run collated (see greek_collation)"},
        {"tool": "not run", "args": "sweep.py; rev_lib selftest; greek_lib load functions", "rc": 0, "result": "none of the three was run; rev_lib was imported by exact path and only its loaders, web_quote_found and load_pmarks were called"},
    ]


def uncertainty(c):
    return [
        {"what": "Whether P07 is better one row or two (seam 2:23/2:24, finding L1F-W2-009).",
         "why_it_matters": "It is the only row seam of the part that no formula family carries; a merge changes the row count and both rows' text, and the same question was answered the other way for P10."},
        {"what": "How strategy section 8 rule 14 ('Length and balance are never reasons') sits with section 6's numeric guidance. I read a rejection whose stated ground is a verse count as barred.",
         "why_it_matters": "If the BOSS reads citing the guidance as allowed, findings L1F-W2-003, -004, -007, -008, -011 and -012 (three facts, each with a field mirror) fall to wording concerns or away; L1F-W2-006 ('ceiling') stands either way."},
        {"what": "The exact corrections were tested only mechanically, on a private patched copy (suite hard GREEN, part validator GREEN, check_marks GREEN). The W2-002 refs correction is worded without a negation because FXB-F02 refuses a denial beside the entry's dotted rival pair.",
         "why_it_matters": "A deterministic pass proves form and not judgment; the wording is the BOSS's to accept or change."},
        {"what": "pmarks_Rev.json records mid-verse offsets 'in the RP body before pilcrow removal'. Measured (s2_checks.py section D): at 2:8, 2:12, 2:18, 3:7 and 3:14, which also carry a verse-start pilcrow, the recorded offset falls one character inside the TADE_LEGEI word of Rev_rp.txt; at 2:1 and 3:1 it falls on its first character.",
         "why_it_matters": "The rows write 'recorded offset' and 'before the TADE_LEGEI words', which is true of the file, so this is no row finding; a consumer who slices Rev_rp.txt by the offset is one character late at five verses."},
        {"what": "RP commission quotations at the sign verses 2:1, 2:8 and 2:18, and one word at 3:20, cross or meet an SBLGNT sign with no SBLGNT wording given; pmarks does not list those four as difference verses.",
         "why_it_matters": "Rule 10's duty is worded for verses where the witnesses differ, so I raise no finding; the original-language lens owns the Greek and may read it otherwise."},
        {"what": "The suite's register member flags " + str(c["reg_o"]) + " file names in the rows, all inside the tier clauses that section 8 rule 3 requires ('name the file').",
         "why_it_matters": "The member and the rule pull against each other; I treated the flags as no row defect."},
        {"what": "All eight rows say 'dump3.py counted 0 wj markers in Rev_web_clean.txt (MEASURED)'. The script is not pinned to this lane and I did not reproduce the count.",
         "why_it_matters": "The tier MEASURED rests on a script this lane cannot see (UNAVAILABLE to me); it bears on no seam."},
        {"what": "model_ordered is the launch message's word, Fable; the message gives no model id, and this run's environment reports claude-fable-5-2.",
         "why_it_matters": "Provenance of the lane's model line."},
        {"what": "The run was interrupted once: the coordinator reports that the machine stood by (Windows power log 21:06:39Z to 23:24:32Z) and the stream stalled after the patched-copy test. I continued in the same execution and OUT folder with nothing changed in the brief, and re-ran the pin check afterwards (26 of 26 matched).",
         "why_it_matters": "Continuity: every finding was staged before the stall and rebuilt by script after it from the same pinned bytes."},
    ]
