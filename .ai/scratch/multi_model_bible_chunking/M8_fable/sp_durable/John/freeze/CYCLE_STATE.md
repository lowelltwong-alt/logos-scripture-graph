# JOHN - CYCLE STATE (immutable, append-only)

The live book's log. 1 Corinthians closed at 28/66 on 2026-11-03; its own log carries that close and points here.
This file is append-only: entries are added, never edited, and a correction is itself an appended entry.

John is second in the owner's hardest-first order (1 Corinthians, John, Romans, Revelation, Hebrews, Matthew; OW-34,
continuing OW-32's queue) and the campaign's second New Testament book, read against the committed Greek substrate
(OW-31/OW-35: Byzantine RP primary, SBLGNT secondary). OW-36's six-book grant covers John and expires at
receipts/John_completion.json. OW-25's model rule (every role on claude-opus-5-5), OW-28's tracked-not-enforced
ceilings and OW-30's no-Fable-call rule stand. Playbook v5 is current.

## 2026-11-04 - log opened; John Phase 0 opened in a new session (owner order)

- Resume source: RESUME_PROMPT_CURRENT.md cursor 1COR_CLOSED_JOHN_NEXT, executed on the owner's message of 2026-11-03.
- Workspace (REPORTED from this session's checks): the scoped validator first failed M8R-IDENTITY because HEAD had
  moved to 563ce82d4dd8 at the 1Cor close. The owner chose "Re-pin it", and then "Apply" on dry-run plan d7434cc2.
  The one-off journaled transaction re-pinned the operator checkpoint to head = remote_head = 563ce82d4dd8,
  commits_beyond_remote 0. ACTIVE_WORKTREES.yaml 1ac3c3d6... -> 8596b30d882b; m8_operator_reconciliation.py
  da9a7dc5... -> 7b6c420bfaa2 (EXPECTED literal only). Protected fields were asserted byte-identical, and the
  postchecks were 0/0. Journal: C:\Users\lowel\.agent-governance\M8_REPIN_d7434cc27cd78f77.journal.json. The
  scoped validator then passed.
- Disclosed, not edited: the protocol addendum's "seven unpushed commits" line is stale (0 beyond remote now).
- OPEN (efficiency directive): `m8_execution_efficiency.py --check-resume RESUME_PROMPT_CURRENT.md` FAILS
  ("efficiency resume block absent or stale"). marathon_progress.yaml moved 10c70cf5 -> b0621229 at the 1Cor close,
  after the prompt was generated. Per the directive this calls for reconciliation, not replay. The prompt is
  regenerated through the generator at the Phase 0 boundary, and restart readiness is not claimed until both
  checks pass.

## 2026-11-04 - staging and mark inventory (MEASURED)

- SP junction set in this session's scratchpad. The in-flight pin guard (--book John) was CLEAR on John/ and on each
  new script before it was written; in_flight was empty.
- _stage_phase0_john.py (744adf4f5b7309a8db58ff2a17733833dc4f686eb71d8e6a6856ab0109443b00) was ported from
  1Cor/_stage_phase0_1cor.py e3b2766a96b6 (the amended, committed version, recorded at 1Cor CYCLE_STATE line 110)
  by the scratch generator john_p0/port_stage.py. It made 15 exact, count-asserted replacements: book constants,
  member pin, output names and one book note. Every 1Cor amendment is kept, and the remaining 1Cor mentions are
  provenance only.
- WEB member 73-JHNeng-web.usfm, sha256 63b137c56182c8943e4b451e8cc43fa68a4450e8e38f7f20e66ea3032c5be29e,
  505246 bytes, 0 CR. MEASURED from the member at this staging.
- greek_lib.verify_staged() GREEN (0 problems).
- Counts: WEB 879 verses in 21 chapters; RP 879 in 21; SBLGNT 878 in 21.
- Numbering: no renumbering anywhere. The only verse not in all three witnesses is John.5.4, which WEB and RP print
  and SBLGNT does not. Divergent chapter: 5.
- 7:53-8:11:
  - All three witnesses print it.
  - SBLGNT encloses it in U+27E6/U+27E7 double brackets, opening at 7.53 and closing at 8.11.
  - greek_lib.crosswalk flags 11 verses (7.53; 8.1-7; 8.9-11; not 8.8) as rp_separate_file_differs = PA.csv.
    RP ships an alternate PA text whose wording differs from its running text (JOH.csv, which is what was staged).
- RP pilcrows: 75 in total. 72 are at verse start. 3 are MID-VERSE: 12.36 (offset 64), 18.38 (40) and 19.16 (46).
  1Cor had none.
- WEB: 46 footnote sites; 33 cross-reference notes removed whole.
- _build_pmarks_john.py (463dd0af16a5ace77335bd8133546e9c0e74e0666a69b00bee2aa610c77da827) was ported from
  1Cor/_build_pmarks_1cor.py 7f2297e4d312 by scratch john_p0/port_pmarks.py, then amended by hand for the
  mid-verse pilcrows after its first run failed closed on 12.36. That amendment was the RP_MIDVERSE exact set plus
  the rp_paragraph_midverse layer.
  - The 1Cor identity assertion is replaced by EXACT measured exception sets: SBL_ABSENT {5.4}, PA_FLAGGED (11) and
    RP_MIDVERSE (3). Any other divergence fails closed.
  - rp_sbl_differences skips the SBL-absent verse, which is listed apart.
  - The offset map now carries identity_throughout false, ref_offset_zero_throughout true and 12 zones, so
    consumers asserting identity fail closed.
  - Tally: rp starts 72, rp mid-verse 3, web starts 319, web mid-verse 53, sbl variant-site verses 509, rp/sbl
    difference verses 503, web footnote verses 44, rp/web agree on start 54.
- Outputs (sha256, LF):
  - John_web.usfm 63b137c56182c8943e4b451e8cc43fa68a4450e8e38f7f20e66ea3032c5be29e
  - John_web_clean.txt d05ef3d3f5081ab96f1a2f0f107f87ba5d7386776b8e142c7f6b207064043501
  - John_rp.txt 8e426d949d31c8a6a3d036ee3e18393aa5b9890d64ab5f73b95ae350a30965b1
  - John_sbl.txt b6ee7075a4634b09ac06de69ae753f97f8d68c2da37d84f184e5396144c30194
  - verse_inventory.json 369c5528f506dde65a81efde46c5a9c518cb4e16f3d67b7c980c91c250876261
  - web_greek_verse_check.json 5222ded2cf72654fb1c90ca85ca32294ef218a7ffa16a2a7903303657460881e
  - john_stage_report.json af3681413ea24951b4fbdca362f177b77a2cdde33ef66321a72ad8d6a16dfda3
  - pmarks_John.json 4ad334ef40c71e4c9b16d4aa1ff8444539d941bc9f0266f52b07755217c098eb
  - web_greek_offset_map.json d30732d2cb9c124b29d5cfe16efc7bde5f1f7b6080b67f199ff1133853d8552f
- _eol_digest_audit.py --check on all 11 files: LF_CLEAN.
- Gaps routed to the Phase 0 toolkit lanes (T1/T3) and to K1/K2 review, not fixed here:
  - G1: sbl_variant_sites counts only the U+2E00 block, so SBLGNT's PA double brackets (U+27E6/7) record no site at
    7.53 or 8.11.
  - G2: web_paragraph_midverse repeats a ref once per site (1.21 three times); it counts sites, not verses.
  - G3: verse_inventory's numbering_face_basis says "Divergent chapters against RP/SBL: [5]" without naming 5.4.
  - G4: which RP text (running JOH.csv or PA.csv) a 7:53-8:11 row quotes, and how a row discloses the contested
    passage and the absent 5:4, are strategy decisions (lane S), not settled by the toolkit.
- Not yet run: the ported _build_pmarks_john.py has no selftest or mutation run (playbook v5: "a mutation run per
  fix"). That is owed with the toolkit selfcheck.
- CURSOR: phase = JOHN_P0_STAGED. Next: port the phase0_lanes machinery (1Cor precedent: D, T2, T1, T3, S, C1/C2)
  with the Greek rebinding and the G1-G4 duties carried in the briefs. Generators run in --check mode before any
  launch; the launch-message gate and prelaunch_gate run last before each Agent call.

## 2026-11-04 - john_lib.py ported, selftest GREEN, mutation run 12/12 (MEASURED)

- John/tools/ created; the pin guard (--book John) was CLEAR on the folder before writing and on john_lib.py after
  writing (in_flight empty).
- John/tools/john_lib.py (ea3796db61a89de785d8e074be283f8c34fee735e6872cc75f82172ef0fe1743, LF_CLEAN) is the
  orchestrator-written, PROTECTED library. It was ported from 1Cor/tools/cor_lib.py 8eaa84982d57 by hand, because
  the change is semantic and not a token swap.
  - Identity numbering is replaced by offset zero with an exact exception set, loaded from pmarks_John.json:
    SBL_ABSENT {5:4}, PA_ALTERNATE (11) and sbl_prints().
  - The WEB fold admits `|nb` and `|m`.
  - REF and expand_ref_token refuse 1John/2John/3John.
  - DOUBLE_BRACKETS documents the PA brackets.
  - Every apparatus constant was re-measured on John before it was written.
- `python -B John/tools/john_lib.py`: 28/28 GREEN. The selftest asserts:
  - 879/879/878 verses; divergent chapter [5]; not-in-all-three exactly 5:4;
  - an offset map of 12 zones, all offset 0;
  - crosswalk flags = PA.csv on the 11 verses;
  - ⟦ only at the head of 7:53 and ⟧ only at the end of 8:11, none in RP;
  - RP 72 starts (54 shared with WEB) + 3 mid-verse {12.36:64, 18.38:40, 19.16:46}, and the stage report's 75 =
    starts ∪ mid;
  - WEB 319 starts (318 bare ¶ + the |nb at 8:1) and 53 mid-verse sites over 46 verses (52 `¶ ` + the |m in 19:24);
  - sigla 977 over 509 verses; 503 RP/SBL differences, none at 5:4; [fn] 46 over 44 verses;
  - ref fixtures, including John.7.53-8.11 and refusals of 1John, 3John and rp:1John;
  - collation fixtures re-measured on John 1:1, 1:18 (SBL ⸂μονογενὴς θεὸς⸃ byte, across the sign skeleton, RP none)
    and 7:53 (after ⟦, byte).
- Selftest first run RED 27/28. The failing check was the WEB fold equality. Diagnosed and MEASURED: in 7 verses
  (5:12, 7:36, 8:22, 8:33, 12:34, 16:17, 16:18) the USFM closes the words of Jesus (`\wj*`) directly before `?`.
  greek_lib.load_web turns the marker into a space ("walk' ?"), while the staged clean text keeps the print
  ("walk'?"). The check now asserts that exact set (WJ_SPACE_VERSES) and that removing the one space equalizes each
  verse. greek_lib was NOT changed.
- Mutation run (scratch john_p0/mutate_john_lib.py; in memory, nothing written):
  - First pass: 12/12 "killed", but every kill was a harness crash (`_selftest` reconfigures stdout and the capture
    stream lacked it). That pass proves nothing and is disclosed here, not counted.
  - The harness was fixed: a GREEN control is now required, and a crash does not count as a kill.
  - The second pass exposed one mutant (SBL_ABSENT emptied) that crashed the selftest with a KeyError instead of
    reporting RED. The rp/sbl diff now skips verses SBLGNT lacks.
  - Final: control GREEN, 12/12 KILLED by named checks.
- New gaps routed to the toolkit lanes and K1/K2, not fixed here:
  - G5: pmarks counts the WEB `\nb` at 8:1 as a paragraph START, but USFM `\nb` means "no break" (7:53's paragraph
    continues across the chapter division).
  - G6: greek_lib.load_web inserts a space at a `\wj*` end marker before punctuation (7 verses). A WEB quote checked
    against greek_lib's text rather than load_web_clean() would miss "walk'?". This is a Greek-lane question.
    1Cor had no such site.
- Still owed: a selftest and mutation run for _build_pmarks_john.py.
- CURSOR: phase = JOHN_P0_LIB_GREEN. Next: port the rest of 1Cor/tools to John/tools by AST member discovery
  (playbook v5), then TOOLKIT.md and _toolkit_selfcheck.py, then the phase0_lanes machinery with the G1-G6 duties.

## 2026-11-04 - _adapt_tools_john.py written (orchestrator, PROTECTED); a harness near-miss disclosed (MEASURED)

- Lane plan (decision): John keeps the 1 Corinthians lane shape D, T2, T1, T3, S, C1/C2, K1/K2. What changes is the
  source: John's tools port from 1Cor/tools, which are already Greek-bound, not from Dan/tools. As in 1Cor, the
  orchestrator writes the protected adapter. T2 writes the base spec for the 14 token-portable tools, and T1
  (citation_sweep + _test_tools_john, renamed from _test_tools_1cor) and T3 (check_marks, normalize_greek_in_json,
  run_validator_suite + _test_marks_tools_john) each write an --extra-spec. D runs in parallel with T2; T1 and T3
  follow D; S may run concurrently with T1 and T3.
- John/tools/_adapt_tools_john.py 7fc0471ff9f1f031b1cc13cdeaa3884f6fbd569317c653ed2b9a78c3dcc3328c, LF_CLEAN. The pin
  guard was CLEAR. It is modelled on 1Cor/tools/_adapt_tools_1cor.py bcf1c7d2ea60 (digest MEASURED, after the first
  draft's docstring cited an unmeasured one; corrected before any use).
  - Token maps. NAME: cor_lib->john_lib, COR->JOHN, Cor->John. STRING: cor_lib->john_lib, 1COR->JOHN, 1Cor->John,
    1cor->john.
  - Not swapped: "1 Corinthians"/"Corinthians", docstrings and comments. These are left to the residual scan.
  - The residual scan flags:
    - 1Cor tokens and facts (437, 16 chapters);
    - every "identity" (1 Corinthians' numbering claim, false for John at 5:4 on the SBLGNT face);
    - the inherited Daniel/Ezekiel/Hebrew KEEP lines, which must be re-justified rather than inherited;
    - any John ref that names no verse;
    - any sbl:John.5.4 (via john_lib.sbl_prints).
- Selftest + mutation run (scratch john_p0/test_adapter_john.py 43d4c44b891012e8...; a fake spec module is injected):
  - Control GREEN: 11 checks (name/string/f-string swaps; prose, docstring and comment untouched; sbl:John.5.4
    flagged, rp/web 5:4 not flagged; John.22.1 and John.1.52 flagged; 1John/2John/3John ignored; token fixtures
    flagged; a clean line clear) and 4 refusals (stage into the toolkit, install with residuals, unknown mode,
    protected target).
  - Mutants: 8/8 KILLED by named checks.
  - The real John/tools fingerprint is asserted unchanged after the control and after every mutant.
- Residual load with an empty spec (per lane; it sizes the briefs):
  - T2: 145 lines over 14 tools, including identity 29.
  - T1: 118 (citation_sweep 49, _test_tools_john 69, of which 7 NO SUCH VERSE fixtures).
  - T3: 128 (check_marks 78, normalize 6, suite 9, _test_marks_tools_john 35).
  - All 20 staged files compile.
- NEAR-MISS (my mistake; disclosed, contained, fixed):
  - What happened. The first harness ran the adapter's refusal paths against the REAL John/tools root. Its "stage into
    toolkit allowed" mutant therefore performed a live --stage that wrote John/tools/check_marks.py
    (a81fa0912110e1d5...) and John/tools/__pycache__/check_marks.cpython-312.pyc (174edd38759189cf...) at
    09:26:33 -0500. An end-of-function assertion caught it after the write.
  - Impact (MEASURED). The file was byte-identical to the scratch staged copy. John/ is untracked and owned by this
    session. The pin guard showed no pins and nothing in flight. john_lib.py was unchanged (ea3796db). No other
    lane or book was touched.
  - Counterfactual. A mutant of the install path could have overwritten an installed tool in a later book.
  - Containment. Both files were MOVED (not deleted) to scratch john_p0/evidence_stray_write/, and the empty
    __pycache__ was removed.
  - Root cause. A refusal test whose failure mode is a real write was pointed at a real path; a mutant that removes
    the refusal turns the test into the write.
  - Fix. Refusal tests rebind JOHN_TOOLS to a scratch sandbox. A whole-tree sha256 fingerprint of the real John/tools
    is asserted unchanged after every run. The rerun was GREEN.
  - Sibling audit. mutate_john_lib.py exercises only the read-only selftest in memory, and stage_all writes only
    under scratch.
  - Learning-loop candidate (unnumbered; for the DAD ingest queue): "mutation harnesses must sandbox every
    side-effecting path before mutating its guard".
- CURSOR: phase = JOHN_P0_ADAPTER_GREEN. Next: port the phase0_lanes machinery (build_launch.py, append_launch_row.py,
  append_landing_row.py and its test) and the D and T2 brief templates; then launch D and T2 behind the
  launch-message gate and prelaunch_gate.

## 2026-11-04 - lane machinery ported; lanes D and T2 launched (orchestrator, claude-opus-5-5)

- Ported, create-only, by scratch john_p0/port_lanes.py (count-asserted replacements, a residual-token scan, compiled
  before writing) from 1Cor/phase0_lanes/ into John/phase0_lanes/ (MEASURED sha256, LF bytes):
  - build_launch.py 8509dbdda1eb (from e6bab633f573). It defines lanes D and T2 only; the later lanes are added by a
    versioned regeneration that keeps this file as .pre_<sha12>. It uses JOHN_FACE (7 staged files) and LIBS
    (john_lib, greek_lib), and runs the message check as `--book John`. The message preamble names the Gospel
    according to John.
  - append_launch_row.py ed3303cf2bc0 (from 1201c7fc0a6b). All nine lanes, with John descriptions and explicit
    PRODUCER and CATCHER entries.
  - append_landing_row.py 755be17e1a4a (from 6c723173413f).
  - _test_append_launch_row_entries.py 9ae5b236c1cc (from e04d622c1345): 3/3 GREEN.
- Templates written by the orchestrator: BRIEF_D.template.md a05d5292b55f and BRIEF_T2.template.md 836456e781cd.
  T2's brief makes the adapter GIVEN and PROTECTED; T2 writes only _adapt_tools_john_spec.py, in an OUT mirror.
- Checks: the pin guard was CLEAR on all six new files, and `_eol_digest_audit.py --check` returned LF_CLEAN (6).
- Built briefs, with brief_pin_check MATCH and launch_message_check MATCH, gaps none:
  - D: BRIEF_D.md 3968b1ceca3a (15 pins); message 3093d11905cb.
  - T2: BRIEF_T2.md ecbf772c4d90 (33 pins); message b3239c90fe25.
- Launches. `1Cor/review/tools/prelaunch_gate.py --book John` (book-generic; its lane cap reads SP/John) was the LAST
  command before each Agent call, and each prompt was copied from its output.
  - john_p0_device_inventory_a1#e1, launched at 14:38:05Z. Receipts line 1; the file went from ABSENT to
    61cec48aa33b.
  - john_p0_toolport_t2_a1#e1, launched at 14:38:24Z. Receipts line 2; the file went from 61cec48aa33b to
    2f51d4e81e28.
  - Both run on claude-opus-5-5 (OW-25) and write only in their OUT folders, scratch john_p0/lane_D and lane_T2.
  - In flight: 2, under the cap of 3.
- CURSOR: phase = JOHN_P0_D_T2_IN_FLIGHT. Next:
  - land D and T2 with append_landing_row.py, then review T2's stage and reproduce it with the same spec;
  - install the spec and the staged tools by receipt;
  - build T1 and T3 (with --extra-spec) after D's inventory lands, and S, through a versioned regeneration of
    build_launch.py.

## 2026-11-04 - DISCLOSURE: PA zone misstated in the launched D and T2 briefs (orchestrator error; erratum sent)

- What. I wrote BRIEF_D.template.md (line 30 of the built brief), BRIEF_T2.template.md (built lines 41 and 43) and
  build_launch.py's JOHN_FACE text for web_greek_offset_map.json. They say the eleven RP alternate-PA zones are "the
  eleven verses of 7:53-8:11". That range has 12 verses.
- MEASURED. The zones are John.7.53, John.8.1-8.7 and John.8.9-8.11. John.8.8 has no zone. This comes from
  web_greek_offset_map.json and _build_pmarks_john.py's PA_FLAGGED assertion. john_lib.PA_ALTERNATE is built from
  pmarks and is correct.
- Impact. Observed: none yet. The data files are right, and both briefs order the lanes to verify the facts.
  Counterfactual: a spec KEEP, fixture or inventory zone that treats 8:8 as an RP-alternate verse would mis-zone one
  verse in an installed tool.
- Containment. At about 14:45Z, SendMessage errata went to both running lanes (D and T2), each giving the exact zone
  set and asking for receipt in report.json. Landing review item: verify every PA claim in both lanes' outputs
  against the offset map.
- Root cause. I described a measured set by its enclosing range, without re-reading the membership.
- Corrective, due at the versioned regeneration of build_launch.py, before T1, T3 or S is built:
  - fix both templates and the JOHN_FACE text;
  - derive the zone sentence from web_greek_offset_map.json at build time, so it cannot drift from the bytes.
  The built BRIEF_D.md and BRIEF_T2.md stay as launched (write-once; they are evidence).
- Sibling audit: the john_lib comment at line 124 ("11 verses of 7:53-8:11") reads as a subset and its code is
  correct, and CYCLE_STATE lines 44 and 79 use the range for the PA as a whole, which is correct.
- Learning-loop candidate (unnumbered; for the DAD queue): "describe a measured set by its members or count, never by
  its enclosing range".
- CURSOR unchanged: JOHN_P0_D_T2_IN_FLIGHT.

## 2026-11-04 - lane D landed, amended and installed

- D (john_p0_device_inventory_a1#e1) landed at 14:56:10Z; the receipts went from 2f51d4e81e28 to f5055e13df88.
- Review (MEASURED):
  - report.json's final_message_sha256 matches final_message.md.
  - An independent recount (scratch john_p0/review_D/recount.py, with its own normalizer and matcher and neither
    greek_lib nor john_lib) reproduces the RP and SBLGNT verse lists of 74 of the 75 formulae, and all 12 family
    unions, with 0 differences. The one formula not recounted is the positions-constrained
    cor_peri_de_sentence_start.
  - The erratum was received and re-measured (the lane's self-assertion 3).
- Orchestrator amendment, disclosed in the landing row. The lane's two fixes_not_applied were applied as written, by
  count-asserted replacement (review_D/amend.py):
  - (a) the crosswalk frame row now names ἀμήν outside the double amen only at John.21.25;
  - (b) to_pascha moved to festival_control: FESTIVAL_PAIRS 9 -> 8 (18:28, "eat the Passover", removed) and
    candidates 83 -> 82. FESTIVAL now equals the prepared notice list (2:13, 5:1, 6:4, 7:2, 10:22, 11:55, 12:1, 13:1).
- Amended builder 4fb9ae3d69d7: selftest 12/12 and 22 self-assertions at --root SP/John; two builds byte-identical.
- Installed create-only, after the scoped workspace validator passed:
  - John/_build_device_inventory_john.py 4fb9ae3d69d7;
  - John/john_device_inventory.json e87fa3e45efe, rebuilt in SP with default paths, byte-identical to the review build.
  Pin guard CLEAR on both; LF_CLEAN (2).
- Self-reported E-19 breach by the lane: one recursive read-only Grep inside OUT. It is recorded in the landing row;
  nothing outside OUT changed.
- For T1: John has no TOPIC_MARKER, FRAME_IN_BODY_PAIRS or FRAME_edges keys. citation_sweep's lines 301-304 read them
  unconditionally, and line 295's filter would count the *_PA_PAIRS keys as families.
- CURSOR: phase = JOHN_P0_D_LANDED_T2_IN_FLIGHT. Next:
  - land and install T2;
  - then the versioned regeneration of build_launch.py (T1, T3 and S), with the PA zone sentence derived from the
    offset map.

## 2026-11-04 - readiness, strategy validator, regeneration 2 and lane S launched

- John/john_start_readiness.v1.json 52eb342a4769 (generator scratch john_p0/mk_readiness_john.py), schema
  m8_john_start_readiness.v1.
  - Track HARD 13 (3 severe axes); budget OW-28; authority OW-36.
  - Numbering: ref_offset_zero true, identity_throughout false; absent_in_sbl [John.5.4]; 11 rp_alternate_pa zones.
  - Lens floor 2 (OW-19), with kinds CROSS_BOOK, RECEPTION_TRADITION and ORIGINAL_LANGUAGE_OR_VERSIONAL. The
    kind-to-target mapping tier is INFERRED.
  - The 10 prepared scrutiny targets are copied verbatim from hardness_batch_02.
  - Pin guard CLEAR; LF_CLEAN.
- John/_validate_strategy_john.py f1df1b9477ff, ported from the 1Cor validator (094f7917) by 20 count-asserted
  replacements (scratch port_validator.py).
  - assert_zones replaces assert_identity.
  - An sbl: token on John.5.4 counts as unreal.
  - zone_dispositions is a required coverage item.
  - Selftest 31/31; the live load is OK (879 WEB verses, 10 targets, 3 kinds, 7 device items, 12 zones).
  - Pin guard CLEAR; LF_CLEAN.
- Regeneration 2 of John/phase0_lanes (scratch regen_build_launch_v2.py: count-asserted, compiled before writing,
  predecessors kept create-only):
  - build_launch.py 8509dbdda1eb -> 07ce94554ab2 (.pre_8509dbdda1eb kept);
  - BRIEF_D.template.md a05d5292b55f -> ae76df38322f (.pre_ kept);
  - BRIEF_T2.template.md 836456e781cd -> 29ebe6601cfc (.pre_ kept);
  - BRIEF_S.template.md fb00a41f14f1, new.
  This is the corrective for the PA-wording disclosure above. Every zone sentence ({{ZONES}}, {{PA_ZONES}},
  {{PA_N}}, {{PMARKS}}) is now derived at build time from web_greek_offset_map.json and pmarks_John.json, and the
  derivation asserts:
  - the zone kinds;
  - offset 0 on every zone;
  - agreement with the pmarks lists;
  - that the PA refs lie within 7:53-8:11.
  The derived text (MEASURED): "pericope adulterae (PA) verses 7:53, 8:1-7 and 8:9-11 (the PA range 7:53-8:11 has
  12 verses; 8:8 carries no zone)".
  The D brief, built and launched before this, keeps the old wording. It is write-once evidence and its lane has
  landed.
  Pin guard CLEAR and LF_CLEAN on all four files.
- Lane S (john_strategy_a1#e1):
  - BRIEF_S.md 406e4bd60087, 18 pins, 0 unresolved placeholders;
  - brief_pin_check MATCH; launch_message_check MATCH; prelaunch_gate PASS (message 1a7267217488);
  - launched 2026-11-04T15:06:28Z on claude-opus-5-5, agent a756a0df1a31a8e32;
  - the receipts went from f5055e13df88 to 6d24f10074e4.
  - In flight: T2 and S (cap 3).
- CURSOR: phase = JOHN_P0_S_AND_T2_IN_FLIGHT. Next:
  - land and install T2 (--expect-before 6d24f10074e4… or later);
  - regeneration 3 adds T1 and T3. T1 must handle John's missing TOPIC_MARKER/FRAME keys and the *_PA_PAIRS filter;
  - land S, then build the two blind strategy checks.

## 2026-11-04 - 429 interruption; lane T2 landed and installed

- Both in-flight lanes (T2 and S) stopped on an HTTP 429 session limit. Each was resumed by SendMessage in its own
  execution; no relaunch, and no new launch row. T2 resumed from its own work/CURSOR.md and redid nothing. The
  orchestrator's resume note had named a stale point; the lane disclosed it.
- RESUME_PROMPT_CURRENT.md bad018f13ca1 -> 9c262e014330 (.pre_bad018f13ca1 kept; count-asserted; LF_CLEAN). The cursor
  line now points at this file.
- T2 (john_p0_toolport_t2_a1#e1) landed; the receipts went from 6d24f10074e4 to ceb79e8b6dd7 (row review_T2/landing_T2.json
  68bd3c65c403).
- Review (MEASURED):
  - final_message digest matches report.json;
  - the adapter is unchanged (7fc0471ff9f1);
  - PA erratum received and verified by the lane: 7:53-8:11 has 12 verses; 11 zone entries; none at 8:8.
- Installed, after the scoped workspace validator passed (blocking_failures []) and the pin guard was CLEAR on all 15
  targets:
  - John/tools/_adapt_tools_john_spec.py bc9cf0c63b03, create-only;
  - the 14 tools, by the adapter's own --install from a fresh --stage in SP. The stage reproduced all 14
    byte-identically to the lane's mirror digests (residual 0), and the installed files match too.
  - LF_CLEAN on John/tools (17 files).
- SP self-tests against the real john_lib: 5 of the 6 tools with --selftest pass. check_brief_vs_suite fails
  foreign_pass/foreign_fail because John/tools/run_validator_suite.py does not exist yet (T3's work). NOT VERIFIED, as in
  1Cor. ngram7 and check_tiling have no self-test.
- _audit_book_token_transform run by the orchestrator: 15 files, 283 source token lines, 274 changed, 9 kept verbatim,
  0 unpaired. 94 lines name 1Cor: 84 in the adapter and spec, and 10 lineage comments in 6 tools.
- Owed:
  - john_lib line 123's comment "11 verses of 7:53-8:11" is ambiguous. Clarify it by an E-44 amendment after S lands,
    since S pins john_lib.
  - check_role_tokens reads a 1John entry without tokening or flagging it (lane finding).
  - ngram7 against the real inventory and real drafts: NOT VERIFIED.
- Lane E-19 self-report: three breaches, all inside its own OUT. Recorded in the landing row.
- CURSOR: phase = JOHN_P0_T2_LANDED_S_IN_FLIGHT. Next:
  - regeneration 3 adds T1 (citation_sweep and its test; needs John's missing TOPIC_MARKER/FRAME keys and the *_PA_PAIRS
    filter handled) and T3 (check_marks, the Greek normalizer, run_validator_suite);
  - land S, then its two blind checks.

## 2026-11-04 - lane S landed; regeneration 3; blind strategy checks C1 and C2 launched

- S (john_strategy_a1#e1) completed after one HTTP 429 interruption, resumed by SendMessage in the same execution at the
  s03 device sweep (continuity_01..03.json).
  - Candidate: two-book frame (1:1-12:50; 13:1-21:25); 41 parents, 9 parts, 32 internal parent seams, all disclosed. PA
    7:53-8:11 is its own parent P17 inside the 7:1-8:59 part, departing from the hardness note's "own disclosed row"
    wording; the lane sent that choice to Fable. Lens count 3 (the third counts only if staffed decorrelated).
  - Review MEASURED: the three output digests match report.json and are LF. An independent orchestrator run of
    _validate_strategy_john.py (f1df1b9477ff) on the two files returned GREEN, byte-identical to the lane's val_run2.json.
    report.json is CRLF, so no digest is recorded for it (E-73).
  - Copied byte-exact, create-only, to John/strategy_candidate/book_strategy_John.a1.md (7d6870b5e6dd) and
    strategy_plan_John.a1.json (f8d83ab9b254); LF_CLEAN; pin guard CLEAR.
  - Landed: receipts ceb79e8b6dd7 -> c4175cab8aab (row review_S/landing_S.json a4a1b298eb22; generator land_S.py).
  - Defects the lane reported upward, none patched (REPORTED; the orchestrator has not re-measured them):
    - D1: the brief's "53 mid-verse starts" are 53 entries on 46 distinct verses;
    - D2: the WEB marker at 8:1 is counted as a paragraph start (319 with it, 318 without);
    - D3: SBLGNT's double brackets around 7:53-8:11 are not counted as variant sites;
    - D4: the readiness record lists 1:13 as a crux, but the two staged Greek texts do not differ there. That target is
      copied verbatim from hardness_batch_02.
- Regeneration 3 (generators port_C.py and regen_build_launch_v3.py, both count-asserted; the second compiled before
  writing):
  - build_launch.py 07ce94554ab2 -> 01d4c9d6200c (.pre_07ce94554ab2 kept), adding lanes C1 and C2;
  - BRIEF_C1.template.md 052840056146 and BRIEF_C2.template.md 61204d6d238a, new, ported from the 1Cor templates with a
    residue assertion (no 1Cor token, no 437, no 14:33-36, no "letter").
  - Pin guard CLEAR; LF_CLEAN.
- C1 (john_strategy_check_c1_a1#e1, bytes and architecture): BRIEF_C1.md 02c8d86b41b4, 18 pins; brief_pin_check and
  launch_message_check MATCH; prelaunch_gate PASS (message e00d555929d0). Launched on claude-opus-5-5, agent
  a265fe14ed30131be, launched_at 2026-11-04T21:42:57Z (date -u measured just after the call). Receipts
  c4175cab8aab -> 5fff85d84ba7.
- C2 (john_strategy_check_c2_a1#e1, text first): BRIEF_C2.md 3bc8b628f89c; MATCH, MATCH; prelaunch_gate PASS (message
  926d78f36186). Launched on claude-opus-5-5, agent a608f5d6bd56; launched_at 2026-11-04T21:43:25Z (measured just after).
  Receipts 5fff85d84ba7 -> 882d9103b9e9.
- In flight: C1 and C2 (cap 3, one slot free).
- CURSOR: phase = JOHN_P0_C1_C2_IN_FLIGHT. Next:
  - regeneration 4 adds T1 (citation_sweep and its test; John's missing TOPIC_MARKER/FRAME keys and the *_PA_PAIRS filter)
    and T3 (check_marks, the Greek normalizer, run_validator_suite);
  - land C1/C2, reconcile the candidate into a2, then K1/K2;
  - the john_lib line-123 comment amendment (E-44) is now unblocked by S, but C1 and C2 pin john_lib, so it waits until
    they land.

## 2026-11-04 - resume cursor made lane-neutral; regeneration 4 (T1); lane T1 launched

- RESUME_PROMPT_CURRENT.md 9c262e014330 -> 116a4c5f8f70 (.pre_9c262e014330 kept; generator regen_resume_cursor_v2.py,
  count-asserted). The cursor line now reads "phase = JOHN_P0" and deliberately names no lane; this file names them.
  Pin guard CLEAR; LF_CLEAN.
- T1 template ported by port_T1.py (marker-bounded blocks plus count-asserted replacements, with a residue assertion
  for Daniel/1Cor tokens) from 1Cor/phase0_lanes/BRIEF_T1.template.md. The port carries John's facts: 21 chapters; 879
  WEB and RP verses, 878 SBLGNT (no 5:4); the PA double brackets; 12 device families from
  john_device_inventory.citation_sweep_constants; the absent TOPIC_MARKER_PAIRS, FRAME_IN_BODY_PAIRS and FRAME_edges
  keys; the `*_PA_PAIRS` filter for DEVICE_FAMILIES. It also carries no Hebrew arms beyond fabrication-class negatives
  (MEASURED: 0 Hebrew characters and 0 selah/ketiv/qere/petuch/setum/paseq/puncta hits in the three witness files).
- Regeneration 4 (regen_build_launch_v4.py; count-asserted, compiled before writing): build_launch.py 01d4c9d6200c ->
  8bb1ed834259 (.pre_01d4c9d6200c kept), adding lane T1; BRIEF_T1.template.md 68be82087f57, installed create-only. Every
  T1 pinned path was checked to exist before the run. Pin guard CLEAR; LF_CLEAN.
- T1 (john_p0_toolport_t1_a1#e1; citation_sweep and its test, ported onto John through the installed adapter's
  --extra-spec): BRIEF_T1.md f47597f11985, 24 pins, 0 unsubstituted placeholders; brief_pin_check and
  launch_message_check MATCH; prelaunch_gate PASS (message 96fca4aa554e). Launched on claude-opus-5-5, agent
  a3390cf8a028; launched_at 2026-11-04T21:53:00Z (date -u, measured just after the call). Receipts 882d9103b9e9 ->
  84954b719c84.
- In flight: C1, C2 and T1 (cap 3 reached).
- CURSOR: phase = JOHN_P0_C1_C2_T1_IN_FLIGHT. Next:
  - port T3 (check_marks, the Greek normalizer, run_validator_suite and the marks test) and launch it when a slot frees;
  - land C1/C2, reconcile the candidate into a2, then K1/K2;
  - the john_lib line-123 comment amendment (E-44) waits until no lane pins john_lib (C1, C2 and T1 all pin it).

## 2026-11-04 - C1 and C2 landed (both not_fit); regeneration 5 (T3); lane T3 launched

- C1 (john_strategy_check_c1_a1#e1, agent a6c1…; landing written by scratch land_C.py, create-only): verdict not_fit,
  10 defects (8 with an exact find/replace correction against book_strategy_John.a1.md, D3a and D8b judgements); its
  validator run GREEN. strategy_check_c1.json and cursor.json arrived CRLF: LF-normalized copies (JSON equality
  asserted) in review_C1/ carry the digests (E-73; 72a01b265d25, 63339f1db51e); final_message.md 4bdfded2afa6. Usage
  90686 tokens, 32 tool uses, 702186 ms. Receipts 84954b719c84 -> 92570475ac93.
- C2 (john_strategy_check_c2_a1#e1, agent a608f5d6bd56): verdict not_fit, 10 defects (6 exact: D2, D3a, D4, D5, D7a,
  D7b; 4 judgements: D1 calendar onsets, D3b ending class, D6 "the next day" seams, D8 part plan). Seams 35 SUPPORTED,
  5 ARGUABLE (5:19, 8:31, 15:1, 19:17, 19:31), 0 UNSUPPORTED. MEASURED at landing: stage_a_sha256 equals the digest of
  c2_independent_reading.json (a06f9a59e213); defect_counts equal the defect list; all three outputs LF
  (strategy_check_c2.json 62c9df5c466e, final_message.md d6e7f6db6d37). C2's report has no identity keys and no
  cursor.json, as its brief's Outputs list asks (the inherited efficiency line asks for a cursor; noted, not a defect of
  the lane). land_C.py was adapted per lane for this. Usage 93502 tokens, 30 tool uses, 855022 ms. Receipts
  92570475ac93 -> 36808743092d.
- T3 template ported by port_T3.py (marker-bounded blocks, count-asserted replacements, residue assertion) from
  1Cor/phase0_lanes/BRIEF_T3.template.md: 1f3567db5964, 269 lines. It carries John's mark layer (RP mid-verse pilcrows,
  SBLGNT 5:4 RED, the PA double brackets), the non-identity crosswalk tested over 879/878 verses, the RP/SBLGNT
  different-window normalizer rule, witness-path refusal, and the suite members with their supplying lanes.
- Regeneration 5 (regen_build_launch_v5.py; count-asserted, compiled before writing, 20 pinned paths checked to exist):
  build_launch.py 8bb1ed834259 -> c5e5d7b4a694 (.pre_8bb1ed834259 kept); BRIEF_T3.template.md installed create-only.
  Pin guard CLEAR; LF_CLEAN.
- T3 (john_p0_toolport_t3_a1#e1): BRIEF_T3.md a40ee96e04cc, 32 pins, 346 lines, 0 unsubstituted placeholders;
  brief_pin_check and launch_message_check MATCH; prelaunch_gate PASS (message 938aa46e494b). Launched on
  claude-opus-5-5, agent ad3efc38839c; launched_at 2026-11-04T22:01:01Z. Receipts 36808743092d -> 2414c92b0f61.
- In flight: T1 and T3.
- CURSOR: phase = JOHN_P0_A2_RECONCILE (T1, T3 in flight). Next: reconcile book_strategy_John.a1 into a2 from the C1
  and C2 exact corrections and judgements; then K1/K2; land T1 and T3; the E-44 john_lib amendment waits (T1 and T3 pin
  john_lib).

## 2026-11-04 - CORRECTION to the entry above (C1 agent id)

- The entry "C1 and C2 landed ..." gives C1's agent as "a6c1…". That prefix is wrong: the orchestrator wrote it from
  memory instead of copying it from the landing row. MEASURED from review_C1/landing_C1.json and its receipts row: C1's
  agent_id is a265fe14ed30131be. The receipts were never affected; only this narrative carrier was.
- Cause: an identifier typed into prose, not extracted by a command. Control from here: every agent id, digest and sha
  in a CYCLE_STATE entry is copied from a command's output in the same turn, never recalled (the same rule as E-59's
  "fresh source read, never a summary").

## 2026-11-04 - Strategy a2 reconciled and installed; T1 and T3 interrupted by HTTP 429 and resumed

- T1 (agent a3390cf8a0280f7d9) and T3 (agent ad3efc38839c3ce5b) both stopped on an HTTP 429 (session limit). After the
  reset the orchestrator resumed each one by SendMessage in the same execution, under the same brief, and asked it to
  record the interruption in its report. No relaunch, no new receipts row.
- a2 reconcile (scratch make_a2_john.py, modelled on 1Cor a2_scripts/make_a2.py): from book_strategy_John.a1.md
  7d6870b5e6dd. It applies the 14 exact corrections (C1 D1, D2, D3b, D4, D5, D6, D7, D8a; C2 D2, D3a, D4, D5, D7a, D7b),
  each count-asserted, with two mirrored into plan strings (C2 D3a, D4). It also records the orchestrator's working answers
  on the six judgements (claude-opus-5-5, grader_fallback, OW-25; no Fable call, OW-30):
  - C1 D3a: the six §2 device_review_items dispositions are copied by script into md §2.
  - C1 D8b: lane S's MEASURED claims are retiered to REPORTED as read from the file. S's scripts are not pinned.
  - C2 D1: the calendar rule is restated from the text's practice. 19:31 joins the coinciding list and 19:42 the
    no-onset list, from an RP Preparation-stem sweep: 19:14, 19:31, 19:42. 12:1 stays no-onset inside the 11:55 frame;
    rival 11:57/12:1 (C).
  - C2 D3b: the endings' class goes to Fable; rivals 20:29/20:30 and 21:23/21:24.
  - C2 D6: 1:29 and 1:43 stay inside P02 and P03. The RP 1:19/1:34 testimony frame and the palin at 1:35 are asserted;
    rivals are recorded.
  - C2 D8: nine parts are kept, with a §9 justification. Parents per part range from 2 to 7. The ten-part rival is
    recorded.
  Four for_fable_end_review items are added (endings, 1:29/1:43, part count, the adjudication record), and item 5's
  working answer is updated.
- Quote re-check on the a2 text: 3 quotation lines and 41 parent rows, 0 unresolved. The WEB face's 61 continuation
  lines (mid-verse ¶ and |q1/|q2/|m) are joined for substring checks only. The checker fails a1's P22 cell (the face
  reads "Dedication[fn] at").
- Installed create-only after a matching dry run, pin guard CLEAR. Digests:
  - book_strategy_John.a2.md 774399226e45129f581c17d7c06e102c2e0a79fc07536a6d65cf803aff872b40
  - strategy_plan_John.a2.json 8c7ee6f2e1a792072c0dbab47e825f822c0d539cd04812122e6bfeabdc2dad97
  - a2_reconciliation.json 17d0da0900fef6495813b933f98d50615ad423df247672d5c58ea5d2a5992e34
  LF_CLEAN; _validate_strategy_john.py on a2: GREEN (rc 0).
- CURSOR: phase = JOHN_P0_A2_INSTALLED (T1, T3 in flight after resume). Next: land T1 and T3; install the suite; TOOLKIT;
  then K1/K2 toolkit reviews (port the 1Cor K1/K2 templates while T1/T3 run). The E-44 john_lib amendment still waits
  (T1 and T3 pin john_lib).

## 2026-11-04 - John strategy accepted (a2, byte-exact copies)

- Accepted copies of a2, written create-only and byte-exact (0 CR), with pin guard CLEAR on John, ../book_strategy and
  John/strategy_candidate:
  - John/book_strategy_John.md and ../book_strategy/John.md, both 774399226e45129f581c17d7c06e102c2e0a79fc07536a6d65cf803aff872b40;
  - John/strategy_plan_John.json, 8c7ee6f2e1a792072c0dbab47e825f822c0d539cd04812122e6bfeabdc2dad97.
  The reconcile script is kept at strategy_candidate/a2_scripts/make_a2_john.py (aff345487fe0). a1 is kept unchanged.
- LF_CLEAN on all four. _validate_strategy_john.py is GREEN (rc 0) on the accepted copies, as it was on a2.
- CURSOR: phase = JOHN_P0_STRATEGY_ACCEPTED_T1_T3_INFLIGHT. Next:
  1. land T1 and T3 when they notify, then re-stage and install them with the suite;
  2. TOOLKIT.md;
  3. the K1/K2 toolkit reviews (port the 1Cor templates meanwhile).
  The E-44 john_lib amendment still waits.

## 2026-11-04 - K1/K2 templates staged; pmarks builder selftested in a sandbox, one gap found and closed

- K1/K2 port (scratch port_K.py, count-asserted, residue asserted): staged in session scratch, NOT installed. They pin
  John's TOOLKIT.md, which does not exist yet.
  - BRIEF_K1.template.md 96f98b366e6c95a38adf465ebb75903fb541952430bde361ac11b1fb4471755b
  - BRIEF_K2.template.md 9c549a4b041a8210a47b14019e6cf66c0529c47121d20855d48a1322b7396aab
- Selftest of John/_build_pmarks_john.py (owed per playbook v5): scratch pmarks_selftest.py, sha256
  b0856c1c0db5b4a1383378a16e726bd9108a0a30d7ef82fc5aef85e431c50f4f. It lives in session scratch only, so it is
  UNAVAILABLE after scratch cleanup. Each case copies the builder, its staged inputs, greek_lib and the RP csvs into its
  own sandbox; the real John/ tree is fingerprinted before and after.
  - m0 baseline: rc 0, pmarks_John.json and web_greek_offset_map.json byte-identical to the installed files (MEASURED).
  - Refused, each by its intended assert (MEASURED): m1 staged-file drift; m2 absent-set change; m3 divergent chapters;
    m4 a PA flag dropped; m5 a new mid-verse RP pilcrow (3:17); m6 a second pilcrow in 12:36; m7 RP csv text drift.
- GAP FOUND (MEASURED by probe before the fix): one inserted letter in JOH.csv 12:36, moving no pilcrow, passed at
  rc 0 and changed pmarks_John.json (the mid-verse offset). The builder never held JOH.csv to the sha that
  john_stage_report.json pins. Fixed: pin guard CLEAR; pre copy _build_pmarks_john.py.pre_463dd0af16a5;
  count-asserted replacement adds the sha assert before the csv is used. The live JOH.csv matches the pinned sha.
  - _build_pmarks_john.py 463dd0af16a5ace77335bd8133546e9c0e74e0666a69b00bee2aa610c77da827 ->
    8b693227cb065470f6074641688816f6ee54c0a5d17ef49cc26f02740333ab5a. LF_CLEAN (both files).
  - m5/m6 reseal the pinned csv sha in their sandbox so they reach the pilcrow asserts behind the new gate; m7 does
    not, and is refused by the new gate.
  - The installed outputs were not regenerated. m0 shows the amended builder reproduces them byte for byte:
    pmarks_John.json 4ad334ef40c71e4c9b16d4aa1ff8444539d941bc9f0266f52b07755217c098eb,
    web_greek_offset_map.json d30732d2cb9c124b29d5cfe16efc7bde5f1f7b6080b67f199ff1133853d8552f.
  - Sibling: 1Cor/_build_pmarks_1cor.py line 91 reads the csv with no sha assert (EXTRACTED by reading; not probed).
    1Cor is closed and is not touched here. It carries no mid-verse RP offsets, so the exposure there is smaller
    (INFERRED). Routed as a separate item for the next closed-book audit.
- Own slips in this step, caught before any wrong write: m5's first target (3:16) already carried a pilcrow; an
  over-broad 120-column assert aborted the first amendment after the pre copy was written (builder untouched).
- CURSOR: phase = JOHN_P0_STRATEGY_ACCEPTED_T1_T3_INFLIGHT (unchanged). Next: land T1 and T3; suite install; TOOLKIT;
  install K1/K2 and add their lanes to build_launch.py; the E-44 john_lib comment amendment.

## 2026-11-05 - T3 landed and installed; the masked dropped-pilcrow break re-run in isolation

- T3 (agent ad3efc38839c3ce5b, john_p0_toolport_t3_a1#e1) COMPLETED after the 429 resume. Notification: 142049
  subagent_tokens, 51 tool uses, 1692134 ms. The lane self-reports about 59 tool calls; the two counts are not reconciled.
- Orchestrator review (MEASURED):
  - final_message.md 0e66bc83714634e8abeeff3ab354a4d51c97d6c98c2a892e7d92a81694815c7a equals report.json output_sha256.
  - A fresh --stage from SP with the lane's extra spec reproduced all 4 files byte-identically, with residual 0.
  - Spec installed create-only as John/tools/_adapt_tools_john_spec_t3.py
    3df9b3a7fb8e3ebd71014a4e091c3afd6f22450bbc2e0ded21a6beab689ecd7c (pin guard CLEAR on all 5 targets).
  - The adapter's own --install wrote the 4 files byte-exact, and no pre-existing John/tools file changed:
    - check_marks.py 843f121c00d8480fda146defeb55c0c49af5f8e09c126b0aaf19bb4b239f3a40
    - normalize_greek_in_json.py 15338500b24f5c81b7d0d3ed362bdb7ef4e63c9381105845b2f0d7b01ddd55f7
    - run_validator_suite.py 59d7db369247643d1f71093f798b84c283ca437a7d4e4e6ad7c5ad23508645fa
    - _test_marks_tools_john.py 6ee5b12b65a77cbd87a178f9704e5e609273350544190c7751e63f4ad853b7b2
    LF_CLEAN on all five.
  - In SP: the installed test passed 1681/1681 (rc 0); --marks3d-selftest passed 23/23; check_brief_vs_suite --selftest
    passed 6/6. The last closes T2's NOT VERIFIED item, which waited on run_validator_suite.py.
- Isolated break (the lane's dropped-pilcrow break was masked by its WEB->RP break): check_marks was run with only the
  RP-only start John.3.16 dropped. Result: 4 failed of 1681. t3cm_001 and t3cm_084 at 3:16 caught the drop. The other
  two failures are the K2-D3 brief-checker checks, which also fail in the lane's own broken run. They fail whenever
  --tools-dir is a separate directory: a test-harness quirk, owed to the K reviews.
  - My slip: a second run with the whole mirror copied into the tools dir was invalid. Its john_lib resolved data
    from the wrong root, so 699 checks failed. It is discarded and is not evidence.
- Landing row: review_T3/landing_T3.json (scratch). Receipts went from
  2414c92b0f6182db17b7c5a50a9619ebbc09b0e011b782e35ebe2a04f87386db to
  a5714aff459402a3df9542842ad937d6b1077bb567ab9423909f76c0a8efda05.
- The suite is RED by D1 only until citation_sweep.py lands (T1).
- CURSOR: phase = JOHN_P0_T3_LANDED_T1_INFLIGHT. Next: land T1; run the full suite; TOOLKIT; K1/K2; E-44 john_lib.

## 2026-11-05 - T1 landed and installed; suite GREEN on a synthetic row; CRLF spec caught before any digest was recorded

- T1 (agent a3390cf8a0280f7d9, john_p0_toolport_t1_a1#e1) COMPLETED after the 429 resume. Notification: 144199
  subagent_tokens, 44 tool uses, 2133996 ms. The lane self-reports 69 tool calls against a budget of about 60 (over
  budget); the two counts are not reconciled.
- Orchestrator review (MEASURED):
  - final_message.md ffac933a5efd5f2999ade6dac70d6cb38955111ce104464859d339734ccd8db8 equals report.json output_sha256.
  - A fresh --stage from SP with the lane's extra spec reproduced both files byte-identically, with residual 0.
  - Pin guard CLEAR on all 3 targets; none existed before. The adapter's own --install wrote both files byte-exact, and
    no pre-existing John/tools file changed:
    - citation_sweep.py dec3ab33e8efeab154794dcd33ec9c2da8f59b0410a488b871969ff62b9eb81b
    - _test_tools_john.py 757519213b2303925c13ee61577955e70901663cd3d643117ee0be954db50a6d
  - In SP: the installed test passed 382/382 (rc 0). run_validator_suite on one synthetic row (T3's): hard_status
    GREEN, dead_members [], citation_sweep GREEN, refs_mirror FLAGS as triage (as in T3's run). D1 is closed.
- EOL slip (mine, caught by the guard): the lane wrote spec_t1.py with CRLF (5 of 5 lines). My create-only install
  copied it byte-for-byte; _eol_digest_audit --check flagged it before any digest was recorded (grep of M8 for the
  CRLF sha: 0 hits). I normalized the installed spec to LF by atomic replace (before-sha asserted, compiled), then a
  fresh --stage with the LF spec reproduced both installed tools byte-identically.
  - _adapt_tools_john_spec_t1.py 40ec53629d82244fc99d76d08738c7457b776f062592922f47b4bce96af68b01 (LF).
  - --check LF_CLEAN on all three; --tree LF_CLEAN. Control for next time: run --check on a lane file before the
    create-only install, not after.
- Owed to the K reviews: the broken copy's bind-tier loosening (break 2 of 4) was caught by 0 checks; the deferred
  list in _test_tools_john.py names normalize_hebrew_in_json.py (a predecessor name; John's is
  normalize_greek_in_json.py). Still NOT VERIFIED: the suite on real writer rows; PA.csv, the frozen rows and the
  john_lib selftest (the lane's own not-checked list).
- Landing row: review_T1/landing_T1.json (scratch) 255a4e8a39d06e137c010d0aab3ba7cebd68b3fc210286240f6bb43223809e8a.
  Receipts went from a5714aff459402a3df9542842ad937d6b1077bb567ab9423909f76c0a8efda05 to
  d054553cbaf733047408d52246a276b2f16b0671325c7a6bb51a712660aaab99.
- CURSOR: phase = JOHN_P0_T1_T3_LANDED. Next: John TOOLKIT.md; install the K1/K2 templates and add their lanes to
  build_launch.py; launch K1/K2 blind; the E-44 john_lib comment amendment (now unblocked).

## 2026-11-05 - Suite controls in SP: negative citation RED, ngram7 RED on shared prose against the real inventory

- Run with the installed John/tools/run_validator_suite.py on scratch rows (review_T1/neg/), MEASURED:
  - neg_ref.jsonl (one row citing rp:John.22.1; John has 21 chapters): rc 1, hard_status RED, citation_sweep RED.
  - ngram_shared.jsonl (10 rows, chapters 2-11, one shared rationale): rc 1, hard_status RED, ngram7 RED,
    triage_flags 2 (refs_mirror and mark_symmetry FLAGS). ngram7 ran against John's real inventory without an ERROR,
    so 1Cor's unported-top-level-keys defect did not recur here. This closes the "ngram7 on the real inventory" item.
  - dead_members [] in both runs.
- Recurrence noted: lane-side CRLF extra specs happened in 1Cor (T1, T3) and again in John T1. The guard caught it each
  time, but only after install. A control is owed (E-75/DAD candidate): the install step should run --check on the
  lane file first and refuse.
- Not found: a durable TOOLKIT.md generator. 1Cor's was an orchestrator scratch script; a name search of the M8 tree
  for gen_toolkit, make_toolkit and toolkit_gen found nothing. John's generator is written fresh from
  1Cor/tools/TOOLKIT.md (232 lines) and 1Cor/tools/_toolkit_selfcheck.py (378 lines, ported through the adapter
  or by hand).
- CURSOR: phase = JOHN_P0_T1_T3_LANDED (unchanged). Next: the TOOLKIT.md generator and _toolkit_selfcheck.py port;
  then K1/K2; then the E-44 john_lib comment amendment.

## 2026-11-09 - TOOLKIT.md, its generator and _toolkit_selfcheck.py installed in John/tools; selfcheck GREEN 121/121

- Installed create-only after the pin guard (CLEAR) and the LF check (LF_CLEAN), MEASURED:
  - tools/TOOLKIT.md 1ad256c2c62cda0b2132b9538308faa50eb252b4c2effc1ea4c9dd3385107c8c (30958 bytes, 274 lines).
  - tools/gen_toolkit_john.py c416d0aedbba84f39f28bc3d9079b79810f3e5e2c2be888759ecb1683477204b. Its asserts hold
    on the bytes, and a re-run reproduces TOOLKIT.md byte-identically. This closes the "no durable generator" gap.
  - tools/_toolkit_selfcheck.py b87dd63234b33fca37695e8c964478eb164c16b9b044cd367f7abbb242f57eaa. It was hand-ported
    from 1Cor's and adds John's face checks: the offset map is not identity, every zone sits at offset 0, the zones
    equal the SBLGNT-absent and PA-alternate lists, and the crosswalk flags name PA.csv.
- The first install (4431c19981b92b7a7d33ffe03e2d848103116029c16ee513cab55bfb4fcf712f, pre-image kept as
  _toolkit_selfcheck.py.pre_4431c19981b9) went RED 85/97, all on the E-65 floor with 1Cor added as a predecessor.
  Each hit was reviewed in context. None is a borrowed book fact. They are:
  - lineage line ranges and PC(n)/PD(n) ported-test pointers;
  - the predecessor totals named as forbidden;
  - John's own cross-tradition sigla in the CROSS regex (P106-P122; 0109, 0141, 0250, 0290; UBS[345]);
  - window widths and fixtures.
  There are 66 exemptions with reasons, all used.
- Runs: --artifacts-only 97/97 GREEN; --toolkit on the staged copy 120/120 GREEN; installed 121/121 GREEN.
- Mutation probe on scratch copies: 6 of 6 caught RED by the intended check. The mutations were the difference
  count, the sign count, the RP starts, a parent row, an injected 22:1 with a Daniel total, and the WEB line count.
- CURSOR: phase = JOHN_P0_T1_T3_LANDED (unchanged). Next: K1/K2 (templates, lane dicts, E-62 gate, blind launch,
  owed items: break-2 bind-tier gap, stale normalize_hebrew name, K2-D3 --tools-dir, ngram7 Jer docstring); then
  the E-44 john_lib comment amendment.

## 2026-11-09 - K1 and K2 (blind toolkit reviews) launched

- Both briefs and messages LF_CLEAN; prelaunch_gate PASS, run last before each Agent call; model opus
  (claude-opus-5-5, grader_fallback OW-25); OW-36 grant carried in each message.
- K1 john_toolkit_review_k1_a1#e1: agent ad9d2093f6481985a, launched 2026-11-09T15:02:14Z,
  brief 85a722847baf, message b93acad18a55; receipts d054553cbaf7 -> a48edaa75e54.
- K2 john_toolkit_review_k2_a1#e1: agent aec0d35fa104f4662, launched 2026-11-09T15:02:34Z,
  brief 81198d63a218, message 484ad5383412; receipts a48edaa75e54 -> 4f88555d07c6.
- Owed at the K reconciliation (orchestrator side, not in the blind briefs): break-2 bind-tier loosening caught
  by 0 checks; _test_tools_john.py stale normalize_hebrew_in_json.py name; K2-D3 --tools-dir; ngram7 docstring
  Jer lineage.
- Next: land K1/K2 (append_landing_row.py), reconcile against the owed items, then E-44 (john_lib line 123)
  once no lane pins john_lib.

## 2026-11-09 - K1/K2 landed; K reconciliation applied to TOOLKIT.md

- K1 landed, not_fit (D1-D3): review_K1/landing_K1.json afcf409801d8; receipts 4f88555d07c6 -> da0ed6978d44.
- K2 landed, not_fit (K2-01..K2-10): review_K2/landing_K2.json 4f4c0be329d0; receipts da0ed6978d44 ->
  52cf0cae597c. Notification tool_uses 73 against the brief limit of 60 (lane self-report about 43); tracked, not
  gating (OW-28).
- Checked before applying (MEASURED): every find string occurs once in TOOLKIT.md; K2-02, K2-03, K2-04 and K2-05
  confirmed in source; K2-01 partly: the runner docstring does state HARD for E-01, E-02, D1 and placeholders, not
  for role_tokens, citation_sweep or ngram7. The defect stands; its "or placeholders" clause is wrong.
- Applied by john_tk/recon_K.py (inputs digest-pinned, replacements count-asserted, .pre_<sha12> kept):
  - gen_toolkit_john.py c416d0aedbba -> 7f3291282c30 (K1-D1, K2-01..K2-10).
  - K1-D2 (OW-18 tier): strategy_plan_John.json 8c7ee6f2e1a7 -> 84be6f41d616, book_strategy_John.md
    774399226e45 -> c56b8e60982b. Semantic diff: only scrutiny_targets[3] and [9] disposition changed. Sibling
    audit of the plan for MEASURED beside a grammar term: these two only.
  - TOOLKIT.md 1ad256c2c62c -> 0c4a72bf0f0e, regenerated by the new generator and equal to the expected text.
- Verification: strategy validator GREEN (0 problems) on the staged and the installed files. Selfcheck on the staged
  TOOLKIT: 120/121 before the plan install (the disposition check failed against the old plan, as it should), then
  121/121; installed 121/121 GREEN. LF_CLEAN on every staged file.
- K1-D3: no change. L268-L269 already class tool thresholds as code constants; K2 read the tool rows against source
  and disputed no constant.
- K2-05 disclosure (mine): John's TOOLKIT stated the E-65 blind-spot list as complete, but NUM (identical to 1Cor's
  L91) cannot see a number beside a comma, period or colon. The text now says so; the guard is unchanged. 1Cor's
  blind-spot text is a sibling to check at the closed-book re-audit (not mutated now). DAD candidate.
- Blind recall: neither K lane found any of the four held items; all four sit in tool code outside TOOLKIT's scope.
- Next: the four owed tool items (break-2 bind-tier gap in _test_tools_john.py, stale normalize_hebrew name, K2-D3
  --tools-dir, ngram7 Jer docstring) and E-44 (john_lib line 123); then the Phase 0 close.

## 2026-11-09 - Correction: break 2 was caught; owed tool items and E-44 applied

- CORRECTION (my error, AI-mistake escalation). The entries above at L589, L649-L650 and L679 say the broken
  copy's bind-tier loosening (break 2 of 4) was caught by 0 checks. That is wrong: it was caught by 1 check
  (MEASURED). Lane T1's report.json (b71beaa41a8a) puts `"2_tier": 0` in `by_break` but lists
  `cs_d3_nfd_quote_degraded: in nfd_degraded` (ok False) under `unclassified`. Its final_message.md (ffac933a5efd)
  line 7 says "Break 2, (byte, nfc) made ok: 1 failed (cs_d3_nfd_quote_degraded)". The broken citation_sweep.py
  reads `if tier in ("byte", "nfc"):` where the installed one reads `if tier == "byte":` (L450). That stops an nfc
  bind from reaching nfd_degraded, which _test_tools_john.py L553-L558 asserts. Cause: I read the per-break counter
  and not the unclassified list beside it. No fixture added. Not re-run in isolation; the evidence is the lane's own
  report. Consequence: the "four held items" of the blind-recall line were three real items and one non-item.
  DAD candidate: a summary counter read without its overflow field.
- Applied by john_tk/fix_owed.py (digest-pinned, count-asserted, compiled, <= 120 columns, .pre_<sha12> kept,
  tmp + atomic replace). Pin guard CLEAR on all five before writing.
  - _test_tools_john.py 757519213b23 -> a64ba3ddced9: the deferred list names normalize_greek_in_json.py.
  - _test_marks_tools_john.py 6ee5b12b65a7 -> a1fee6e6a3c5 (K2-D3): the brief-checker pair reads the suite and
    runs check_brief_vs_suite.py from HERE. Before, it ran it from TOOLS, and a separate --tools-dir holds no
    brief checker (INFERRED from the code; the old file was not re-run).
  - ngram7.py 25ff270798fd -> 25b318f44ca8: the refrain paragraph states the rule book-neutrally, Jer as lineage.
    The Psalms-lineage qualifiers at L14-L18 are untouched (not owed).
  - john_lib.py ea3796db61a8 -> 56fe64e65cd6 (E-44): the PA_ALTERNATE comment, at L124 (the records said L123),
    now reads "11 of the 12 verses 7:53-8:11, all but 8:8". MEASURED: pmarks lists 7:53, 8:1-7, 8:9-11.
  - _toolkit_selfcheck.py b87dd63234b3 -> 21b758dcb747: AMENDED_AFTER_INVENTORY declares john_lib (the device
    inventory recorded ea3796db61a8); the pre-image is kept, as the check requires.
- Verification (MEASURED): selfcheck 121/121 GREEN (amended_after_inventory 1); _test_tools_john.py 382 checks,
  0 failed; _test_marks_tools_john.py 1681/1681; the same with --tools-dir set to a scratch copy of check_marks,
  normalize_greek_in_json and run_validator_suite: 1681/1681. The SP/John file list is the same before and after
  the runs. _eol_digest_audit --check on the five files: LF_CLEAN.
- Next: the Phase 0 close.

## 2026-11-09 - JOHN PHASE 0 CLOSED: K1/K2 landed and reconciled; owed tool items fixed; E-80 and L-0123 recorded

- Landed and reconciled: see the two entries above. K1 found 3 defects and K2 found 10, the same counts as 1Cor's.
  13 corrections were applied; K1-D3 needed no change. Spend is in the landing rows; tracked, not gating (OW-28).
- Installed state (MEASURED this turn, LF): TOOLKIT.md 0c4a72bf0f0e, gen_toolkit_john.py 7f3291282c30,
  _toolkit_selfcheck.py 21b758dcb747, john_lib.py 56fe64e65cd6, _test_tools_john.py a64ba3ddced9,
  _test_marks_tools_john.py a1fee6e6a3c5, ngram7.py 25b318f44ca8, strategy_plan_John.json 84be6f41d616,
  book_strategy_John.md c56b8e60982b.
- Verification (MEASURED): selfcheck 121/121 GREEN; T1 382 checks with 0 failed; T3 1681/1681, the same again with a
  separate --tools-dir; the strategy validator GREEN; _eol_digest_audit --tree LF_CLEAN (0 CRLF files); the scoped
  workspace validator passes with no blocking failures.
- Records:
  - Ledger E-80 appended by _guarded_md_append.py: a0ae72234c65 -> 8a03fb74c4a9.
  - Learning log L-0123: 0f6e18de7a9a -> 5a21b8fcb857, 123 rows, with .pre_0f6e18de7a9a kept.
- Rulings made on opus, listed for Fable's end review (OW-28):
  - K1-D2: grammar is labelled as "the strategy's reading" where no morphology layer is staged.
  - K2-05: the E-65 scope disclosure.
- Not done (precedent: the Daniel and 1Cor Phase 0 closes): no second blind pair re-reviewed these fixes.
- NOT VERIFIED:
  - john_lib's selftest;
  - the _build_pmarks_john.py selftest and mutation run;
  - the suite on real writer rows (none exist yet);
  - PA.csv against frozen rows.
- OWED:
  - check_role_tokens passes a 1John entry without tokening or flagging it (lane finding).
  - A CRLF refusal in the create-only install step (E-75, E-80).
  - A scratch-root assertion in install-path harnesses.
  - A read-only sibling audit of the 1Cor and Daniel harnesses for live-root mutants.
  - 1Cor's TOOLKIT blind-spot text, at the closed-book re-audit.
  - The DAD ingest of the entries after E-68, now through E-80, and of the OW entries since.
  - Asking the owner about a prevention skill.
  - The owner's answer on a Phase 0 checkpoint commit. 1Cor made one (986d5d0e, unpushed), but the standing
    authority covers book closes only.
- CURSOR: phase = JOHN_PHASE0_CLOSED. Next: the checkpoint commit if the owner says yes; then the John writer wave
  (parts from strategy_plan_John.json) under OW-36, ported from the 1Cor writer tooling.

## 2026-11-09 - OW-39: live tools verified; scratch-write guard and CRLF-refusing installer installed and tested

- Owner (OW-39, verbatim in the ledger): the John Phase 0 checkpoint commit is DEFERRED and NOT authorized (no
  commit, push or PR); no global skill now; verify the live tools; add and test the two safeguards before the next
  harness run or lane-file install; then the writer wave.
- Live tools verification (MEASURED, john_tk/verify_tools_state.py, read-only). All 28 live files are at their
  latest recorded digest:
  - 23 by their lane install receipt in john_phase0_attempt_receipts.jsonl (T2, T1 and T3 rows). Three of these
    are at the end of a recorded chain whose .pre_ copy exists: _test_marks_tools_john a1fee6e6a3c5,
    _test_tools_john a64ba3ddced9 and ngram7 25b318f44ca8. The other 20 equal their receipt, check_marks
    843f121c00d8 among them.
  - 5 orchestrator-authored files by their chain in this file: TOOLKIT.md 1ad256c2c62c -> 0c4a72bf0f0e,
    gen_toolkit_john c416d0aedbba -> 7f3291282c30, _toolkit_selfcheck 4431c19981b9 -> b87dd63234b3 -> 21b758dcb747,
    john_lib ea3796db61a8 -> 56fe64e65cd6, and _adapt_tools_john 7fc0471ff9f1 (unchanged since written).
  - 8 .pre_ files, each belonging to a live file. No __pycache__, .pyc or tmp file anywhere under John. The
    2026-11-04 stray write is still in john_p0/evidence_stray_write (check_marks.py plus its .pyc), and the live
    check_marks is T3's install. No unexpected change; nothing to resolve.
- Safeguard (a), sp_durable/campaign/_scratch_write_guard.py, full sha
  0c43204d4b5669584a5bff029eda7571c636438dfd8e2d9b0de4ba2b05888b46, with scratch_guard_site/sitecustomize.py
  9c50bd79a8efd5365d0aa05ce6e8bd7ef581d7050c05f33c7f8c947e58936c4d.
  - Usage: `python -B campaign/_scratch_write_guard.py --scratch DIR -- harness.py ARGS`.
  - An audit hook refuses every write-shaped event outside the roots, in the harness and in its Python children.
    It also refuses non-Python children, children that pass -I/-E/-S, and os.system.
  - Each root must sit under the system temp dir and outside the worktree.
  - Every refusal is printed to stderr before it raises.
  - Pre-images .pre_95a48563a8c4 (first install) and .pre_d03638e9fcb1 (the test fix) are kept. The test fix: the
    worktree root is refused by the outside-temp rule first, and the first test version expected only the overlap
    message.
  - Stated limit: it guards Python code, and is not a sandbox against ctypes or native code.
- Safeguard (b), sp_durable/campaign/_create_only_install.py, full sha
  ed1fbd2c1287d6583f00d44571395393f605aedcfbe61f203a383f072aeb9c42.
  - It preflights every source (CR bytes, BOM, UTF-8, an optional --sha) before it examines any destination.
  - It is all-or-nothing, create-only (os.rename refuses an existing target), and reads back each file.
  - All three new files were installed with it (dogfood).
- Verification (MEASURED):
  - guard selftest 35 PASS, 0 FAIL;
  - installer selftest 14 PASS, 0 FAIL, and the same green run under the guard;
  - --check LF_CLEAN on all three.
  - Under the guard, with only john_tk/guarded_runs writable:
    - selfcheck GREEN, 121 passed;
    - _test_tools_john 382 checks, 0 failed;
    - _test_marks_tools_john 1681/1681;
    - each run had 0 refusals, and the John tree was byte-identical before and after (sha listing compared).
  - The adapter harness under the guard (root john_p0): GREEN 8/8 killed.
  - Adversarial: a copy of the harness with the toolkit root set back to the real John/tools (the 2026-11-04
    near-miss) had its "stage into toolkit allowed" mutant refused at os.mkdir and open(w) on John/tools. It was
    reported as CRASH PermissionError, and the John tree was byte-identical.
- Known effect: a guarded harness cannot call os.makedirs(exist_ok=True) on an existing live dir. That is a refusal
  by design.
- Rule from here (OW-39): every harness that exercises install or stage paths runs under the guard. Every lane-file
  or tool install goes through _create_only_install.py, not a one-off script. Every reported id comes from its
  record, and every count is read with its overflow list.
- OWED, updated:
  - Closed by this entry: the CRLF refusal in the install step; the scratch-root assertion in install-path
    harnesses; the prevention-skill question (answered: no); the checkpoint question (answered: deferred, not
    authorized).
  - Still owed:
    - check_role_tokens passes a 1John entry silently;
    - the read-only sibling audit of the 1Cor and Daniel harnesses;
    - 1Cor's TOOLKIT blind-spot text at the closed-book re-audit;
    - the DAD ingest of E-69..E-80 and of every OW entry not yet ingested (range not re-measured here);
    - a John Phase 0 checkpoint commit, which waits on the owner.
- CURSOR: phase = JOHN_WRITER_WAVE_PREP. Next: port the 1Cor writer tooling to John (parts from
  strategy_plan_John.json) under OW-36; installs through _create_only_install.py.

## 2026-11-09 - Writer tooling ported to John and installed (OW-36, OW-39)

- Installed, create-only, through `campaign/_create_only_install.py --manifest`, into the new folder
  `John/writer_lanes/`:
  - the folder was created by a single mkdir after a test showed it did not exist;
  - every destination was pin-guarded first, and each came back CLEAR (nothing in flight);
  - the install ran `--dry` first, which returned DRY_OK on all 6 files, then installed them;
  - the six files and their LF sha256 digests are as follows.
  - `_validate_writer_part_john.py` e8bcea89485e39627b39bb04e9f176d3133aad6db95040ddad1467803c9a4a1f
  - `_test_validate_writer_part_john.py` 24a413f34352cdf51e2786f8fe63e7be2a1d3c3bf72884aae9036335feae6b35
  - `BRIEF_W.template.md` b0aefd7bae89614f59ffdeed01d26ab7deadde99f14c4e5675d938ebf4af9b0e
  - `build_writer_launch.py` b66eca04637bfadb153bb9489e43f627caa011f8d444c3fdfc840f8b62da68c0
  - `append_launch_row.py` ab00ac6c1cbc65c960068b4aab8feb07149098f091c7e928d207543f3d0f647c
  - `append_landing_row.py` 9fe37544407b542a37bb794dfee9db843cd25ed8080fee7e9c6440debabc0729
- What each file is:
  - The validator is a port of the 1Cor part validator. It covers parts W1-W9, the 9 unit types and the 23 fields.
    Its §10 C1-C9 arms are written for John's sites:
    - C1: formula verses;
    - C2: quotation-mark wording;
    - C3: double-amen onsets;
    - C4: SBLGNT disclosure at 1:18, 5:3, 6:69, 15:26 and 20:31;
    - C5: no sbl token on 5:4, and the 5:4 absence named;
    - C6: the P17 PA disclosure;
    - C7: the two closing statements and the 21:25 RP-only amen;
    - C8: calendar no-onset;
    - C9: unquoted witness runs and attribution.
    The predicates for C1, C3 and C4b are labelled ASSUMED readings in its docstring.
  - The harness is the validator's must-fail fixture (strategy §10).
  - The builder and the two receipt scripts are ports of the 1Cor ones. The receipt scripts were made by a
    counted-replacement generator: every replacement had to match its expected count, and the script refused if any
    1Cor token was left over.
- Verification (MEASURED):
  - Harness against the installed validator, under the scratch-write guard (root john_w/guarded_runs): CASES 44,
    FAILED 0, GREEN.
  - `_eol_digest_audit.py --check` on the 6 files: LF_CLEAN.
  - Builder `--dry-run`, run under the guard for W1-W9 before the install and for W9 from the installed location:
    - every part renders;
    - no placeholder is left, there are 30 pins, and none is missing once installed;
    - an injected "Daniel" is REFUSED (E-65).
  - The John tree outside writer_lanes was byte-identical before and after (sha listing compared). No bytecode was
    written under John.
- Defect caught by the dry run, before any install: the builder pinned greek_lib at SP/greek_substrate. The file is
  at M8/greek_substrate (SP-relative `../greek_substrate/...`), as the 1Cor builder has it. Fixed in scratch, and the
  dry runs re-ran clean.
- Not yet run: `_brief_pin_check.py` and `_launch_message_check.py --book John`. Both run only in a real build, which
  writes the brief under writer_lanes.
- Pre-existing and untouched: campaign/__pycache__ (2026-09-23) and campaign/close_kit/__pycache__ (2026-11-02).
- CURSOR: phase = JOHN_WRITER_WAVE. Next: build the briefs and messages, and launch at most 3 lanes at a time (OW-31).
  Before each launch, the E-62 message check must return MATCH and prelaunch_gate must be the last command (E-69).
  Then land and validate each part. The OWED list is unchanged from the OW-39 entry.

## 2026-11-09 - Writer wave: W1-W3 launched (OW-36, OW-31 cap 3)

- Built through `John/writer_lanes/build_writer_launch.py` (real run). Every brief is LF_CLEAN and returned MATCH on
  `_brief_pin_check` and on `_launch_message_check --book John`. Each brief carries 30 pins.
- `1Cor/review/tools/prelaunch_gate.py --book John` returned GATE: PASS for W1, W2 and W3, and it was the last
  command before the Agent calls (E-69). Each prompt was copied byte-exact from the gate output.
- Lanes: background general-purpose subagents on claude-opus-5-5, recorded as grader_fallback (OW-25).
  - W1 (1:1-1:51): brief 33d37d95..., message 22104059...
  - W2 (2:1-4:54): brief 7f388a66..., message 41ea5ebb...
  - W3 (5:1-6:71): brief 00c67fb6..., message 57a17008...
- Launch receipts are in `John/john_writer_attempt_receipts.jsonl`, created by the first row:
  - executions john_writer_W1_a1#e1, john_writer_W2_a1#e1 and john_writer_W3_a1#e1;
  - launched_at 2026-11-09T17:04:21Z, a time MEASURED just after the launches, not the exact instant of dispatch;
  - the file went ABSENT -> 37882c7a... -> 9858dc19... -> 1e89cce7..., and is LF_CLEAN with 3 rows.
- CURSOR: phase = JOHN_WRITER_WAVE, with 3 lanes in flight (the cap). On each landing:
  - re-run check_tiling, `_validate_writer_part_john.py` and the suite on a copy;
  - record the landing row through `append_landing_row.py`;
  - then build, gate and launch the next part (W4..W9) within the cap.
  The OWED list is unchanged.

## 2026-11-09 - W1-W3 interrupted by the account usage limit (HTTP 429), then resumed in place

- All three lanes stopped early on "You've hit your 5-hour limit" (rate_limit, HTTP 429). Each had already confirmed
  its pinned inputs (W1 and W3 reported 30/30, W2 reported 29) and was reading the toolkit and strategy. Partial work
  is in each OUT/work folder (MEASURED file counts: W1 2, W2 7, W3 10). Nothing has landed.
- The pin guard on `John/freeze/CYCLE_STATE.md` was re-run and returned CLEAR, with in_flight W1, W2 and W3 e1. This
  closes the gap from the launch entry, where the verdict was filtered out of view.
- Once the limit reset, each lane was resumed through SendMessage as the SAME execution (#e1). A plain continue
  message was sent: brief, pins, OUT and E-19 unchanged, re-verify the brief sha, do not redo finished steps. No new
  launch message and no new receipt row; this is a continuation, not a relaunch.
- Open check at landing: W2 reported 29 pins, not 30. Reconcile this against BRIEF_W2's pin table before accepting
  W2 (INFERRED: a counting difference in its report, not a pin mismatch, since it said all pins match).
- CURSOR is unchanged: JOHN_WRITER_WAVE, 3 lanes in flight.

## 2026-11-09 - W1 landed GREEN (deterministic); W4 launched (OW-31 cap 3)

- W1 (John 1:1-1:51) DELIVERED after resuming in place following the 429.
  - Deliverable `john_w/lane_W1/W1_rows.jsonl`, sha256 083fbc5f823d95ba943c4b1877b63046e2efa37d3e992c3ae6fab81b067b2a68,
    9 rows, 0 CR bytes, matching the lane's reported sha.
  - Orchestrator re-run (MEASURED) on a private copy in `john_w/verify/W1`, under `_scratch_write_guard`:
    check_tiling GREEN with 0 problems; `_validate_writer_part_john` GREEN with 0 problems and 0 warnings;
    run_validator_suite hard GREEN with 8 triage flags (universals, answered by the writer) and no dead members.
  - Landing row appended through `append_landing_row.py`; receipts 1e89cce7... -> de424bb3...
    The row was built by the reusable generator `john_w/gen_landing_row.py`.
  - lane_verdict LANDED_GREEN_DETERMINISTIC. This proves form only. The blind row review is still owed (OW-19).
  - For the end review: the extent of the 1:15 saying; the 1:13/1:14 rival and the 1:39/1:40 seam, both held at C;
    and the variant sites, which are disclosed and carry no seam.
- W4 (John 7:1-8:59, which includes the PA 7:53-8:11 under C6):
  - Built with brief e0c42843... and message dd96d652...; brief pin check MATCH; launch message check MATCH.
  - prelaunch_gate PASS was the last command before the launch (E-69).
  - Launch row john_writer_W4_a1#e1, launched_at 2026-11-09T19:37:39Z (measured just after the launch); receipts -> 5e1cdd85...
- In flight: W2, W3 and W4. Still to run: W5-W9. The W2 pin-count check is still open.

## 2026-11-09 - W2 landed GREEN (deterministic); the 29-pin report was reconciled; W5 launched

- W2 (John 2:1-4:54) DELIVERED after resuming in place following the 429.
  - Deliverable sha256 4195789aade219a2966b26ff09c7667b76d0308457cb1d5d7d2be96cccc18a25, 19 rows, 0 CR bytes, matching
    the lane's report.
  - Orchestrator re-run (MEASURED) on a private copy in `john_w/verify/W2`, under the scratch-write guard:
    tiling GREEN; validator GREEN with 0 problems and 0 warnings; suite hard GREEN with 0 flags.
  - Landing row appended; receipts 5e1cdd85... -> d809cb06...
  - lane_verdict LANDED_GREEN_DETERMINISTIC. This proves form only. The blind review is still owed (OW-19).
- Pin-count check CLOSED.
  - REPORTED: the W2 writer said "All 29 pinned inputs match".
  - MEASURED: BRIEF_W2 has 30 pin-table rows, and `campaign/_brief_pin_check.py --brief John/writer_lanes/BRIEF_W2.md`
    returns MATCH.
  - So the inputs were intact, and the 29 was a miscount in the writer's report. The landing row records this.
- Flagged for the end review:
  - frontier onsets at 3:16-21 and 3:31-36, both C and low: who is speaking;
  - the 2:12 one-verse bridge;
  - live merge rivals at 3:8/3:9 and 4:15/4:16;
  - the punctuation of the absolute ego eimi at 4:26.
- W5 (John 9:1-10:42): brief 8b917949..., message 4be77850...; both checks MATCH; prelaunch_gate PASS was the last
  command. Launch row john_writer_W5_a1#e1, launched_at 2026-11-09T19:47:10Z (measured just after the launch); receipts -> f12cfbf9...
- In flight: W3, W4 and W5. Still to run: W6-W9.

## 2026-11-09 - W3 landed GREEN (deterministic); W6 launched

- W3 (John 5:1-6:71) DELIVERED after resuming in place following the 429.
  - Deliverable sha256 aa6d3350c7b32dfe56abf6c4d1b436d152fc518476954bc882d668443a99aeca, 16 rows, 0 CR bytes, matching
    the lane's report.
  - Orchestrator re-run (MEASURED) through the new reusable `john_w/verify_part.sh`:
    - it refuses on a sha mismatch;
    - it runs the three tools on a private copy under the scratch-write guard;
    - it exits non-zero unless all three are GREEN.
    Result: tiling GREEN with 0 problems; validator GREEN with 0 problems and 0 warnings; suite hard GREEN with 0 flags.
  - Landing row appended; receipts f12cfbf9... -> 0152a64b...
  - lane_verdict LANDED_GREEN_DETERMINISTIC, form only; the blind review is still owed.
  - Handled by the writer and checked by the validator arms:
    - C5: 5:3-4 sit in one row; the SBLGNT 5:3 and 5:4 absence is disclosed, and 5:4 is cited web=rp only.
    - C4: the 6:69 SBLGNT reading is disclosed.
    - C8: 6:4 is calendar texture and opens no row.
  - For the end review:
    - the 5:24/5:25 hinge;
    - the 6:51/6:52 seam, with 6:51-58 as the rival;
    - the in-speech C seams at 5:23/24, 5:38/39 and 6:34/35;
    - 6:1-15 at 15 verses, the upper edge of the size limit.
- W6 (John 11:1-12:50): brief c12c4e98..., message ae1e5ccd...; both checks MATCH; prelaunch_gate PASS was the last
  command. Launch row john_writer_W6_a1#e1, launched_at 2026-11-09T19:49:44Z (measured just after the launch); receipts -> f7314e2f...
- In flight: W4, W5 and W6. Landed: W1, W2 and W3. Still to run: W7-W9.

## 2026-11-09 - W5 landed GREEN (deterministic) with a self-disclosed E-19 deviation; W7 launched

- W5 (John 9:1-10:42) DELIVERED.
  - Deliverable sha256 d7e3ce57fab743a712ea61ae26f86d19d82048b6cca7e3a4a9b4ea62b9b3c456, 12 rows, 0 CR bytes, matching
    the lane's report.
  - verify_part.sh (MEASURED): tiling GREEN with 0 problems; validator GREEN with 0 problems and 0 warnings; suite
    hard GREEN with 23 triage flags (refs_mirror, plus universals 11 and register 12), all non-hard and left for
    review.
  - Landing row appended; receipts f7314e2f... -> 751dfc0c...
- E-19 DEVIATION (REPORTED by the lane, which disclosed it itself):
  - What happened: after a failed bash heredoc, the lane ran one `ls` existence check on the exact path of its own
    OUT/work/gen_rows.py. It listed no directory, ran no glob, and read nothing outside OUT.
  - Impact (INFERRED): none on the deliverable. The check touched only the lane's own scratch, and the output is
    deterministic GREEN.
  - Disposition: the output is accepted. The deviation is recorded in the landing outcome field.
  - LEDGER CANDIDATE (not yet written to the ledger), added to the OWED list: E-19 slips after a tool failure. The lane
    reached for `ls` to recover from a failed heredoc. The brief could name the recovery path, which is to rewrite the
    file with the Write tool and never probe for it.
- For the end review:
  - 9:41/10:1 not taken as a seam: the 9:39-10:6 row is C, medium_low and frontier, and the double amen at 10:1 is the
    rival;
  - the 9:38/9:39 edge, with 9:35-41 as the rival;
  - the 9:22-23 aside kept inside its row;
  - ngram7 reuse at 9 rows against a gate of 10, so there is little headroom if rows are merged.
- W7 (John 13:1-17:26): brief c14d8ed4..., message df20b0d3...; both checks MATCH; prelaunch_gate PASS was the last
  command. Launch row john_writer_W7_a1#e1, launched_at 2026-11-09T19:57:13Z (measured just after the launch); receipts -> d1f61129...
- In flight: W4, W6 and W7. Landed: W1, W2, W3 and W5. Still to run: W8 and W9.

## 2026-11-09 - W4, W6 and W7 interrupted by a 429 and resumed in place

- All three lanes stopped on the API 5-hour usage limit (HTTP 429, rate_limit), before any deliverable was written.
  Each one's last reported step (REPORTED):
  - W4 was starting on the text;
  - W6 was writing an early cursor record;
  - W7 was building its per-verse dossier and early continuity record.
- After the reset, each was resumed by SendMessage as the same execution (#e1), at 2026-11-10T00:36:23Z (measured). As with W1-W3, no
  new receipt row was written. The resume message restated that the brief is binding and that E-19 applies.
- In flight: W4, W6 and W7. Landed: W1, W2, W3 and W5. Still to run: W8 and W9.

## 2026-11-10 - W6 and W4 landed GREEN (deterministic); W8 and W9 launched; a second E-19 deviation (W4)

- W6 (John 11:1-12:50), resumed after the 429, DELIVERED.
  - Deliverable sha256 3ce40f6da1a5f5e851b813a5618de4779b35ea3a6d14116a62247dde5de29388, 22 rows, 0 CR bytes,
    matching the lane's report.
  - verify_part.sh (MEASURED): tiling GREEN with 0 problems; validator GREEN with 0 problems and 0 warnings; suite
    hard GREEN with 25 triage flags (universals lexical words, plus the refs_mirror worklist), none hard.
  - Landing row appended; receipts d1f61129... -> ff94abdd...
  - REPORTED: the lane's own first suite run was HARD RED (citation_sweep, ngram7), and it cured both before
    delivery.
  - For the end review:
    - the 11:57/12:1 seam at C, against 11:55-12:8 as one row;
    - 12:44-50 held inside P29 at medium_low and frontier: is it a detached proclamation after 12:36?
    - the RP mid-verse pilcrow at 12:36 cannot be represented at verse granularity;
    - 11:54 as a bridge, against 11:47-54;
    - 12:27-33 typed dialogue rather than prayer, with the 12:26/27 seam at C;
    - the 11:37/38 seam at C;
    - the 11:41-42 thanksgiving begins mid-verse.
- W4 (John 7:1-8:59, PA included), resumed after the 429, DELIVERED.
  - Deliverable sha256 9153f4a2733e749f7172be96bce3b285bc3b14f76481498168b31c1a59f70824, 19 rows, 0 CR bytes,
    matching the lane's report.
  - verify_part.sh (MEASURED): tiling, validator and suite all GREEN, with 0 triage flags.
  - Landing row appended; receipts ff94abdd... -> 330371f7...
  - REPORTED: the lane cured 73 flags to 0 by rewording. The review lanes should check that the cures did not change
    the meaning.
  - For the end review:
    - the PA internal seams 7:53-8:1 | 8:2-9 | 8:10-11, against merging 8:2-11; the RP PA.csv alternate wording was
      UNAVAILABLE to the lane;
    - the 7:39 aside kept inside 7:37-39;
    - 8:27/28 at C, against a single 8:21-30 row;
    - the 8:59 RP tail kept in 8:52-59;
    - 7:1-9 kept as one row;
    - the narrow splits at 7:49/50 and 8:51/52.
- E-19 DEVIATION #2 (W4; REPORTED by the lane, which disclosed it itself):
  - What happened: after a compaction, the lane ran one grep on a guessed path the brief does not name,
    M8_fable/../greek_substrate/tools/greek_lib.py. That is one directory level off from the pinned path. It returned
    No such file, and nothing was read.
  - It was not a listing or a glob, but it breaks the exact-path law.
  - Taken with W5's `ls`, this makes two E-19 slips in this wave, both following a tool failure or a compaction.
  - LEDGER CANDIDATE, added to the OWED list: a lane recovering after a compaction re-derives paths from memory
    instead of re-reading the brief. The proposed fix is a brief line telling the lane to re-open the brief by its
    pinned path after any compaction and take every path from it.
- W8 (John 18:1-19:42): brief 92bfbd82..., message 896c1a52...; both checks MATCH; gate PASS. Launch row
  john_writer_W8_a1#e1.
  - Its launched_at, 2026-11-10T00:41:10Z, was measured when the row was written, which was after the W4 landing.
    That is minutes after the actual launch: a recording lag.
- W9 (John 20:1-21:25): brief bb62bb7b..., message 46fa98ec...; both checks MATCH; gate PASS as the last command.
  Launch row john_writer_W9_a1#e1, launched_at 2026-11-10T00:41:54Z (measured just after the launch). Receipts 330371f7... -> a11e9cdd...
- In flight: W7, W8 and W9. Landed: W1, W2, W3, W4, W5 and W6. Nothing is left to launch.

## 2026-11-10 - W7 landed GREEN (deterministic)

- W7 (John 13:1-17:26), resumed after the 429, DELIVERED.
  - Deliverable sha256 f271a23e0ca958854bac1078818cf6d9ce6aede8ccb2e999241e5296e529d0da, 26 rows, 0 CR bytes,
    matching the lane's report.
  - verify_part.sh (MEASURED): tiling, validator and suite all GREEN, with 0 triage flags.
  - Landing row appended; receipts a11e9cdd... -> 60fd6e26...
  - REPORTED: the lane's first suite run was RED on ngram7, and it cured that and 5 universals flags by rewording. The
    review lanes should check that the cures did not change the meaning.
  - For the end review:
    - the 13:38/14:1 seam at C, against 13:36-14:4;
    - the 14:14/15 and 17:11 onsets at C (the 17:11 vocative is mid-verse; the rival onset is 17:9);
    - the 14:31/15:1 aporia, disclosed;
    - 15:12-17 kept in P32, with the rival parent seams at 15:17/18 and 16:4/5 recorded;
    - 14:25 read as an onset.
- In flight: W8 and W9. Landed: W1-W7.

## 2026-11-10 - W9 landed GREEN (deterministic)

- W9 (John 20:1-21:25) DELIVERED.
  - Deliverable sha256 d04599d5c9077e7dc1c2f10748a037c26085d6b78321a553534d5219c3269c33, 12 rows, 0 CR bytes,
    matching the lane's report.
  - verify_part.sh (MEASURED): tiling, validator and suite all GREEN, with 0 triage flags.
  - Landing row appended; receipts 60fd6e26... -> 85f35f0c...
  - REPORTED: the lane cured 10 first-run flags by rewording. Three overflowed Bash outputs went to harness
    tool-results files; the lane did not open them and re-ran each command with its output redirected.
  - For the end review:
    - whether 20:30-31 and 21:24-25 stand as rows or as parent seams;
    - the 21:17/18 double amen not taken;
    - the merge rivals 20:24-29 and 21:1-8;
    - the 20:31 verb form (no morphology layer: UNAVAILABLE).
- In flight: W8. Landed: W1-W7 and W9.

## 2026-11-10 - W8 landed GREEN (deterministic); John writer wave COMPLETE, 9/9 parts

- W8 (John 18:1-19:42) DELIVERED.
  - Deliverable sha256 85deccaf7e659cc49fbfb7d02494e47067a3e1f4d365bd28fc51b4b7d56ef50f, 18 rows, 0 CR bytes,
    matching the lane's report.
  - verify_part.sh (MEASURED): tiling, validator and suite all GREEN, with 0 triage flags.
  - Landing row appended; receipts 85f35f0c... -> 3b603ade2d8f8b16f1fa790f1308e0ef1d8def79a6161b77b994fee09077a135.
  - REPORTED: the lane's first suite run was HARD RED on ngram7, with 2 web_quotes flags, and it cured both by
    rewording and paraphrase.
  - REPORTED BORDERLINE E-19: it ran Get-Item on exact named paths to read file sizes. The lane calls it a stat, not
    a listing, but E-19 forbids existence checks. It joins the OWED E-19 candidate with W5 (\`ls\`) and W4 (a guessed
    path).
  - For the end review:
    - 18:33-40 kept whole, against a cut at the RP mid-verse pilcrow in 18:38;
    - 19:35 witness aside kept in 19:31-37;
    - the RP mid-verse pilcrow in 19:16 against the 19:16/17 parent seam;
    - the 19:14 calendar clause kept inside its row;
    - the SBLGNT connective at 19:38;
    - the accents on Pilate's name at 19:1 and 19:8.
- WHOLE-BOOK CHECK (MEASURED):
  - Method: the nine deliverables were concatenated in order W1..W9 into the private copy
    john_w/verify/BOOK/john_all_copy.jsonl, and check_tiling was run under the scratch-write guard.
  - Result: tiling GREEN, 0 problems, 879 verses, 153 rows, 0 CR bytes; the copy's sha256 begins 0add74c1e9632286.
  - The receipts hold 9 launch rows and 9 completion rows.
  - Rows per part: W1 9, W2 19, W3 16, W4 19, W5 12, W6 22, W7 26, W8 18, W9 12.
- In this wave, the lanes' own first suite runs were RED on W6, W7 and W8. Each lane cured its RED before delivery,
  and every delivered part is GREEN on the orchestrator's re-run.
  - Several lanes cleared flags by rewording: W4 cleared 73, W7 5 plus ngram7, W8 ngram7 plus 2, W9 10.
  - The blind review must check those rewordings for meaning drift.
- OWED, additions to the OW-39 list:
  - the E-19 slip pattern after a tool failure or a compaction (W5, W4, and W8 borderline), as a ledger entry with a
    proposed brief fix;
  - a check that the flag-cure rewordings did not change the meaning.
  The rest of the OWED list is unchanged.
- CURSOR: phase = JOHN_BLIND_REVIEW (OW-19: two blind lanes at least, built on the 1Cor review pattern). Writer
  deliverables: john_w/lane_W#/W#_rows.jsonl, with shas as recorded in the landing rows.
  Next: build the review tooling and briefs for John on the 1Cor/review pattern, then launch the lanes. This is a
  phase boundary, so compact here.

## 2026-11-16 - John writer drafts combined and installed (John/writer/), whole-book checks GREEN

- Combine: `john_w/combine_john_writer.py`, 1Cor shape (m8_combined_writer_rows.v1). It changes only
  chunk_index_in_book (renumbered 1..153 across the book, as the 1Cor combine did). Before writing, it proves that
  re-serializing reproduces every part line byte for byte. Output sha 6ac79882d151e4f997cca29f898837bf08d15081c5387e50f7fc370b29e644b0,
  153 rows, 0 CR. Confidence: medium 97, medium_low 33, high 21, low 2.
- Whole-book tiling (MEASURED on a scratch copy under the scratch-write guard): GREEN, 879/879 verses.
- Book-wide suite (MEASURED, same copy): hard_status GREEN, 56 triage flags, 0 dead members. ngram7 is GREEN across
  the parts, unlike 1Cor. The 56 flags equal the per-part sum (W1 8 + W5 23 + W6 25), so the combine adds no new flag.
  FLAGS appear on refs_mirror, universals and register; every other check is GREEN.
- Joins: none of the 8 part boundaries falls inside a parent collection (same_parent false at all 8). Limit: a
  deterministic combine proves coverage, order and form, not the quality of any seam.
- Disclosed: the first combine run was wrapped in an outer scratch-write guard. That guard set TEMP, so the inner
  guard refused its own root, and the run stopped before tiling. It wrote only inside john_w/combined, which I removed.
  The re-run used the guard on the inner checks only; the combine itself writes only inside its OUTDIR. A narrow
  find over John/, campaign/ and 1Cor/ for files newer than the script found none, and worktree status was unchanged
  at 3 M / 17 ??.
- Install: pin guard CLEAR; `_create_only_install.py --selftest` GREEN; John/writer/ created (it did not exist);
  manifest of 11 files (draft_W1..W9, draft_rows_combined.jsonl and its .report.json, report sha
  ef450953b2b055f6869332bce4c3238613ef9a096be2b8a460e29449938058a9) dry-run OK and then installed. A second dry run
  was REFUSED (destination exists), which shows the install is create-only. The receipt
  John/writer/john_writer_install_receipts.jsonl (sha a7971af7eea22fa066c22411989b85dfc32820fb297c89bff1c5eb0fa1085fec)
  was built from the installed bytes, re-hashed against the manifest, and itself installed create-only.
  `_eol_digest_audit.py --check` on all 12 files: LF_CLEAN.
- CURSOR: phase = JOHN_BLIND_REVIEW. Next: port the 1Cor S1 review tooling (build_review_launch, BRIEF_S1 template,
  launch and landing row scripts, make_review_landing) to John with counted replacements and fixture tests, then
  launch S1 with the E-62 message check and prelaunch_gate as the last command. The OWED list is unchanged; the
  meaning-drift check on the flag-cure rewordings (W4, W7, W8, W9) should go into the S1 brief.

## 2026-11-16 - John S1 review tooling ported and installed (John/review/); S1 launched

- Port: `john_w/gen_review_scripts.py` makes exact replacements, each with an expected count. It refuses on a count
  mismatch, on CR, or on a 1Cor token left outside a provenance line. Sources:
  - 1Cor/review/{build_review_launch.py, BRIEF_S1.template.md, install_review_output.py, test_red_members.py,
    tools/make_review_landing.py};
  - John/writer_lanes/append_{launch,landing}_row.py, which become append_review_{launch,landing}_row.py, derived
    exactly as 1Cor/review derived its own.
- Additions to the John port:
  - Q8 REWORDING DRIFT (the meaning-drift check on the flag-cure rewordings, owed since W4/W7/W8/W9), with a
    `rewording` deliverable key, also added to make_review_landing's S1 schema.
  - Q3 stress regions: 1:1-1:18, 5:1-5:18, 7:53-8:11, 13:31-14:31 and 20:30-21:25, with a sample of at least 45 rows.
    All ten §7 scrutiny targets stay in Q2 at full coverage.
  - The lens line now reads "two blind lanes plus the ORIGINAL_LANGUAGE_OR_VERSIONAL lane" (§11).
  - The budget is ~100 tool calls.
  - make_review_landing has S1 only in LANES. Its S2-S6 schema rows are inert data. It loads close_lanes only if
    the file exists.
- MISTAKE, disclosed: the combine report truncates one suite value.
  - What happened: `combine_john_writer.py` line 78 built per_check from the suite's full report. It cut any member
    that has no status key to the first 80 characters of its JSON. So the installed
    John/writer/draft_rows_combined.report.json stores greek_normalize_dryrun as a truncated string instead of the
    `ok=N fixed=N defects=N` line the suite prints.
  - Impact: none on the rows or the gates. Hard status and flags are unaffected, and so is the install receipt, which
    carries no per_check.
  - Values (MEASURED): ok=1084 fixed=0 defects=0, both from the untruncated validator report (sha 9e3372bd...) and
    from the suite's printed summary.
  - How it surfaced: the ported red_members refused the unrecognised form, which is the intended fail-closed path.
  - Root cause: I read the full report instead of the suite's printed per_check, which the 1Cor combine used.
  - Sibling audit: a grep for value truncation across john_w, john_p0 and john_tk found that one site only.
  - Control: the installed report stays as installed (create-only). build_review_launch.corrected_per_check
    replaces exactly that truncated value, only with the value printed in the sha-pinned
    combined/verify/suite.out (3bdbd07c...), whose only other content must be the guard's banner. It refuses
    otherwise, and the brief says the value was corrected.
  - Regression test: test_red_members.py PASS 8. It checks that the raw truncated form is refused, the correction
    gives GREEN, and a non-truncated value is left unchanged.
  - Rule for the next book: its combine must copy the suite's printed per_check.
  - Ledger entry OWED.
- Install:
  - mkdir John/review and John/review/tools; pin guard CLEAR on John/review.
  - Manifest of 7 files (`john_w/install_review_manifest.json`): dry run OK, then installed. A second dry run was
    REFUSED (destination exists).
  - LF_CLEAN on all 7 files. The test passes in place, and no __pycache__ was written.
  - sha16: build_review_launch 1c8f1972c42db9dc, BRIEF_S1.template cfd7b615a9cf477f, append_review_launch_row
    4236fa9ba7a8819b, append_review_landing_row 6009559ff61b2893, install_review_output 6dbcb3eaf2925b19,
    test_red_members 24ecf3d3d50dcb0c, tools/make_review_landing 4afeb9341b1dd99c.
- Build:
  - The dry run, then the real build. Brief John/review/BRIEF_S1.md sha
    fca239ac623bc4cb827b86da86c0cbf6f37c4f6b33aa05dbef95c48b1b059e9d, identical in both runs; 32 pins; LF_CLEAN.
  - brief_pin_check MATCH and launch_message_check MATCH, with no gaps.
  - Message john_r/john_review_msgs/launch_message_S1.txt, sha
    2cac0a7e51321c53068d2fdeea63165397299028615a5e1137a1a00e4f12abaa.
  - The rendered brief has no unfilled placeholders and no 1Cor or other-book tokens. The "437" hits are inside sha
    digests. Every SP\John path in the template exists.
- Launch:
  - prelaunch_gate GATE: PASS as the last command, then S1 launched (general-purpose, opus, background). OUT is
    john_r/john_s1.
  - Launch row john_writer_wave_spot_review_s1_a1#e1 appended to John/review/john_review_attempt_receipts.jsonl, sha
    2f770e5898b4d24d5c2b6d67672dadb002619cb6636d71067bf4dd0a45158046, LF_CLEAN.
  - launched_at was recorded as the UTC time when the row was written, about a minute after the Agent call. The
    first attempt omitted the required --launched-at and wrote nothing.
- CURSOR: phase = JOHN_BLIND_REVIEW, S1 in flight. Next: S1 landing. That means make_review_landing, then
  append_review_landing_row, then install_review_output, then the controlling round. OWED adds the ledger entry for
  the combine-report truncation.

## 2026-11-16 - John S1 landed (fit_with_changes, 16 findings); deliverable installed

- Completion facts (from the notification): 119264 tokens, 71 tool uses, 1073574 ms.
- Deliverable john_r/john_s1/john_writer_wave_spot_review_S1.json, sha 237f8dace9d8174465f630daeb36b04059d4a440148aa071786b56c03f89dd8b.
  The sha was re-measured and matches the lane's claim.
- Verdict fit_with_changes. Severity: 2 major, 9 minor, 5 note.
  - Major: S1-01 (W8 uses the pilcrow as the seam-marking agent) and S1-02 (W8 rationales carry no tier tags).
    Both are routed to fixup:W8.
  - Minor:
    - tool_fix: S1-03 (check_register misses §8 rule 3), S1-04 (triage_flags leaves out refs_mirror's 97-citation
      worklist) and S1-11 (false positives in the universals check).
    - fixup: S1-05 (W5) and S1-06 (W6) refs not mirrored; S1-07 (W4) [MEASURED] used on interpretive claims;
      S1-08 (W5) register leaks; S1-09 (W8) over-graded high; S1-10 (W7-014) high on an INFERRED inclusio.
  - Note:
    - orchestrator_cwo: S1-12 (ngram7 at gate 7) and S1-14 (density of universal vocabulary).
    - tool_fix: S1-13 (the validator's --book-index).
    - fixup:W4: S1-15 (W4-017 phrasing).
    - fable_end_review: S1-16 (frontier questions).
- Reproduced by the lane:
  - tiling 879/879;
  - the suite (GREEN, 56 flags; Greek ok=1084, defects=0);
  - ngram7 GREEN at gate 10;
  - all 1084 Greek runs byte-exact.
- Sample and drift: the sample was 76 rows. Of 57 seams, 12 were not accepted. Of 9 rewordings, 0 drifted.
- Uncertainties the lane named, carried to the controlling round:
  - Its universals count (76) differs from the tool's (51).
  - It is unsettled whether IN_SPAN refs must be mirrored.
  - Its scrutiny-target list was rebuilt after compaction.
  - Its seam verdicts rest on the edge sentences, not a full read.
- E-19 slip, self-disclosed: one Grep on SP/John with a glob filter limited to three brief-named files. It is
  recorded and not excused. This lane joins the E-19 slip pattern seen in W5, W4 and W8; the ledger entry is
  already OWED.
- Landing:
  - make_review_landing reported 0 problems over 56 work files.
  - The landing row was appended to John/review/john_review_attempt_receipts.jsonl (2f770e58... -> e0c241e3...).
  - install_review_output: the dry run OK, then installed John/review/john_writer_wave_spot_review_S1.json
    (237f8dac...). The install row moved the receipts to
    e1e550c43b99ee3fb6f48262f3350cc33f952b6d863c5997c0fd1d29c2d09f3c.
  - Both files LF_CLEAN. No .tmp file was left.
  - Tool usage note: install_review_output's --expect-before pins the receipts file, not the destination. My first
    dry run passed ABSENT and was REFUSED with nothing written.
- CURSOR: phase = JOHN_CONTROLLING_R1. Next: port the 1Cor CONTROLLING_BRIEF_E1 tooling to John, then build and
  launch the controlling round on the S1 queue.

## 2026-11-16 - John controlling round 1 tooling ported and installed; CTL_E1 launched

- Port: `john_w/gen_ctl_scripts.py` makes counted exact replacements and refuses on a count mismatch, a CR, a residual
  1Cor token outside a provenance line, or an ast failure. It produces:
  - `John/review/build_ctl_launch.py` (from 1Cor/review/build_ctl_launch.py) sha16 a68c8388b5b3ab7c;
  - `John/review/tools/make_ctl_landing.py` (from 1Cor/review/tools/make_ctl_landing.py) sha16 1bf85aec69b83808;
  - `John/review/append_ctl_launch_row.py`, a create-only SIBLING of the installed append_review_launch_row.py (lanes
    CTL_E1..CTL_E6), sha16 14d45143af6587f8. No installed file was edited.
- John-specific additions:
  - The brief's RUN list makes check_register, check_refs_mirror and the part validator READ ONLY.
  - The brief discloses the truncated greek_normalize_dryrun in the combine report (measured ok=1084 fixed=0 defects=0).
  - The contested-interpretation examples are 7:53-8:11, 5:3b-4, the 14:31/15:1 aporia, and the speech extent at
    3:16-21 and 3:31-36.
  - The gate names the three primaries (two blind lanes plus ORIGINAL_LANGUAGE_OR_VERSIONAL, §11). The budget is ~50
    tool calls.
- Install:
  - Pin guard CLEAR on John/review and on John/review/tools.
  - Manifest `john_w/install_ctl_manifest.json`: dry run DRY_OK on 3 files, then INSTALLED.
  - LF_CLEAN on all 3 files, and ast OK.
- Queue proposals: `john_w/gen_ctl_e1_items.py` writes `john_w/ctl_e1_items.json`, 22 items: S1-01..S1-16,
  S1-ROUTING, U-UNIVERSALS-COUNT, U-SCRUTINY-LIST, U-SEAM-EDGES, U-E19-S1 and GATE-E1.
  - Proposed TF-1: a mark-as-agent pattern in check_register.
  - Proposed TF-2: refs_mirror's worklist reported beside triage_flags, whose meaning stays unchanged.
  - Proposed TF-3: in check_universals, add 'arrest' to EST_ALLOW, mask the exact 'read-only' and 'inform(s) only',
    and skip the labels in boundary_evidence_refs; a fixture proves that bare 'only' still flags.
  - Proposed fix-ups: W8 (S1-01, 02, 09), W5 (S1-05, 08), W6 (S1-06), W4 (S1-07, 15) and W7 (S1-10). W5 and W6
    mirror all citations, per refs_mirror's own contract (no IN_SPAN exception). No grade is raised.
  - S1-16 goes to Fable's end review.
- Build: the dry run, then the real build, against receipts e1e550c4.
  - The queue John/review/john_controlling_agent_queue_e1.v1.json has sha16 ab1125cb50cf6fab.
  - The brief John/review/CONTROLLING_BRIEF_E1.md has sha ad70d0757976598e22335b4b024b939f150083e1341b80955216d87a19f65deb,
    identical in the dry run and the real build. It carries 24 pins.
  - brief_pin_check MATCH and launch_message_check MATCH, with no gaps. LF_CLEAN.
  - The message john_r/john_review_msgs/launch_message_CTL_E1.txt has sha
    9e93dc17f28664e07a2f12301f0868e0a9d07006c92a5d0b127569b7d72845b0.
  - The receipts are unchanged by the build, because S1 was already installed.
- Launch:
  - prelaunch_gate GATE: PASS as the last command, then CTL_E1 launched (general-purpose, opus, background). OUT is
    john_r/john_ctl1.
  - Launch row john_controlling_rulings_r1_a1#e1 appended. Receipts e1e550c4 -> be033df420f3f43902df83e5e580318e1c205a2a53c0bff7984f36697721b6ae,
    LF_CLEAN.
  - launched_at is 2026-11-16T20:36:30Z, inside [message mtime 20:36:09Z, row write].
- CURSOR: phase = JOHN_CONTROLLING_R1, CTL_E1 in flight. Next: land CTL_E1 (make_ctl_landing, then
  append_review_landing_row, then install_review_output). Then TF-1..TF-3 with fixtures, as ruled, then the FIXUP-1 lanes.

## 2026-11-16 - controlling round 1 (CTL_E1) landed and installed; TF-1..3 installed by receipt; fixup_may_launch true (OW-36)

- CTL_E1 LANDED_WITH_FORM_PROBLEMS: the only problems are the order ids CTL-01 and CTL-02, which the agent added
  beside the S1 ids; both are accepted as written (they name real defects in W3-006, W2 and W6). Landing row built by
  `review/tools/make_ctl_landing.py`, then the rulings were installed byte-identical as
  `review/john_controlling_agent_rulings_r1_e1.v1.json` bd6f7e27d12b. Receipts be033df4 -> b2ddc1a4 (landing) ->
  230a35f6 (install).
- OWN SLIP (low; disclosed in the landing notes): make_ctl_landing.py was ported from 1 Corinthians with
  `author_fixup:W[1-6]` and listed four false order-target problems (W7, W8). Fixed in place 1bf85aec69b8 ->
  cc8cbb762f82 to W[1-9], pre copy `.pre_1bf85aec69b8`; the row was rebuilt. Sibling audit: the only other
  part-range literal is `append_ctl_launch_row.py` range(1, 7), which is the CTL_E1..6 round count and correct. Ledger
  candidate (E-65 class: a predecessor's part range carried by a port). OWED: check the 1Cor and Daniel equivalents.
- TF-1..3 drafted to the rulings (scratch `john_w/gen_tf_r1b.py`; the pre-ruling draft gen_tf_r1.py and its own
  pattern and refs ordinal skip are NOT carried), then installed in place by scratch `install_tf.py` (CR refused before
  the destination is touched; digests pinned; create-only pre copies; os.replace; post-check):
  `tools/check_register.py` a15e558b89e2 -> a2aa386f3752 (TF-1, S1-03 + CWO-JOHN-01 verbatim, per sentence; plus
  'inventory' and 'as C<n> asks' arms), `tools/run_validator_suite.py` 59d7db369247 -> 1d2376fee9e7 (TF-2, S1-04,
  summary.worklists), `tools/check_universals.py` 227c5445e987 -> ad1499b17f2b (TF-3, S1-11; no refs ordinal skip).
  Fixtures `review/tool_fixes/fixtures_tf_john.py` 3fc3395040a9 run from the installed location ->
  `fixtures_tf_john.result.json` 8b614ed53c64 ALL_PASS: register selftest 71 vectors and universals 11 cases GREEN;
  TF-1 only adds (per part and class); TF-2 slices W1 0, W5 45, W6 52 reconciled; full draft hard GREEN,
  dead_members [], worklists.refs_mirror 97 reconciled. Receipts appended by the ported
  `review/tool_fixes/append_tool_fix_row.py` 4e0e9eba7eaf: 230a35f6 -> 874851c0 (TF-1) -> a13763e6 (TF-2) -> 07b5b05d
  (TF-3) -> 85ca6faf (gate_flip fixup_may_launch false -> true).
- U-UNIVERSALS-COUNT and register per part, pinned draft 6ac79882d151, before -> after: register 12 -> 57 (W2 0->3,
  W3 0->8, W4 0->9, W5 12->15, W6 0->7, W8 0->15; W1, W7, W9 0); universals claims/flags 51/44 -> 42/35 (W1 9/8 -> 8/7,
  W6 25/25 -> 17/17; W3 1/0, W5 15/11, W9 1/0 unchanged; W2, W4, W7, W8 0/0). The suite's triage_flags will read
  92 (57 + 35) on this draft; TF-2 keeps refs_mirror outside that count by design.
- MEASURED LIMIT of the ruled predicate (recorded, not patched; listed for Fable's end review): its 60-character gap
  admits no dot, so a dotted citation between the mark and the verb is not reached. 15 sentences on the draft have that
  shape (W2-003, W2-011, W2-017, W3-001, W8-002..007, W8-014, W8-016..018, W9-012); W8-014 and W8-018 carry no other
  hit. They are dispositioned in the CWO-JOHN-01 coverage report, and S1-02 rewrites all 18 W8 rows regardless.
- Cursor: JOHN_TF_R1 -> JOHN_CWO_R1 (CWO-JOHN-01/02/03 coverage reports with dispositions, then FIXUP-1 W8 first, at
  most three in flight; diff gate per S1-ROUTING).

## 2026-11-16 - CWO-JOHN-01/02/03 baseline coverage reports (pre FIXUP-1)

- Sweep `review/cwo_sweep_john.py` (predicates verbatim from the rulings; per sentence on [.;] with citation dots
  protected for 01/02, per content leaf for 03) on the pinned draft 6ac79882: 153 rows, 2007 sentences, 2365 leaves.
  Report `review/cwo_john_baseline_report.v1.json` 54acfeca5c92 (every hit dispositioned; ruled dispositions cite the
  ruling, the rest are orchestrator dispositions by content, INFERRED and contestable by S2 and the lenses). Receipt
  `cwo_coverage_report` 85ca6faf -> e0b413e2.
- CWO-JOHN-01: 38 hits, the same 38 TF-1 flags; 19 row_defect (W8 15, W3-006, W2-014, W2-017, W5-009, all pre-ruled);
  19 not_defect_recorded (W2-002, W3-001 x2, five W3 grade sentences, nine W4 parentheticals, all pre-ruled; W5-001
  'paragraph-mark census' and W6-001 'staged mark inventory' as noun uses, both rewritten anyway under CWO-JOHN-03).
- CWO-JOHN-02: 103 hits by the ruled per-sentence predicate (W4 71, W6 6, W7 25, W9 1), above the ruling's heuristic
  scan (42/1). 85 row_defect: W4 60 under S1-07 (author retags by content); W7 24 SBLGNT wordings -> EXTRACTED; W6-010
  'neither decides' -> INFERRED. 18 kept: W9-012 (ruled); 11 W4 verse-position lists; W6 skeleton agreements (007,
  009, 013, 021) and W6-019 position; W7-016 same-words comparison. W6 and W7 receive tags-only orders.
- CWO-JOHN-03: 12 hits, all row_defect: W5 8 (S1-08), W6-001 x2 and W6-002 (CTL-02), and W6-012 'as C1 asks', a
  predicate hit the ruling did not list, added to the W6 order. W9-006 not matched (as ruled).
- TENSION (recorded, listed for Fable's end review): the ruling adds not-defect noun uses to TF-1 'as a negative
  vector', but the verbatim predicate flags them, so they cannot be negative vectors without narrowing the ruled
  predicate. They stay recorded not_defect and remain register triage flags (E-12).
- CORRECTION of the TF entry above (own slip, low: a measuring window crossed sentence ends): the dotted-gap LIMIT is 7
  sentences, not 15, all in W8 (W8-002, 003, 005, 006, 007, 014, 017), all inside the S1-02 rewrite; 22 more such
  sentences carry an exempting 'informs' clause. The TF-1 receipt text (line 7) still says 15; this entry and the report
  supersede it (receipts are append-only).
- Cursor: JOHN_CWO_R1 -> JOHN_FIXUP1 (W8 first, at most three in flight; orders = rulings verbatim plus the
  row_defect hits of this report).

## 2026-11-17 - FIXUP-1 landed and applied; S2; controlling round 2; TF-4/TF-5; CWO-JOHN-04/05/06 report; fixup_may_launch true for FIXUP-2 (receipts lines 12-38)

CARRIER CORRECTION (E-81 item 2): this section covers receipts lines 12-38, which the previous section did not. Every
later section names the last receipts line it covers.
- FIXUP-1 (lines 12-27): W8, W4, W5, W6, W7, W3, W2 landed; W4 was relaunched once (17 LANDED_WITH_PROBLEMS, 22 relaunch,
  26 LANDED). Applied rows `fixup/draft_rows_fixup1_applied.jsonl` 5fd13617982e (153 rows).
- Post-FIXUP-1 report `review/cwo_john_post_fixup1_report.v1.json` f4ebb41c2a37 (line 28): 01 17 hits, 0 open; 02 18, 0
  open; 03 0 hits; TF-1 mark_as_agent on W8 = 0.
- S2 (lines 29-31): `review/john_fixup_wave_review_S2.json` d2ef46a71867, readiness fit_with_changes, 1 change
  required, 10 new findings.
- CTL_E2 (lines 32-34): `review/john_controlling_agent_rulings_r2_e1.v1.json` ef4c081f8c42, 14 rulings (S2-01..S2-10,
  CTL-03..05, GATE-E2), with form problems disclosed. Controller-added ids CTL-03..05 are permitted by the brief, but
  make_ctl_landing.py counts them as unknown (OWED).
- TF-4 (line 35): check_register a2aa386f -> 00710ceef45c, pre copy `.pre_a2aa386f3752`; selftest 72 vectors GREEN; the
  dotted-gap vector is a LIMIT (expected miss).
- TF-5 (line 36): cwo_sweep_john 649b6c84 -> 5754bf2e528b, pre copy `.pre_649b6c84a7ea`; selftest 18 GREEN;
  the 01-03 output is identical. Fixtures `review/tool_fixes/fixtures_tf45_john.py` 70d6f99c25fd ALL_PASS (result
  4987998f78f3). The TF-1..3 fixtures, re-run into scratch, are ALL_PASS.
- Report `review/cwo_john_tf5_sweep_report.v1.json` d33c65196624 (line 37), every hit read by hand:
  04 14/14 (3 row_defect W3-005, 012, 016; 11 locating not_defect); 05a 12/11; 05b 38/18; 05c 1/1; 05d 34/25 (the
  controller's 31/24 plus the 3 cor_ tokens, which also hit cor and are disposed once under CTL-03); cor 6/3; 06 5/5 with
  0 false positives.
  - Writer-brief check: no John brief prescribes 'Frontier question for Fable' or 'end review' as prose. The only
    mention is the frontier_flag_considered field definition. The b arm is RELEASED, so W7's order is live.
  - CTL-03 generator check: `_build_device_inventory_john.py` emits all 15 cor_control formulae into the inventory's
    formula pool, unmarked except by family name, and `writer_lanes/_validate_writer_part_john.py` does not refuse
    them. This is a tool finding for the next wave and is not installed now.
  - OPEN ORCH-JOHN-CTLSIG-1: 12 observed_substrate_signals elements in 12 rows cite John's own *_control keys
    (hora_any, semeion_any, heorte_any, amen_any, eimi_ego_inverted). No ruling covers them. They are a question for
    S3, and FIXUP-2 does not touch them.
- Gate flip `fixup_may_launch` false -> true (line 38) under gate.fixup_launch_conditions, without a further ruling.
- E-81 recorded in the ledger (the S2-10 E-19 recurrence and this carrier lag).
- OWED (cumulative; E-80, OW-39 and this round):
  - make_ctl_landing should accept controller-added ids;
  - a port check that the recorder and landing maker know every lane;
  - a cursor-first rule in every lane brief;
  - pycache and generator escape slips;
  - combine-report truncation;
  - apply should check receipt outcomes;
  - check_role_tokens lets '1John' pass;
  - the 1Cor/Daniel harness live-root sibling audit;
  - DAD ingest of E-69..E-81;
  - make_worklist path fragility;
  - the plural cosmetic;
  - TF-4's dotted-gap shape remains an unwidened LIMIT;
  - inventory control-family role marking and a writer-validator refusal (CTL-03 finding);
  - the carrier-gap check (E-81);
  - HOT_STATE and the 22 hardcoded scratchpad paths;
  - the Phase 0 checkpoint commit (owner, OW-39);
  - the Fable end review (DEFERRED) and the transcript audit.
- Cursor: JOHN_FIXUP2_GATE_OPEN -> JOHN_FIXUP2.
  - Next: port fx1 (build_fixup1, fx1_licence, land_fixup1, make_worklist) to FIXUP-2 for W1-W7 and W9, with W8 none.
  - Briefs carry the exact spans and licences in words from S2-03, S2-04, CWO-04/05/06, CTL-03, CTL-04 (W9-005
    flag) and CTL-05 (W2-004, 005, 006, 009 tags).
  - At most three in flight. The apply manifest records validator runs for all nine parts. The FIXUP-2 receipt carries
    the cor_control maintainer notice.
  - Then S3 under s2_conditions (a)-(j), with cursor-first and the Grep clarification.

## 2026-11-17 - FIXUP-2 tooling installed; first three FIXUP-2 lanes launched (receipts lines 39-41)

This section covers receipts lines 39-41 (E-81: every section names the last receipts line it covers).
- fx2 tooling, ported from fx1 and installed create-only in `John/fixup/fx2/`:
  - fx2_licence.py 6aa51808: 73 licensed pairs, with kinds spans 59, spans_tags 4, tags 4, elem_remove 3, refs_elem 2, flag_true 1;
  - make_baseline.py a6d52cb3;
  - land_fixup2.py e114f4fa: an exact-span diff gate, a Greek-run guard, role_tokens GREEN, the frozen triage baseline, the sweep dispositions, and validators for all nine parts at apply;
  - build_fixup2.py 7c9a5012, generated from build_fixup1.py by count-checked replacements (scratch gen_build_fixup2.py), plus a hand fix that adds the W2 ctl05_tagged_sentences template;
  - fixtures_fx2.py 102722af.
  - The scratch copies had CRLF (Write/Edit on Windows). They were normalised to LF before install, and the installer's CR refusal held (MEASURED 0 CR, no BOM).
- Baseline `fixup/fx2/triage_baseline_fixup1_applied.v1.json` f5a3787f, MEASURED from SP on a scratch copy of the pinned rows:
  - suite GREEN;
  - every sweep hit resolves to a hand-classified disposition: row_defect 99, kept 18, not_defect_recorded 17, not_defect 11.
- Fixtures from SP: 30 vectors ALL_PASS. Part-validator stdout digests differ between runs because stdout embeds the work path (MEASURED, 2 hits in W1's output), so rc is the comparison, not the digest.
- The make_worklist path-fragility item is fixed in the fx2 port (make_baseline.triage resolves the path). fx1 is unchanged, so the OWED item stays for fx1.
- New recorder `review/append_fx2_launch_row.py` 3bf87ead, derived from append_fx1_launch_row.py:
  - rows_pinned is taken from fx2_licence, because the input lives under John/fixup, not John/writer;
  - the catcher names S3.
- Briefs and messages for all eight parts were built, each with brief_pin_check MATCH and launch_message_check MATCH:

  | part | brief | message | pairs |
  |---|---|---|---|
  | W6 | d23efca5 | 8932b49f | 18 |
  | W4 | ee891432 | d918a64f | 11 |
  | W2 | c2f5d83f | c000add8 | 15 |
  | W1 | bf6e3d2d | d21002ae | 7 |
  | W3 | a134f051 | 82022109 | 4 |
  | W5 | 3b75c72c | 8e2f53b6 | 7 |
  | W7 | d5588c42 | 267bcea0 | 5 |
  | W9 | 01510211 | 6cbc9aa6 | 6 |

- Launched W6 (line 39), W4 (line 40) and W2 (line 41), all general-purpose on opus, in the background.
  - prelaunch_gate GATE: PASS was the last command before each launch.
  - For W4 and W2, the sent text was checked against the message file bytes: equal.
- `fable_end_review/routed_items.v1.jsonl` fce28205 (24 items), generated by gen_routed_items.py 88494120:
  - S1-09, S1-16 and CTL-01 from r1;
  - S2-04, S2-09 and CTL-04 from r2;
  - 18 CWO-JOHN-05b row items carrying the disclosed questions verbatim.
  - All are OWED under OW-28 and OW-30.
- Cursor: JOHN_FIXUP2 (lanes in flight: W6, W4, W2).
  - Next: land each part as it completes (`fixup/fx2/land_fixup2.py land`, then a completion row via `review/tool_fixes/append_tool_fix_row.py`).
  - Then launch W1, W3, W5, W7 and W9 as slots free, at most three in flight.
  - Then apply all eight, write the FIXUP-2 receipt with the cor_control maintainer notice, run the post-FIXUP-2 checks, and write the S3 brief.
- OWED: unchanged from the previous section, apart from the fx2 note above.

## 2026-11-17 - TF-6 lander scope fix; W4 and W6 LANDED; W2 relaunched as #e2; W1 and W3 launched (receipts lines 42-48)

This section covers receipts lines 42-48 (E-81).
- Orchestrator mistake, disclosed (severity low):
  - land_fixup2.sweep_verdict ran the CWO-JOHN-05cor test before the part-scope test, so every part's landing counted the 6 cor hits on W6 rows as open against itself.
  - MEASURED on the first W4 #e1 landing run: LANDED_WITH_PROBLEMS, and the only problem was those W6 hits. That row was kept in scratch as W4_row_preTF6.json and never appended.
  - Root cause: the fx1->fx2 port, plus fixtures that ran only with all nine parts in scope.
  - The gate failed closed. The only state written was the create-only landed2/W4_e1 copy of the deliverables, which is byte-identical to what the later landing re-used.
- TF-6 (line 42):
  - The scope test now runs first. At land the scope is the landing part; at apply it is all nine parts, so CTL-03's 0 in any field still holds book-wide.
  - Four regression vectors were added to fixtures_fx2.py: scope W4 shows no cor hit and only W4 rows; scope W6 shows 6 cor hits and only W6 rows.
  - land_fixup2.py e114f4fa -> f24cbe76 and fixtures_fx2.py 102722af -> 85dd2953, installed in place by scratch install_tf6.py (install_tf2 contract, .pre_ copies kept, dry run first).
  - Fixtures from SP: 34/34 ALL_PASS, rc 0.
  - Briefs, messages and the launch recorder do not pin the lander digest (MEASURED by grep).
- W4 #e1 LANDED (line 43): 11 pairs; suite, ngram7, tiling and part validator all clean; sweep 0 open, 28 kept; kept_context_moved = 1 (CWO-JOHN-04, W4-010, 'following unit'). Notification usage: 150273 tokens, 26 tool uses.
- W6 #e1 LANDED (line 44): 18 pairs; the 3 cor elements were removed; 0 cor hits anywhere (lane-reported, and confirmed by the lander's own-part sweep); kept_context_moved = 1 (CWO-JOHN-02, W6-007, device_notes). Notification usage: 96334 tokens, 38 tool uses.
- W2 #e1 LANDED_WITH_PROBLEMS (line 45):
  - A new universals flag, claim 'each', on W2-014 boundary_rationale inside the arm-d span; book triage is 53 against the baseline's 52.
  - The lane's final message claimed triage was within the baseline. Measurement contradicts it (self-report error; the lander caught it, which is the designed catcher).
  - Prior finding: scratch john_r/m8recon/fx2land/W2_e1_prior_finding.txt.
- W2 #e2 launched (line 46):
  - FIXUP2_BRIEF_W2_e2.md 5501d7ec; message d6966d70.
  - The brief pins landed2/W2_e1.
  - The gate was re-run after a stray read so that it was the last command before launch.
- W1 #e1 launched (line 47) and W3 #e1 launched (line 48). Each sent text was verified equal to its message file by substitution.
- Cursor: JOHN_FIXUP2 (in flight: W2 #e2, W1, W3).
  - Queue: W5, W7, W9.
  - Then apply W1-W7 and W9, write the FIXUP-2 receipt with the cor_control maintainer notice, run the post-FIXUP-2 checks, and write the S3 brief.
- OWED: unchanged, plus one new item: "harness Write/Edit outputs are CRLF on Windows and must be normalised before install". Note also that completion rows go through review/append_review_landing_row.py; append_tool_fix_row.py accepts only tool_fix_install, gate_flip and cwo_coverage_report.

## 2026-11-17 - usage-limit interruption; W2 #e2, W3 and W1 LANDED; W5, W7 and W9 launched (receipts lines 49-54)

- Interruption: the three running lanes (W2 #e2, W1, W3) all stopped on the account's 5-hour usage limit (HTTP 429). Each had verified its digests and done no row work. After the reset, the orchestrator resumed each one by message, with orders unchanged.
  - These were the same executions, so no new launch rows were written.
  - Each landing note records the interruption. Notification usage covers the resumed segment only; the pre-interruption usage was not reported (UNAVAILABLE).
- Receipts lines:

  | Line | Record | Receipts sha after |
  |---|---|---|
  | 49 | W2 #e2 LANDED | 0675f64d |
  | 50 | W5 #e1 launched at 10:54:10Z | 4ed49535 |
  | 51 | W3 #e1 LANDED | 420bdfbd |
  | 52 | W1 #e1 LANDED | 7819381f |
  | 53 | W7 #e1 launched at 10:55:44Z | 2c797888 |
  | 54 | W9 #e1 launched at 10:56:04Z | f363e91c |

- W2 #e2 LANDED (line 49):
  - The only new change rewords W2-014's first span to "(EXTRACTED: the coming-hour phrase stands in both sayings)"; RP has the phrase at both 4:21 and 4:23.
  - The other 14 pairs are byte-identical to #e1.
  - Book triage is 52, equal to the baseline; sweep 0 open on W2.
  - Rows 790c4cc8, changes bee9b296.
  - The lane disclosed that this execution did not re-read book_strategy sections 5, 7 and 8 or the rulings; it digest-checked them only.
- W3 #e1 LANDED (line 51):
  - 4 pairs, all strongest_rejected_alternative: W3-005, W3-012 and W3-016 under S2-02/CWO-04, and W3-013 under arm b.
  - The suite was GREEN with triage 52; kept 7, kept_context_moved none.
  - Lane-disclosed: its first W3-005 draft turned citation_sweep RED ("double amen at 5:23"); the lane reworded it and the suite re-ran GREEN.
  - Rows 898b7a7c, changes a09ebf53.
- W1 #e1 LANDED (line 52):
  - 7 pairs: arm b on W1-003, -004 and -008; arm d on W1-005 and -007; arm a on W1-006 and -009, where grade C stays (REPORTED) and the INFERRED textual reason was added.
  - Triage 52; sweep 0 open.
  - Rows cb57aa4e, changes 42e6d1be.
  - Lane-disclosed: it wrote the deliverables before its licence check finished (the check was re-run and confirmed), and ran two targeted content searches inside named files opened by exact path (not a listing or glob).
- Every send was verified equal to its message file by template substitution.
  - The gate was the last command before each Agent call. The order was: gate W7, Agent W7, then the W7 recorder and the W9 gate in one command (gate last), then Agent W9 and the W9 recorder.
- Lane reports agree: the triage baseline keys use padded ids (W4-010) while the suite and register flags use unpadded ones (W4-10, W3-1). Every count matched after normalisation, and the lander's triage_rise compares on padded ids (make_baseline.row6, MEASURED from source), so its zero rise is sound. Noted for the S3 brief.
- Cursor: JOHN_FIXUP2.
  - Landed: W1, W2 #e2, W3, W4, W6.
  - In flight: W5, W7, W9. Nothing queued.
  - Next: land W5/W7/W9, then `apply --parts W1,W2:e2,W3,W4,W5,W6,W7,W9`.

## 2026-11-17 - W7, W5 and W9 LANDED; FIXUP-2 APPLIED; post-FIXUP-2 coverage receipt (receipts lines 55-58)

- W7 #e1 LANDED (line 55):
  - 5 device_notes pairs, arm b; kept 1.
  - Rows 1d602d63, changes 74c6b4b5.
  - Lane-disclosed: four of the five spans stated no question, so none was invented; a pre-existing CWO-JOHN-02 hit on W7-016 lies outside the licence.
- W5 #e1 LANDED (line 56):
  - 7 pairs: six boundary_rationale arm d, plus W5-007 device_notes arm b.
  - Suite GREEN, triage 52, rise []; ngram7 GREEN; 0 open; validator rc 0.
  - Rows 1df5cbbd, changes 3b8fe33c. Notification usage: 149700 tokens, 32 tool uses.
  - Lane-disclosed:
    - two drafts tripped CWO-JOHN-01 and a universals flag, and were reworded before delivery;
    - W5-010 keeps the upper-case label 'FESTIVAL family' (not an arm-d hit; a register question for S3);
    - a heredoc turned a backslash-r into a CR in a private scratch script (scratch only).
- W9 #e1 LANDED (line 57):
  - 6 pairs: W9-005 frontier_flag_considered (CTL-04); 3 strongest_rejected_alternative spans and 2 boundary_evidence_refs elements, arm b.
  - All gates clean; kept 1.
  - Rows 14e23331, changes 74568ebf. Notification usage: 134864 tokens, 24 tool uses.
  - Lane-disclosed:
    - W9-012.boundary_rationale keeps a pre-existing CWO-JOHN-02 hit outside the licence;
    - arm-b disclosures keep the pinned [ASSUMED] tier.
- APPLY: `land_fixup2.py apply --parts W1,W2:e2,W3,W4,W5,W6,W7,W9` wrote create-only:
  - `fixup/draft_rows_fixup2_applied.jsonl` 9a4dcd728f3d;
  - its manifest 29087fdca8ab.
  - 73 licensed fields in 56 rows (W1 7, W2 15, W3 4, W4 11, W5 7, W6 18, W7 5, W9 6); W8 unchanged.
  - Whole-book gates on the merged rows:
    - suite GREEN, triage 52, rise [], refs_mirror 0, role_tokens GREEN;
    - ngram7 GREEN at gate 10, with no offending gram (the cross-part collision risk the lanes disclosed did not occur);
    - tiling 879/879; part validators W1-W9 rc 0.
- Orchestrator re-run of cwo_sweep_john.py on the INSTALLED applied rows (scratch digest 590a5abc1760):
  - 01 17, 02 18, 03 0, 04 11 (W4 9, W8 2);
  - 05a/b/c/d 0; cor 0 in any field; 06 0.
  - Lander: 0 open row_defect; 44 kept; kept_context_moved = 2, the same two first seen at the W4 and W6 landings (CWO-JOHN-02 W6-007 device_notes; CWO-JOHN-04 W4-010 boundary_rationale). Carried to S3 to re-judge.
- Receipt line 58: `cwo_coverage_report` with the CTL-03 cor_control maintainer notice. Receipts f58fab97 -> ea7b9510.
- Every count above is a claim for S3 to test. primaries_may_launch stays false.
- Cursor: JOHN_FIXUP2 -> JOHN_S3.
  - Next: build `review/build_s3_launch.py` and `review/BRIEF_S3.template.md`, ported from the S2 pair.
    - s2_conditions (a)-(j) verbatim;
    - pins: the FIXUP-2 applied rows plus manifest, the landed2 deliverables and the FIXUP2 briefs;
    - S3 reads the 51 S2-01 rows plus every changed row;
    - carried items: ORCH-JOHN-CTLSIG-1, W2's CTL-05 tag question, the W4 arm-a tier questions, the INFERRED reason clauses in W1 and W3, the W7 unworded questions, the pre-existing CWO-02 hits on W7-016 and W9-012, W5-010's 'FESTIVAL family', the two moved-context kept hits, and padded versus unpadded ids.
  - Then launch S3 with an S3 launch recorder (a sibling of append_review_launch_row.py).

## 2026-11-17 S3 launched (cursor JOHN_S3, S3 in flight)

- Installed (create-only, LF, MEASURED shas): John/review/append_s3_launch_row.py 9ebd4c3c2bf26865e2084417a3ada73e1e75a8f07f75f716fdbae60c4aed6636; John/review/BRIEF_S3.template.md e658823eaf63f6ed6c347dd16d8a2978cf1940ba1875a1b3bf15d5cc66500cd4; John/review/build_s3_launch.py 49c5bd29e74cc35252e9e58e5d1faf3bdaf348b0c80f92db192cda232f50c515.
- Builder read sets recomputed from bytes, equal to EXPECT: s2_01 51, fx2_changed 56, union_b 89, untouched_g 6 (W2-013 W2-016 W3-011 W3-014 W3-015 W7-025), s1 76, s2u 15. Dry-run brief cmp-identical to the real build.
- BRIEF_S3.md bb5cd65660088d2bc8ef5471427112f8060285913f0b355b5a70fa4c9283774e; launch message e067a87cb3a465ff4ef19cbd49be8d8286c6d9991e7cff1c5bac55c92e2f20bf; brief_pin_check MATCH; _launch_message_check MATCH, gaps []. Prelaunch gate PASS 2026-11-17T11:11:42Z, last command before the Agent call (opus, background).
- Receipt line 59: john_fixup2_wave_review_s3_a1#e1 launch row; receipts ea7b9510... -> ea34e5ae8bb4767aeb47ffd8e400b890e51b5c47f2514af9f9c9341f4b1189ed.
- Next: on completion, verify the S3 deliverable against the brief schema and land it with append_review_landing_row.py; if fit and gate (a)-(j) met, gate_flip primaries_may_launch via append_tool_fix_row.py; then the lenses (two blind row-review lanes + ORIGINAL_LANGUAGE_OR_VERSIONAL); then the John close. Phase 0 checkpoint commit still deferred (OW-39).

## 2026-11-17 S3 landed; tool fix; post-FIXUP-2 CWO report (cursor JOHN_CONTROLLING_R3)

- S3 landed (receipts line 60: outcome landed, problems [], 3 minor + 8 note) and installed (line 61: `John/review/john_fixup2_wave_review_S3.json` sha fde5494532500ef5817280e3b4a371813d46abed3286a5ac257a65eb84099952). Readiness **fit_with_changes**; s2_conditions (a)-(j) all met by S3's own runs. changes_required: S3-01 (fixup W4/W6 retags), S3-04 (fixup W6-012), S3-02 (orchestrator_cwo, spliced SBLGNT clauses), S3-03 (orchestrator_cwo, class ids in prose). The gate does not flip on fit_with_changes (r2 primaries_note), so controlling round 3 runs next.
- Tool fix (in place, pinned, pre copy `.pre_f8b23bb7cf7a`): `John/review/tools/make_review_landing.py` f8b23bb7cf7a -> 80acb44f42c7 adds the S3 lane and S3's own schema keys (full_reads, untouched_rows) in place of the keys the 1Cor port carried (changed_rows, untouched_sample). **E-65 recurrence candidate** (a port carried its predecessor's schema); ledger entry OWED.
- Installed `John/review/cwo_john_post_fixup2_report.v1.json` sha 72fa65d8aa21 (receipts line 62, cwo_coverage_report): per-hit dispositions of the installed sweep 5754bf2e on rows 9a4dcd72; agrees with line 58 (44 kept, 0 open). MEASURED.
- S3 lane-disclosed slips: two os.path.isfile calls (**E-19 recurrence candidate**, OWED to the ledger); cursor_brief written after the pin check (S2-10 not_cured; S3-06 carries the template fix).
- Round-3 queue: 12 items (S3-01..S3-11 + GATE-E3), builder dry run clean (22 pins). Receipts now 62 lines, sha 4686fb4c70a1.
- OWED (carried): E-80 and the outstanding fixes per OW-39; the E-65 and E-19 candidates above.

## 2026-11-17 CTL_E3 launched (cursor JOHN_CONTROLLING_R3, CTL_E3 in flight)

- john_controlling_rulings_r3_a1#e1 launched 2026-11-17T11:49:27Z (receipts line 63, file 689824f10df7); brief CONTROLLING_BRIEF_E3.md 1c233fbaee8c, message 7471c1b05487, queue john_controlling_agent_queue_e3.v1.json a96383fdb415; prelaunch gate PASS. OUT john_r/john_ctl3. One lane in flight.
- Next: land CTL_E3, then FIXUP-3 per its orders (S3-02 predicate installed by receipt first), the S4 delta check, the gate flip, the lenses and the John close.

## 2026-11-17 CTL_E3 landed; TF-7 installed; TF-7 coverage report (cursor JOHN_TF8)

- CTL_E3 landed (receipts line 64, problems []) and installed (line 65: `John/review/john_controlling_agent_rulings_r3_e1.v1.json` sha 2fe08a21fb00). 12 rulings: S3-01 ratify (W4/W6-022 retags to INFERRED), S3-02 adopt (CWO-JOHN-07, W4 spans), S3-03 (CWO-JOHN-08 arms e-h), S3-04 (W6-012 reason sentence), S3-05 (ORCH-JOHN-CTLSIG-1 = 65 elements in 40 rows, MEASURED; record in the next landing note), S3-06 (S4 brief cursor-first, forbidden forms verbatim), S3-07 (W2 tag-only), S3-09 (W7-005 phrase); S3-08 and S3-10 deferred to fable_end_review with S2-09. Gate: fixup_may_launch false until TF-7 and TF-8 by receipt; parts W2,W4,W5,W6,W7,W8; primaries_may_launch false until S4.
- TF-7 installed in place (line 66): `John/review/cwo_sweep_john.py` 5754bf2e528b -> 9dc65f189010, pre copy `.pre_5754bf2e528b`; selftest 40 vectors GREEN from the installed location (`tool_fixes/cwo_sweep_tf7_selftest.result.json` b3b701681e14); 01-06 and cor output identical on 9a4dcd72 (31 keys, MEASURED). Counts equal the controller's dry run: 07 15/11; 08e 21/17, 08f 28/21, 08g 4/4, 08h 2/2.
- TF-7 coverage report of record (line 67): `John/review/cwo_john_tf7_sweep_report.v2.json` a02e1bca97e0. 07: 13 defect hits = 12 span instances in 10 W4 rows; 2 not_defect (W3-001, W4-013 8:12 tag-then-comma). 08: 55 hits, all defect. fixup3_spans_by_part W2 6, W4 20, W5 1, W6 20, W7 11, W8 9.
- **D-1**: W8-018 BR has one arm-f TRANSITION hit counted by the controller but omitted from the author_fixup:W8 row list. Orchestrator reading (INFERRED): licensed to FIXUP-3 W8 under S3-03; S4 checks it; routed to fable_end_review.
- **Mistake 1 (E-73 class)**: report v1 (52463f700d60) recorded three digests over CRLF scratch bytes (the guard's stdout on Windows writes CRLF); the create-only installer refused the CRLF selftest. v1 stays installed, never receipted; v2 digests LF copies and the generator asserts no CR. Sibling audit: no other recorded digest came from guard stdout (MEASURED on the existing scratch files only).
- **Mistake 2 (patch-escape recurrence)**: a heredoc patch script with non-raw strings put literal CR bytes into the report generator source; fixed by byte splice (source 0 CR). Prevention: patch text only through Write/Edit or raw strings, CR asserted absent before use.
- OWED to the ledger (with E-80 and the OW-39 fixes): the E-65 and E-19 candidates, the CRLF-digest slip and the patch-escape recurrence.
- Next: TF-8 (fx3 licence + lander with whole-field sha256 before/after verified against the bytes), then the fixup_may_launch gate_flip by receipt, then FIXUP-3 (<=3 lanes), apply, S4.

## 2026-11-17 TF-8 installed; fixup_may_launch flipped (cursor JOHN_FIXUP3_LAUNCH; covers receipts lines 68-69)

**TF-8 installed create-only into the new folder `John/fixup/fx3/` (receipts line 68).** Pin guard CLEAR; installed with `_create_only_install.py --manifest`. Files and digests:
- `fx3_licence.py` e5b86fb51e1f
- `make_baseline3.py` 87229c8de572
- `triage_baseline_fixup2_applied.v1.json` 57aeb20f5fbb
- `land_fixup3.py` 9c9d56b461f6
- `build_fixup3.py` 0d5f13361d48
- `fixtures_fx3.py` 99de42a27a90
- `fixtures_fx3.result.json` afcfbd5b4070

**Licence (fx3_licence.py).** 64 pairs.
- By kind: spans 52, spans_tags 2, retag 3, tags 7.
- By part: W2 13, W4 14, W5 1, W6 17, W7 11, W8 8.

**Baseline (make_baseline3.py, on rows 9a4dcd72; MEASURED).** row_defect 68, not_defect 13, not_defect_recorded 17, kept 17, kept_context_moved 1.

**Lander (land_fixup3.py).**
- It verifies field_sha256_before and field_sha256_after on every changes.json entry against the bytes, with exactly one entry per changed field; an entry for an unchanged field is refused.
- It writes a per-part field-digest table, compares Greek runs in order, refuses a MEASURED rise in tags fields, checks the W2 S3-07 record with `s307()`, and records source_rows and applied sha256 in the apply manifest (S3-11).

**Fixtures (MEASURED).** 42 vectors ALL_PASS, both from scratch and from the installed location, under the scratch-write guard (john_r/fx3fix_inst). The battery on the pinned rows:
- suite GREEN, role_tokens GREEN, ngram7 GREEN, tiling rc 0, all nine validators rc 0, no triage rise;
- open hits exactly the 68 row_defect (07 13, 08e 21, 08f 28, 08g 4, 08h 2, no cor); kept 48;
- the TF-6 scope tests for W4 and W6 pass.

Validator stdout digests are path-dependent: they are equal after path normalisation (W1, W6) and the battery rows are byte-identical.

**Builder dry run.** All six briefs built in scratch (john_r/fx3dry). Per-part pair counts equal the licence, D-1 appears only in W8's brief, S3-07 only in W2's, and nothing is left over from fx2.

**Fixture corrections before install (fixture faults, not tool faults).**
- The spans_tags negative vector appended text after a span that ends its field. That counts as a rewrite of the span (INFERRED reading, disclosed in the TF-8 receipt), so the vector now changes a word before the span.
- The digest vector rewrote a W4 span holding Greek, which the lander rightly refused. The vector now uses a W4 span with no Greek.

**Gate flip (receipts line 69).** `fixup_may_launch` false -> true, per r3 `gate.fixup_may_launch_flips_when`, on lines 66 (TF-7 and its selftest), 67 (the -07/-08 coverage report) and 68 (TF-8). primaries_may_launch stays false.

**Ledger.** E-82 appended (ledger 0e22ec102cf3 -> 99ac9a5bb7e0). It records:
- the E-65 candidate (make_review_landing) and the E-19 candidate (S3 os.path.isfile);
- the CRLF-digest slip and the patch-escape recurrence (twice; the second was a heredoc newline in port_lander.py, caught at parse);
- the OW-39 safeguard status.

**OWED (carried).**
- The carrier check (the last receipts line named here vs the receipts line count; E-81).
- Q8 rewording drift.
- The 1Cor and Daniel equivalents of the E-65 port check.

**Receipts.** 69 lines, sha e262bd9b17b8.

**Next.** Build the FIXUP-3 briefs and messages with `fixup/fx3/build_fixup3.py --part P` (the ledger is final, E-69). Then launch with E-62, at most three lanes (W4, W6, W7 first, then W2, W8, W5), land with `land_fixup3.py land`, and apply all six. Then S4 (cursor-first; the D-1 check; ORCH-JOHN-CTLSIG-1 65 elements in 40 rows), the primaries flip, the lenses and the John close.

## 2026-11-17 FIXUP-3 first wave launched: W4, W6, W7 in flight (cursor JOHN_FIXUP3; covers receipts lines 70-72)

**Cursor and recorder.**
- RESUME_PROMPT cursor is now JOHN_FIXUP3_LAUNCH (881bc95878e3 -> da38d128ec4e; pre copy `.pre_881bc95878e3`).
- New launch recorder `John/review/append_fx3_launch_row.py`, d85633f8f7c0, installed create-only with the pin guard CLEAR on John/review.
  - It was ported from append_fx2_launch_row.py (3bf87ead9989) by counted replacements in scratch `john_w/fx3src/port_fx3_appender.py`.
  - A leftover check refuses any surviving fx2 name or key; the result was parsed and CR-checked.
  - Refusal rules are unchanged.

**Briefs** (built by `fixup/fx3/build_fixup3.py`; brief_pin_check MATCH and launch_message_check MATCH on each; ledger pinned at 99ac9a5bb7e0):

| Part | Pairs | Brief | Message |
|---|---|---|---|
| W4 | 14 | `John/fixup/FIXUP3_BRIEF_W4.md` 102ce15237d3 | 4cd6600ba048 |
| W6 | 17 | `FIXUP3_BRIEF_W6.md` fbe63f0bb47e | 077376943bf2 |
| W7 | 11 | `FIXUP3_BRIEF_W7.md` bc21af47bb7e | c9f89ad0f298 |

**Launches** (E-62: prelaunch gate PASS as the last command before each Agent call; general-purpose, opus, background):

| Line | Execution | OUT (john_r) | launched_at |
|---|---|---|---|
| 70 | john_fixup3_W4_a1#e1 | john_fx3\W4 | 16:20:59Z |
| 71 | john_fixup3_W6_a1#e1 | john_fx3\W6 | 16:21:36Z |
| 72 | john_fixup3_W7_a1#e1 | john_fx3\W7 | 16:21:58Z |

- Receipts after line 72: b40cf5f598fa.
- W4 launched_at is a lower bound. It is the measured time of the first gate run; the gate was re-run, still last, to read its verdict, and the Agent call followed within about 20 s. The recorder first refused a guessed time later than now, which was correct. Every later launch takes `date -u` immediately after the gate.

**In flight: W4, W6, W7** (three lanes, the cap).
- Pending: W2, W8, W5. Each launches when a lane frees, under E-62, with a fresh build if the ledger changes (E-69).

**On restart:** reconcile receipts lines 70-72 against each OUT before any relaunch, and resume a saved agent rather than duplicating it.

## 2026-11-17 FIXUP-3: W7, W4, W6 LANDED; W2, W8, W5 in flight (covers receipts lines 73-78)

**Landings** (`fixup/fx3/land_fixup3.py land`; every one problems [], suite GREEN, ngram7 GREEN, tiling ok, open []; row files 0 CR):

| Line | Part | Rows / fields | Kinds | Triage | Kept | rows_applied |
|---|---|---|---|---|---|---|
| 73 | W7 | 11 / 11 | spans 11 | 52 | 1 | 721fbaab |
| 75 | W4 | 12 / 14 | spans 12, retag 2 | 52 | 28 | fee6c67c |
| 77 | W6 | 14 / 17 | spans 16, retag 1 | 50 | 5 | ba9827e5b9dd |

- Lane usage (MEASURED from notifications): W7 139018 tokens / 18 tools / 243548 ms; W4 97826 / 34 / 472803; W6 111438 / 40 / 537461.

**Launches** (E-62 gate PASS as the last command; `date -u` taken in the gate call):

| Line | Part | Brief | Message | launched_at |
|---|---|---|---|---|
| 74 | W2 | 9d18f92ae4fb | 7b445de426f5 | 16:26:47Z |
| 76 | W8 | 7fffe77add67 | ce30aa97a4a2 | 16:29:31Z |
| 78 | W5 | c08562d4defb | 5d1331bb720e | 16:32:19Z |

- W5's first gate ran at 16:31:09Z; the message file was read after it, so the gate was re-run (PASS) as the last command and that time is recorded.

**Carried to S4** (lane-reported uncertainties, INFERRED until checked):
- W7: one EXTRACTED tag split into EXTRACTED (wording) + INFERRED (function); W7-002/005 carry empty tiers lists in changes.json.
- W4: the CWO-JOHN-07 splits add a [MEASURED] at the citation with the continuation [INFERRED].
- W6: W6-012 S3-04 new reason is INFERRED; glosses replace snake keys; baseline register key shape differs from the live report.

**Receipts.** 78 lines, sha 2e6876efcbf3.

**Next.** Land W2, W8, W5 on notification; then `land_fixup3.py apply --parts W2,W4,W5,W6,W7,W8`; then S4.

## 2026-11-17 FIXUP-3: W2 LANDED; W8 #e1 LANDED_WITH_PROBLEMS, #e2 launched (covers receipts lines 79-81)

**W2 LANDED (line 79).**
- Rows / fields: 10 / 13 (spans 4, spans_tags 2, tags 7).
- Checks: problems []; suite GREEN; triage 52, equal to baseline; ngram7 GREEN; tiling 879/879; open []; kept 1.
- rows_applied: 28dc248c19a6.
- Lane usage: 154081 tokens, 27 tools, 382761 ms.

**Carried to S4 from W2** (INFERRED until checked):
- In W2-002 and W2-009, the plain-English name of the formula now sits next to an existing EXTRACTED tag; re-tiering was not ordered.
- S3-07 counted a sentence as tagged if it holds any tag. S4 may require one tag per claim clause.

**W8 #e1 LANDED_WITH_PROBLEMS (line 80).**
- Rows / fields: 5 / 8 (spans 8).
- Every hard gate was GREEN, and ngram7, tiling and the CWO sweep (open []) passed. The lane stdout files were BOM-encoded; the lander re-measured.
- The one problem, MEASURED: triage counter W8-001 `universals` rose 0 -> 1, above the pinned baseline `{}`.
  - The flag is at `[123].device_notes`, claim word `each` ("... each an I-am saying that stands without a predicate (EXTRACTED)").
- `apply` re-runs the gates and refuses on any problem, so #e1 is not appliable.
- Lane usage: 133054 tokens, 24 tools, 296249 ms.

**Lane misreport, MEASURED.** W8 #e1 reported "the report names no W8 row". Universals flags name a row by its index in the merged rows (`[N].field`), not by decision_id. The brief's per-row triage self-check does not say how to map `[N]` to a decision_id. The W2 lane flagged this same blind spot as an uncertainty. The lander's own mapping caught it, and that mapping is the gate.
- Ledger candidate, OWED (appended after FIXUP-3 lanes land so the in-flight briefs' ledger pin holds; E-69): the fixup-brief triage self-check must map index paths. Add the mapping instruction to the next builder (fx4 or later).

**W8 #e2 launched (line 81, 16:36:33Z).**
- Brief `FIXUP3_BRIEF_W8_e2.md` cf7343ec65dc; message d32669118e97. brief_pin_check MATCH, launch_message_check MATCH, gate PASS last.
- Prior-finding text: scratch `john_w/fx3src/prior_W8_e1.md`. It orders the flag cleared without a universal quantifier and a `[N]`-mapped triage report.

**Orchestrator slip, contained before launch.** The first #e2 build cited "receipts line 81" for the #e1 completion; it is line 80. I typed the number instead of measuring it. `wc -l` before launch caught it.
- The unlaunched, unreceipted files (brief 3bb9cbdc401b, message 6cc143e79ddd) were moved, not deleted, to `john_w/fx3src/*.superseded_*`, and the brief was rebuilt from corrected text.
- Prevention: a receipt line number in any text is taken from `wc -l` in the same command.

**In flight:** W5 (#e1), W8 (#e2). Receipts: 81 lines, sha 30576f23f49a.

**Next.** Land W5 and W8 #e2. Then `land_fixup3.py apply --parts W2,W4,W5,W6,W7,W8:e2`. Then S4.

## 2026-11-17 FIXUP-3 COMPLETE: W5 and W8 #e2 LANDED, applied on six parts, coverage receipt, E-83 (cursor JOHN_S4; covers receipts lines 82-84)

**Landings** (land_fixup3.py land; 0 CR; triage 52 against the frozen baseline, rise []):

| Line | Execution | Fields | Usage (tokens / tools / ms) |
|---|---|---|---|
| 82 | john_fixup3_W5_a1#e1 LANDED | 1 (spans 1: ", FESTIVAL family" removed from W5-010.boundary_rationale) | 132663 / 27 / 286152 |
| 83 | john_fixup3_W8_a1#e2 LANDED | 8 (spans 8; W8-001.device_notes now names the three replies without a quantifier; 7 fields carried from #e1) | 119951 / 25 / 267672 |

**Apply** (`land_fixup3.py apply --parts W2,W4,W5,W6,W7,W8:e2`; every gate re-run; written only under SP through the pin guard):
- `John/fixup/draft_rows_fixup3_applied.jsonl` c4a7e7dbb757, 153 rows, 0 CR; source rows 9a4dcd728f3d (FIXUP-2 applied).
- Manifest `draft_rows_fixup3_applied.manifest.json` 36118de82bf0.
- Parts: W2#e1 13, W4#e1 14, W5#e1 1, W6#e1 17, W7#e1 11, W8#e2 8 = 64 fields. W1, W3 and W9 unchanged. W8#e1 not applied.
- Checks on the scratch copy:
  - suite GREEN, triage 50 against the baseline 52, rise [], refs_mirror 0, role_tokens GREEN;
  - ngram7 GREEN; tiling 879/879 over 153 rows; part validators W1-W9 rc 0.
- Sweep totals: 01 17, 02 18, 03 0, 04 11, 05a-d 0, cor 0, 06 0, 07 2, 08e-h 0. Open on parts []. 46 kept not_defect.
- kept_context_moved (carried to S4 to re-judge):
  - CWO-JOHN-04 W4-012 boundary_rationale ("following unit");
  - CWO-JOHN-07 W4-013 boundary_rationale (the John 8:12 RP/SBLGNT variant sentence).
- A first dry run with `--out-rows` in scratch was refused by the SP-only guard (ValueError); nothing was written.

**Coverage receipt, line 84** (`cwo_coverage_report`, shape of line 58):
- Built by scratch `john_w/s4/receipt_cwo_fx3.py` and appended through `review/tool_fixes/append_tool_fix_row.py` (4e0e9eba7eaf).
- The orchestrator re-ran `cwo_sweep_john.py` 9dc65f189010 on the INSTALLED rows into scratch `john_r/m8recon/cwo_post_fx3.json` b9d6aa8ab21b. Its totals equal the scratch-copy totals (MEASURED; the generator refuses on any difference).
- Receipts e86362ec86b1 -> 26992526a5ae (84 lines, measured by `wc -l`).

**Ledger E-83** (99ac9a5bb7e0 -> b6aa4c4d75c3, pre copy `.pre_99ac9a5bb7e0`):
- the W8 #e1 self-check blind spot: suite flags name rows by `[N]`, and #e1 searched by decision_id;
- my typed "line 81" in the #e2 prior finding (it was line 80), caught by `wc -l` before launch.
- Every brief built from now on pins ledger b6aa4c4d75c3 (E-69).

**OWED** (carried, plus the new item):
- NEW: the next fixup or writer brief builder carries the `[N]` mapping instruction. Until it does, the orchestrator adds it to each brief.
- The E-81 carrier check (last receipts line named in CYCLE_STATE against the receipts line count; refuse a launch on a difference).
- Q8 rewording drift.
- The 1Cor and Daniel equivalents of the E-65 port check.
- CTL-03: the cor_control inventory marking and the writer-validator refusal.

**Next: S4**, the next fresh check (r3 gate.s2_conditions):
- S3-06: the brief opens cursor-first and names the E-19 forbidden forms verbatim.
- S4 reads in full every row FIXUP-3 changed, including the 7 fields W8 #e2 carried from #e1.
- Items carried to S4:
  - the D-1 check for W8-018;
  - the skeleton witness checks for W6-007/009/013/021 and W7-016;
  - ORCH-JOHN-CTLSIG-1 (65 elements in 40 rows);
  - W7's tier split and the empty tiers lists on W7-002/005;
  - W4's CWO-JOHN-07 MEASURED/INFERRED splits;
  - W6's uncertainties (the W6-012 INFERRED reason, glosses replacing snake keys, the baseline key shape);
  - W2: the plain-English formula name beside EXTRACTED in W2-002/009, and one tag per clause under S3-07;
  - W8: the tier tags newly added in W8-001/015;
  - the two kept_context_moved hits above.
- After S4: the primaries_may_launch flip, the lenses (two blind lanes plus ORIGINAL_LANGUAGE_OR_VERSIONAL), and the John close.
- No lane in flight. primaries_may_launch stays false.

## 2026-11-25 S4 landed and installed; S4-N01 confirmed; scratch loss (cursor JOHN_CONTROLLING_R4; covers receipts lines 85-87)

**S4** (john_fixup3_wave_review_s4_a1#e1):
- Launched 2026-11-17T17:00:48Z (receipts line 85). Mid-run the execution hit HTTP 429 (the 5-hour usage limit). It was resumed by SendMessage as the same execution #e1, so no new launch row was written.
- Completion (line 86): outcome completed, problems [] from `review/tools/make_review_landing.py` d73b780d3fe7, LANDED_FORM_OK. Notification facts: 162875 tokens, 119 tool uses, 1765908 ms.
- Installed (line 87): `John/review/john_fixup3_wave_review_S4.json` sha f411ae305b40fb502c21fb284ca194ecceee4fa888c905549d18f4dc7034232b, 0 CR. Receipts now 87 lines, sha 78d3972e0305646d521b6f5fa92a1ece3da25d6d65d31b3728970ce4b02e0a74 (MEASURED by `wc -l` and sha256sum).
- Readiness **fit_with_changes**. 9 new findings: 1 major, 5 minor, 3 note.
  - C-01 / S4-N01 (major), routed fixup:W6: W6-021 device_notes says 12:37 and 12:44 "agree at the skeleton (MEASURED)". At 12:44 they do not.
  - C-02..C-09 / S4-N02..S4-N09 (minor or note; older text outside the FIXUP-3 spans), routed fable_end_review: tier tags in W5-010, W2-009, W2-002, W2-008, W2-010, W4-019, W4-016, W4-003, W8-001 and W8-015, plus the predicate record for ORCH-JOHN-CTLSIG-1.
- S4 reproduced the following:
  - TF-7 selftest GREEN, 40 vectors; TF-8 fixtures ALL_PASS, 42;
  - 53 rows and 64 fields changed, all licensed, digests exact;
  - suite hard_status GREEN; triage 50 against a baseline of 52, with no row rising;
  - tiling 879/879; ngram7 GREEN at gate 10; 1091 Greek runs identical;
  - CWO: 48 remaining hits, all hand-classed not_defect;
  - 126 digest pairs: 122 match, 0 drift.
- Lane-reported uncertainty:
  - the S4-N01 reading depends on taking the claim as about whole verses;
  - the ORCH-JOHN-CTLSIG-1 count differs (53 elements in 39 rows with 8 keys, against the record's 65 in 40 with 11; the predicate is unrecorded);
  - W6-019 was classed without a byte check.
- Lane-disclosed deviations: one Grep on a mistyped single path ("Path does not exist"), two Get-Item .Length calls and one Select-String on its own OUT files. None is a listing, glob or recursive search.

**Orchestrator check of S4-N01 (MEASURED)**: `john_lib.skeleton()` on `load_witnesses()` rp against sbl. At 12:37 the two skeletons are equal. At 12:44 they differ only by RP αλλ against SBLGNT αλλα. The source lines are John_rp.txt line 580 (ἀλλ’) and John_sbl.txt line 579 (ἀλλὰ). The finding holds as S4 reads it.

**Gate**: C-01 is routed fixup:W6, so the r3 flip rule (every change routed fable_end_review or tool_fix) is NOT met. primaries_may_launch stays false. The orchestrator does not re-route a confirmed major defect to pass the gate. The next step follows the round precedent:
1. controlling round 4 (CTL_E4) rules on S4-N01..N09 plus GATE-E4;
2. FIXUP-4 on W6 only, if ordered;
3. a delta check (S5);
4. the flip.

**Scratch loss (MEASURED on 2026-11-25)**:
- Every scratchpad file last written before 2026-11-25 is gone. 125 files remain, all dated 2026-11-25. The directories survive.
- `john_w` lost every file, including the carrier appender `append_text.py`, the E-84 guard `replace_inplace.py` with its test, the S4 builder sources, `s4/receipt_cwo_fx3.py` and the E-84 CRLF evidence copy.
- `john_r/m8recon/cwo_post_fx3.json` (b9d6aa8ab21b, cited by receipts line 84) is gone. `john_p0`, `john_fx3` and `john_tk` are empty.
- Cause (INFERRED): an age-based clean-up of the temp folder. The scratchpad is documented as clearable.
- SP is untouched (MEASURED): CYCLE_STATE e9998ab23273, ledger 0d7ee455cdec, BRIEF_S4.template b38a29f4612c, build_s4_launch 168d0e972a0d, make_review_landing d73b780d3fe7 and append_s4_launch_row bbeeb270b869 all equal their recorded digests. HEAD is 563ce82d.
- Effect on evidence: scratch-only evidence cited before today (the E-84 CRLF copy and cwo_post_fx3.json) can no longer be re-opened. Its tier for re-check is now UNAVAILABLE. The recorded digests stay as REPORTED history.
- Carrier appends from now on go through the durable `campaign/_guarded_md_append.py`.
- Root cause (orchestrator's own): a prevention control (the E-84 guard) and the carrier appender lived only in non-durable scratch. The OWED promotion of replace_inplace.py was not done before the loss. The guard is rebuilt and installed into `campaign/` by receipt before any further in-place replace under SP. Ledger entry owed (E-85).

**OWED** (carried, plus new):
- NEW: E-85 (the scratch loss and its prevention).
- NEW: rebuild the post-FIXUP-3 CWO report as an installed file in SP (the round-4 input). The scratch rerun is lost.
- The builder [N]-mapping instruction; the E-81 carrier check; Q8 rewording drift; the 1Cor and Daniel E-65 equivalents; CTL-03.

**Next**: install the rebuilt in-place guard into campaign/ by receipt; install `cwo_john_post_fixup3_report.v1.json`; add round 4 to ROUND_INPUTS in `build_ctl_r2_launch.py` through the guard; build the CTL_E4 queue; then the E-62 launch. No lane in flight.

## 2026-11-25 guard rebuilt into campaign/; post-FIXUP-3 CWO report installed (cursor JOHN_CONTROLLING_R4; covers receipts lines 88-89)

- Line 88 (tool_fix_install): `campaign/_replace_inplace.py` b148e9a0dc38, new and create-only. It is a rebuild from the recorded E-84 contract; the lost original's bytes are UNAVAILABLE. Selftest ALL_PASS, 9 vectors, from the staging copy and from the installed location. A live --dry call: pin guard CLEAR, then refused on a wrong digest, with nothing written (MEASURED). Every in-place replace under SP goes through it from now on.
- Line 89 (cwo_coverage_report): `John/review/cwo_john_post_fixup3_report.v1.json` 7bc3b67f3999.
  - The sweep 9dc65f189010 was re-run on the installed rows c4a7e7dbb757 under the write guard. Counts equal line 84: 48 hits, 0 open defect.
  - 47 dispositions are carried by exact match to the installed reports. 1 is a hand reading (W4-012 CWO-JOHN-04, INFERRED). W4-013 CWO-JOHN-07 matches TF-7 v2 on (row, field, match).
  - Generator: scratch john_w/s4/gen_post_fx3_report.py.
  - A first scratch output (0ca537054070) carried a wrong "46 + 2" cross-check sentence. It was corrected before install, and the first output was moved aside unreceipted.
- Receipts are now 89 lines, sha 138e15c43cd52e843100d496ae67d961109d31a80b6561433d1742b0fdc06fcb.
- **Next**:
  1. Add round 4 to ROUND_INPUTS in `review/build_ctl_r2_launch.py` (now c9a53bb83aa9) through `campaign/_replace_inplace.py`: extract s4_receipt_extract.v1.json, fx fixup3, report cwo_john_post_fixup3_report.v1.json.
  2. Write the CTL_E4 queue items: S4-N01..N09 plus GATE-E4, with S4-N01 proposed for FIXUP-4 on W6-021 only.
  3. Run the dry run with --round 4, --review-execution john_fixup3_wave_review_s4_a1#e1, --review-name john_fixup3_wave_review_S4.json, --review-brief BRIEF_S4.md and --prior-rulings john_controlling_agent_rulings_r3_e1.v1.json.
  4. Then the E-62 launch.
- Still OWED: E-85 to the ledger. No lane in flight; primaries_may_launch is false.

## 2026-12-06 round-4 inputs; CTL_E4 built (cursor JOHN_CONTROLLING_R4; covers receipts line 90)

- **Second scratch loss (MEASURED)**: on 2026-12-06 the scratchpad held 0 files. Everything written on 2026-11-25 is gone, including the generator gen_post_fx3_report.py, the scratch sweep rerun and the staged guard source. SP equals its recorded digests: CYCLE_STATE 680044d27178, receipts 138e15c43cd5 (89 lines), ledger 0d7ee455cdec, `campaign/_replace_inplace.py` b148e9a0dc38. HEAD is 563ce82d. Every installed output survived; only scratch sources and evidence copies were lost. This confirms the E-85 lesson: anything needed again must be installed in SP by receipt in the same session.
- Line 90 (tool_fix_install): `review/build_ctl_r2_launch.py` c9a53bb83aa9 -> 2db89c560920 through `campaign/_replace_inplace.py`, pre copy `.pre_c9a53bb83aa9`. One counted replacement adds ROUND_INPUTS[4] (s4_receipt_extract, fixup3, cwo_john_post_fixup3_report).
  - The first guard call was refused because I typed a full digest from memory when only the 12-character prefix was recorded. The guard caught it. From now on the full digest is measured in the same command (`case` on the prefix).
- CTL_E4 was built with `--round 4`: execution john_controlling_rulings_r4_a1#e1; queue `john_controlling_agent_queue_e4.v1.json` 7a6fe9b685db, 10 items (S4-N01..N09 plus GATE-E4); brief CONTROLLING_BRIEF_E4.md 5576ad916f55; message a7a18b1f07de; 23 pins; brief_pin_check MATCH; launch_message_check MATCH.
  - Proposals: S4-N01 goes to FIXUP-4 on W6-021 device_notes only. N02-N09 are carried to fable_end_review; N02 and N03 carry an OW-18 over-claim note and an optional re-route. GATE-E4 adds an S5 delta check before the flip.
- **Owner direction 2026-12-06** (paraphrased, not verbatim): use token-efficient but capable subagents, as in the mesh. Applied as follows:
  - every judgment or writer lane stays on claude-opus-5-5 (OW-25, OW-13; Sonnet only for bounded mechanical work);
  - briefs are scoped to the rows in question;
  - call caps: CTL about 40, FIXUP-4 one row and about 15, S5 delta-only and about 40;
  - the lenses run as a mesh of at most 3 parallel lanes on scoped extracts.
- Risk: lane OUT directories and launch messages live in scratch, which has now been wiped twice. Each lane lands and installs on its completion notification, before anything else.

## 2026-12-06 OW-40 fix-up cap; CTL_E4 stopped; FIXUP-4 installed by the orchestrator (cursor JOHN_FX4_CONFIRM; covers receipts lines 91-93)

- **OW-40** (owner, 2026-12-06; ledger 4b977e680544, memory m8-fixup-cap-ow40). Owner words, verbatim: "Cap fix-up rounds at 2 (Recommended)", then "make those changes thawn continue."
  - At most 2 controlling-ruled fix-up rounds per book.
  - After the cap, tier and wording findings go to fable_end_review and do not block the flip.
  - After the cap, a factual byte error is fixed by the orchestrator, MEASURED, receipted, then confirmed by ONE blind lane.
  - Not adopted: reusable stage tools, a durable work folder, overlapping books.
- Line 91: CTL_E4 launch (2026-12-07T01:51:43Z). Line 92: CTL_E4 stopped by the orchestrator under OW-40 before any deliverable (LANDED_WITH_FORM_PROBLEMS: deliverable absent). Usage figures are UNAVAILABLE. No round-4 rulings exist.
- S4-N02..N09 route to fable_end_review (OW-40 rule 2).
- Line 93: **FIXUP-4** (OW-40 rule 3; rows fix recorded under tool_fix_install with record_subject rows_fix_ow40_rule3).
  - `John/fixup/draft_rows_fixup4_applied.jsonl` 06b273e91859 and manifest 8553f5cff2c3, from c4a7e7dbb757.
  - Change: W6-021 device_notes only. The text is now "which agree at the skeleton except at 12:44, where RP elides ἀλλ’ (rp:John.12.44) and SBLGNT prints ἀλλὰ (sbl:John.12.44) (MEASURED)". The Greek forms were sliced from the witness files. Field digest c0d1eeeb5e97 -> 6ca08b5aa833. Every other line is byte-identical (MEASURED).
  - Checks: suite GREEN (triage 50, 0 dead, Greek ok=1087 with 0 defects); tiling 879/879; ngram7 GREEN at gate 10; CWO 48 hits, equal to the post-FIXUP-3 report.
  - The first attempt was citation_sweep RED (quoted forms without rp:/sbl: refs). It was fixed before install and the bad output moved aside.
- Receipts are now 93 lines, sha 70e1805b7b401b554cb72427e1f64a36f3e3e1790dc12c720ac74819b58e1f8f.
- **Owner directions 2026-12-06**, all persistent in memory:
  - after every round, report done / to-do / next / percent / hours to whole-Bible completion;
  - often check that the work is on track and excellent for the project's goals;
  - token-efficient but capable subagents (the mesh);
  - good graph engineering;
  - subagents must do real, measured work, not rubber stamps;
  - this process must be persistent.
- **Next**: one blind confirming lane (FX4C).
  - It re-measures the 12:37/12:44 skeleton claim on the witness bytes, checks that only W6-021 device_notes changed (digest and diff), and must try to refute.
  - A verdict without its own measured bytes counts as thin work and is refused at landing.
  - Then the primaries_may_launch flip, the John close kit, the lenses (3 lanes, mesh) and the close.

## 2026-12-07 FX4C blind confirming lane launched; resume cursor updated (cursor JOHN_FX4_CONFIRM; covers receipts lines 94-95)

- Line 94: john_fixup4_confirm_a1#e1 launched 2026-12-07T02:02:32Z.
  - Brief `John/review/BRIEF_FX4C.md` 181b720dfef2 (11 pins, brief_pin_check MATCH); message 97706bd4d326 (launch_message_check MATCH); prelaunch gate PASS; E-81 MATCH (93/93). OUT is john_r/john_fx4c.
  - The lane is BLIND: no manifest, receipt, cycle state, ruling or orchestrator text.
  - It must answer Q1 (what changed), Q2 (every claim on the witness bytes, with skeleton strings), Q3 (tiers), Q4 (suite, citation_sweep and tiling before and after) and Q5 (refutation attempts). Budget is about 35 calls.
  - Landing refuses thin work: empty skeletons, claims_tested or tool_runs; or refuted with no major finding.
- Line 95: table entries through `campaign/_replace_inplace.py`.
  - `review/tools/make_review_landing.py` d73b780d3fe7 -> 4b4d0c0d5baa: FX4C lane, schema and the thin-work check.
  - `review/append_review_launch_row.py` ccbd6ac3d9fc -> 4a8ea056b9a0: the FX4C part.
- `M8_fable/RESUME_PROMPT_CURRENT.md` ab828f85ceb3 -> 5f9e7a1f5c4c, pre copy `.pre_ab828f85ceb3`, guarded protocol (expect-before, create-only pre copy, binary write, read-back). The cursor line now carries OW-40, the owner's reporting and quality orders, and the next steps.
- Receipts are now 95 lines, sha ec830d854b883d90a497c7b5e1f6f10d0346bc4c55243a4a7c63c2b4e930f0e1. One lane in flight.
- On landing, the orchestrator compares FX4C's skeletons and diff with its own measurements:
  - 12:37 equal;
  - 12:44 αλλ against αλλα only;
  - line 95 only, field device_notes only;
  - digests c0d1eeeb5e97 -> 6ca08b5aa833.

## 2026-12-07 FX4C landed (confirmed_with_notes); digest correction; primaries_may_launch FLIPPED (cursor JOHN_LENSES; covers receipts lines 96-99)

- Line 96: FX4C completion, problems [], thin-work check passed. 112426 tokens, 23 tool uses, 317150 ms.
  - Verdict confirmed_with_notes. Findings: 6 notes, 0 minor, 0 major.
  - Its measurements equal the orchestrator's: only row index 95 (W6-021) device_notes changed; 12:37 skeletons equal; 12:44 differs only by αλλ against αλλα; both forms are byte-exact slices; suite, citation_sweep and tiling GREEN on both files; Greek ok 1085 -> 1087.
  - The first landing row was rebuilt before append. Its summary wrongly said the lane "caught" the receipt digest; the lane was blind to receipts, and the orchestrator found the mismatch by comparing.
- Line 97: FX4C installed, `John/review/john_fixup4_confirm_FX4C.json` 2574e4105430.
- Line 98: **digest correction** of line 93, generated from the files.
  - The W6-021 device_notes after-field digest is **b0eba489a685**, not 6ca08b5aa833 (the superseded v1 output).
  - The two earlier CYCLE_STATE sections dated 2026-12-06 and 2026-12-07 that say 6ca08b5aa833 are WRONG on that value. Read b0eba489a685.
  - Ledger E-86.
- Line 99: **gate_flip primaries_may_launch false -> true** under OW-40 rule 3.
  - Rows of record: `John/fixup/draft_rows_fixup4_applied.jsonl` 06b273e91859.
  - Cosmetic: the basis lists line 97 twice.
  - Carried to fable_end_review: S4-N02..N09; FX4C N1-N6 (N4: observed_substrate_signals omits the 12:44 difference); greek_lib is unpinned.
- Ledger 4b977e680544 -> 2033a9f2eb90 with E-85 (scratch-only controls; two wipes) and E-86 (hand-typed digest).
- Receipts are now 99 lines, sha c2c27b95f80b953d7b1d3a2e29832d8fb8ff39f1a2a9390b5ee75b7ef28b6bf9. No lane in flight.
- **Next: the John close kit.** Port it from 1Cor/close by counted replacements: close_lanes, params, spec, evidence generator, landed-outputs manifest. Then the lenses: two blind lanes plus ORIGINAL_LANGUAGE_OR_VERSIONAL, a 3-lane mesh with scoped extracts and measured-work landing checks, on draft_rows_fixup4_applied.jsonl. Then the close gate, the README refresh and push/PR (standing order), and the book-close status report.

## 2026-12-07 John lens round kit installed (cursor JOHN_LENSES wave 1 of 16; covers receipts line 100)

- Line 100: tool_fix_install `primary_round_kit`, generated from the files (E-86).
  - Created: `John/review_clusters.json`, `John/review/primaries/extracts/extract_c01..c16.json`, `John/review/PRIMARY_BRIEF.template.md`, `John/review/build_primary_launch.py`, and `John/review/tools/{gen_primary_round,make_primary_landing,test_primary_landing}.py`.
  - Edited in place: gen_primary_round.py; its --check now reads the book layout.
  - Edited in place: append_review_launch_row.py.
    - 48 lanes P_<LF|CR|OL>_<c01..c16>.
    - The brief field keeps its subfolder.
- Design:
  - Lenses: John strategy section 11, lens count 3. LF and CR are the two blind lanes on the spine and rows; CR reads in reverse book order. OL is the decorrelated lane. All three run on every cluster. The LF/CR mapping is INFERRED by the orchestrator.
  - Clusters: 16 clusters of 4-12 rows, splitting no writer part and no parent.
  - Questions: the strategy section 7 scrutiny targets that overlap each cluster. No John ruling sends questions to the primaries.
  - Scoped extracts (token economy): each lane reads one byte-copy extract of 74-127 KB instead of whole files. The extract adds no judgment, and every byte test still runs against the witness files.
  - Thin work refused at landing:
    - every item needs one check per lens step, each with a verse and a fact;
    - a support must name a verse;
    - tool_runs must include the suite and one more run;
    - the Greek is re-collated, and a false collation self-report is refused.
  - Fixture test: 7 vectors ALL_PASS. Regeneration: 17 files byte-identical.
- Landed finals are copied create-only to `John/review/primaries/finals/` by the landing tool (E-85).
- Run:
  - one cluster per wave (LF, CR and OL in parallel; at most 3 in flight), c01..c16;
  - land each lane with make_primary_landing.py, then append_review_landing_row.py;
  - after the last wave, triage the challenges under OW-40. A factual byte error gets an orchestrator fix plus one blind confirming lane; tier and wording findings go to fable_end_review. Then the close kit.
- Measured forecast basis: 1Cor's 23 primary lanes took 4.14 lane-h (737 tool uses). John has 48 lanes on scoped extracts. The estimate is 8-11 lane-h and 16 waves (INFERRED).

## 2026-12-07 Lens wave 1 launched (c01: LF, CR, OL); recorder path fix (cursor JOHN_LENSES wave 1 in flight; covers receipts lines 101-104)

- Lines 101-103 record the launches of P_LF_c01, P_CR_c01 and P_OL_c01 at 2026-12-07T13:31:49Z. Their OUT folders are scratchpad/john_prim/<L>_c01. Each brief and message passed the gate: brief_pin_check MATCH and launch_message_check MATCH, run as the last command.
- Line 104 records a tool_fix_install: the launch recorder now roots P_ lanes at the scratchpad root, where the builder writes them.
  - Its first run refused all three rows with FileNotFoundError and appended nothing.
  - **Near-miss:** for about 3 minutes the lane cap could not see the three lanes. No launch happened in that window.
  - The ledger entry is owed between waves, because the lanes pin the ledger.
- Three lanes are in flight. Nothing else may be written to the ledger or to any input of a wave-1 brief until they land.
- Next:
  - land each lane: make_primary_landing.py, then append_review_landing_row.py;
  - write the ledger entry for the recorder near-miss;
  - build wave 2 (c02).

## 2026-12-07 Lens wave 1 landed (c01); landing thin check recalibrated; ledger E-87, E-88 (cursor JOHN_LENSES wave 2; covers receipts lines 105-108)

- Line 105: P_CR_c01 completion. 5 supports and 4 challenges (2 medium, 2 low). Greek 103/103 phrases found. The 3 thin-work problems on the line are tool false positives.
- Line 106: tool_fix_install. The thin check was recalibrated: a verse-less substantive check is counted, not failed. A must-pass fixture vector was added; the test now runs 8 vectors, ALL_PASS. CR_c01 was re-checked on its durable copy with 0 problems.
- Line 107: P_LF_c01 completion. 4 supports and 5 challenges (2 medium, 3 low). Greek 108/108. Thin 0.
- Line 108: P_OL_c01 completion. 7 supports and 2 challenges (2 low). Greek 80/80. Thin 0.
- The blind lanes converge on W1-005: the 1:24 RP/SBLGNT article difference is undisclosed while the rival's rejection leans on it (C4). All three lanes found it. CR and LF also found W1-004 (a rival rejected on a divided word at 1:16) and W1-003 (the 1:15 speaker wording); all three found W1-009 (the 1:51 SBLGNT reading unnamed).
  - LF alone: W1-007, a C-graded seam held at medium confidence.
  - No high challenge, and none is a factual byte error. Under OW-40 they are candidates for fable_end_review, decided at the round's triage.
- Measured wave cost: 3 lanes, 738,142 notification tokens, 109 tool uses, 0.51 lane-h. Wall-clock about 11 minutes.
- Ledger 2033a9f2eb90 → (this append) with E-87 (the recorder path near-miss) and E-88 (thin check calibrated on synthetic fixtures only).
- Next: wave 2 (c02).

## 2026-12-07 Lens wave 2 landed (c02), wave 3 launching (cursor JOHN_LENSES wave 3; covers receipts lines 109-114)

- Lines 109-111: launches of P_LF_c02, P_CR_c02 and P_OL_c02 at 2026-12-07T13:43:35Z. They were appended at once after the Agent calls (E-87 prevention).
- Line 112: P_OL_c02 completion. 5 supports, 6 challenges (1 medium, 5 low). Greek 95/95.
- Line 113: P_CR_c02 completion. 6 supports, 5 challenges (1 medium, 4 low). Greek 110/110.
  - Self-disclosed deviation: CR ran normalize_greek_in_json.py once in dry-run mode on a copy in its OUT.
  - The orchestrator measured the effect: the rows file is still 06b273e91859, and no file under John/ outside review/ is newer than the wave-2 brief.
- Line 114: P_LF_c02 completion. 6 supports, 5 challenges (3 medium, 2 low). Greek 76/76. Thin 0 on every lane.
- **Triage candidate (OW-40), on which all three blind lanes converge:** W2-008, and with it W2-007.
  - The rows give a person shift at 3:16 as the licence for the 3:15/3:16 grade-C break.
  - By the lanes' RP pronoun census, the first-person forms end at 3:12, and 3:13-3:15 already speak of the Son of Man in the third person.
  - All three lanes record that 'person shift' in the disposition might also be read as the change of title and subject at 3:16.
  - Target 2:23-3:36: all three lanes answer follows_disposition false on the literal reading.
  - Decided at the round triage: either a factual-byte fix by the orchestrator with one blind confirm, or fable_end_review as a reading question.
- Other convergences:
  - W2-004: 'temple authorities' against οἱ Ἰουδαῖοι at 2:18 and 2:20 (LF and CR).
  - W2-010: a C close held at medium (LF and CR).
  - W2-005: tiers (LF and OL).
- Wave 2 measured: 722,415 notification tokens, 95 tool uses, 0.52 lane-h.

## 2026-12-07 Lens wave 3 landed (c03) after a rate-limit interruption; template usage hint (cursor JOHN_LENSES wave 4; covers receipts lines 115-121)

- Lines 115-117 record the launches of LF, CR and OL on c03 at 2026-12-07T13:55:30Z.
- All three lanes stopped on an HTTP 429 (the 5-hour usage limit) after verifying their pins. Each was resumed in the same execution (#e1) by SendMessage once the limit reset, with pins unchanged. No new execution or launch row was made.
- Lines 118-120 record the completions:
  - P_OL_c03: 4 supports, 4 low challenges, Greek 78/78.
  - P_CR_c03: 5 supports, 3 low challenges, Greek 105/105.
  - P_LF_c03: 4 supports, 4 low challenges, Greek 49/49.
  - Usage on these rows is the resumed segment only; the first segment's usage is UNAVAILABLE.
- Line 121 records a tool_fix_install: the template now carries the writer-part validator's exact invocation. Five lanes had spent 1-3 calls each finding `--book-index`. It is a usage hint only: no lens, checklist or contract changed. It applies from wave 4 on.
- **A strategy-level triage question raised by CR_c03, OL_c03 and LF_c03:** C4 is verse-level, while section 8 item 5 is word-level. They also disagree on whether C4 reaches a quotation of the neighbouring verse beyond the row. This decides several low challenges in c01-c03 and will recur. It goes to the round triage as ONE question.
- Convergences: W2-018, the merge rival 4:43-4:54 left unargued (LF and CR), and W2-017's rival rejection (LF and CR).

## 2026-12-07 Lens wave 4 landed (c04, John 5); skeleton collation tier (cursor JOHN_LENSES wave 5; covers receipts lines 122-128)

- Lines 122-124 record the launches of LF, CR and OL on c04 at 2026-12-07T18:06:51Z. They were appended right after the Agent calls returned (the E-87 prevention held).
- Lines 125-127 record the completions:
  - P_LF_c04: 2 supports, 5 challenges (1 medium, 4 low). Greek 43/43. 0 of 42 checks thin.
  - P_OL_c04: 3 supports, 4 challenges (2 medium, 2 low). Greek 74/74. 0 of 35 checks thin.
  - P_CR_c04: 1 support, 6 challenges (1 medium, 5 low). 0 of 42 checks thin. The landing raised 4 problems: 3 "Greek phrase not in RP or SBLGNT" and the resulting false self-report.
- Line 128 records a tool_fix_install that amends line 127. The 3 strings were accent-stripped skeleton tokens inside an evidence string the lane labelled "skeleton diff 5:3", and each equals an RP 5:3 token's skeleton (MEASURED). The checker now has a skeleton tier: a whole-word match in a witness skeleton, recorded as a warning, and never a fallback for accented text. The fixture gained a must-fail fabricated_skeleton vector; 9 vectors ALL_PASS. The CR_c04 recheck on its durable copy shows 0 problems and Greek 103 raw + 3 skeleton / 106. This is the second instance of the E-88 class (a checker calibrated on synthetic fixtures). It is recorded here and goes to the ledger at the next no-lanes-in-flight ledger batch.
- **Converging medium (all three lanes, blind):** the 5:38/5:39 seam at W3-006 and W3-007. RP 5:39 calls the scriptures witnesses with the martyr- stem used in 5:31-5:37 (MEASURED by OL, CR and LF), so the rationale "the witness chain ends at 5:38" is contradicted by the bytes. Rival seams were raised at 5:40/5:41 (OL) and for one block 5:30-5:47 (CR). The fix is the rationale wording plus the recorded rival; no lane rules on the cut. Goes to the round triage.
- **Converging, balanced:** the 5:29/5:30 seam (W3-005/W3-006). LF asks for grade C with the rival recorded; OL and CR record it as unresolved. CR adds a tier point: a function claim is tagged EXTRACTED and should be INFERRED.
- **Converging low (all three):** W3-001. SBLGNT 5:3 also lacks the adjective πολὺ, which the row's disclosure leaves out, and the "dual form" label conflicts with strategy §3 and §8 item 2. CR alone: W3-002's "speaker change from the healed man" is wrong on the bytes (the last speech is Jesus' at 5:8).
- **New book-wide question (CR):** the label "John the Baptist" occurs 0 times in the three staged witnesses (MEASURED). It is used by the strategy and by four W1 rows. It goes to the round triage as ONE book-wide question.
- No high finding in c01-c04.

## 2026-12-07 Lens wave 5 landed (c05, John 6) after a rate-limit interruption (cursor JOHN_LENSES wave 6; covers receipts lines 129-134)

- Lines 129-131 record the launches of LF, CR and OL on c05 at 2026-12-07T18:22:18Z, appended right after the Agent calls returned.
- LF finished before the limit. OL and CR stopped on an HTTP 429 (the 5-hour limit). Each was resumed in the same execution (#e1) by SendMessage after the reset, with pins unchanged. No new execution and no new launch row was made.
- Lines 132-134 record the completions:
  - P_LF_c05: 2 supports, 7 challenges (2 medium, 5 low). Greek 80/80. 0 of 54 checks thin.
  - P_OL_c05: 4 supports, 5 challenges (1 medium, 4 low). Greek 106/106. 0 of 45 checks thin.
  - P_CR_c05: 3 supports, 6 challenges (3 medium, 3 low). Greek 74/74. 0 of 54 checks thin.
  - The OL and CR usage covers only the resumed segment; the first segment's usage is UNAVAILABLE.
- **Process notes (recorded, not stop conditions):**
  - LF self-disclosed that items.jsonl and cursor.json were written in one pass after all rows were judged, not row by row. This deviates from the continuation contract; the deliverable is unaffected.
  - OL anomaly: the 429 notice showed the lane about to run its tools, yet on resume the lane found its cursor DONE and the deliverable already written at the digest it had recorded. The landing verified the deliverable in full. The likely cause is that the stop notice lagged the lane's last completed turns (INFERRED).
- **Converging (all three lanes, blind):**
  - W3-014: the 6:52 "Judean authorities" referent. A skeleton sweep of 6:1-6:71 finds no ruler, Pharisee, chief-priest or scribe stem (MEASURED by LF, OL and CR). The interlocutors are the crowd in the Capernaum synagogue. This joins CR_c04's W3-003 "authorities" note into ONE book-wide triage question on the referent rule (strategy §8 item 7).
  - W3-013: the claim that 6:51 "ends on" the flesh phrase is false on the bytes. Both Greek witnesses end the verse on "the life of the world"; only WEB ends "is my flesh" (MEASURED). This is a factual byte error in a rationale. Also, W3-013's rival text says the 6:51/6:52 decision is left open, but the row decides it.
- **Converging (two lanes):**
  - W3-008: SBLGNT's signed addition at 6:15 is not disclosed (LF low, OL medium).
  - W3-011: the 6:35 ego eimi is given a seam role and its function claim is tagged EXTRACTED (LF low, CR medium).
  - Seam-grade versus row-grade mismatch on W3-009, W3-012 and W3-016 (LF and CR). This joins the c01-c04 grade-scope pattern.
- **A disposition-reading question for the round triage:** "6:35 and 6:41 ... texture, not seams" can be read two ways. LF and OL read it as "no ego-eimi-driven seam" and find the rows follow the disposition. CR finds W3-011 departs from it.
- No high finding in c01-c05.

## 2026-12-07 Lens wave 6 landed (c06, John 7:1-52) (cursor JOHN_LENSES wave 7; covers receipts lines 135-140)

- Lines 135-137 record the launches of LF, CR and OL on c06 at 2026-12-07T23:04:32Z, appended right after the Agent calls returned.
- Lines 138-140 record the completions:
  - P_LF_c06: 7 supports, 2 low challenges. Greek 53/53. 1 of 54 checks thin: "Inside P16; no straddle.", a true and specific answer to a yes/no step, read by the orchestrator. The median check length is 216 characters, so this is not a stamp pattern.
  - P_CR_c06: 5 supports, 4 low challenges. Greek 116/116. 0 of 54 checks thin.
  - P_OL_c06: 8 supports, 1 low challenge. Greek 110/110. 0 of 45 checks thin.
  - No interruption in this wave.
- c06 is the cleanest cluster so far: 20 supports, 7 lows, no medium. The supports carry verse-level byte evidence (pilcrows checked both ways against pmarks, and the C4 skeleton test on 10 difference verses), so this is not a rubber stamp.
- **Converging (two lanes):** W4-009's "tense difference" at 7:52 carries no tier. No morphology layer is staged, so it should be INFERRED (CR and OL). This joins the book-wide pattern of untiered morphology labels.
- **Single-lane lows:**
  - W4-001: the 7:9 "speech-closing participle" is not in the inventory (LF), and "sibling dialogue" should use the text's own word, brothers (CR).
  - W4-002: "silenced" at 7:13 overstates RP's "openly" (CR).
  - W4-008: the "council" setting is not named in 7:45-49 (CR), and its confidence is medium where the sibling row grades the seam medium_low (LF).
- **Toolkit question for the round triage (CR):** the device inventory shows no citation-family hit at 7:38 or 7:42, though both verses carry a scripture formula in RP. No c06 row rests on either formula. Check spine coverage across the whole book.
- **Fable queue note (CR):** the 7:53 departure clause could also close the 7:45-52 gathering. This sits at the contested PA edge, which is already queued for Fable; no action in this round.
- No high finding in c01-c06.

## 2026-12-07 Lens wave 7 landed (c07, John 7:53-8:59) (cursor JOHN_LENSES wave 8; covers receipts lines 141-146)

- Lines 141-143 record the launches of LF, CR and OL on c07 at 2026-12-07T23:15:57Z, appended right after the Agent calls returned.
- Lines 144-146 record the completions:
  - P_OL_c07: 6 supports, 4 low challenges. Greek 115/115. 0 of 50 checks thin.
  - P_LF_c07: 8 supports, 2 challenges (1 medium, 1 low). Greek 104/104. 1 of 60 checks thin.
  - P_CR_c07: 2 supports, 8 low challenges. Greek 85/85. 0 of 60 checks thin. CR self-disclosed that extract lines 572-1989 were read by script and summarised rather than read whole into context. This departs from "READ whole"; the lane's byte checks covered the full file through its scripts.
  - No interruption in this wave.
- **Medium (LF):** W4-017's 8:38/8:39 onset is a bare reply clause. Clauses of the same kind are kept inside rows at 8:33, 8:41 and 8:42, and the merge rival is rejected on length only, so the seam should be grade C and confidence medium_low.
- **Converging (LF and OL):** the 8:48-8:59 merge rival for W4-018/W4-019. 8:52 repeats the 8:48 charge and quotes back the 8:51 promise, and W4-019 does not record the merge as a rival.
- **Converging (OL and CR):** the 8:38 "my father / your father" contrast exists only in RP; SBLGNT has no possessive after either father noun. W4-016 discloses only one of the two differences, and W4-017 builds on the contrast.
- **A new byte-checkable defect class (CR):** false "(named in this row's prose)" labels on evidence refs. There are 3 in W4-013 (including 8:17, the citation-formula verse), 3 in W4-017 and 1 in W4-018. W4-019 also tags "Abraham's day is named at 8:56" EXTRACTED, but RP 8:56 says "my day". This is deterministic: the round triage should run one scripted book-wide sweep of the "named in this row's prose" labels against each row's prose, rather than leave it to lanes.
- **Cross-cluster note for the triage, kept out of the c08 briefs to keep them blind (OL):** the RP-only tail of 8:59 ends with a verb that 9:1 picks up again as a participle. The seam stands either way.
- **Repeated across clusters:** the 7:53 departure clause can be read as closing 7:45-52 (CR_c06, LF_c07, CR_c07). It is already a Fable-queue strategy question at the PA edge.
- No high finding in c01-c07.

## 2026-12-07 Lens wave 8 landed (c08, John 9-10); halfway point of the primary round (cursor JOHN_LENSES wave 9; covers receipts lines 147-152)

- Lines 147-149 record the launches of LF, CR and OL on c08 at 2026-12-07T23:28:22Z, appended right after the Agent calls returned.
- Lines 150-152 record the completions:
  - P_OL_c08: 7 supports, 5 challenges (2 medium, 3 low). Greek 56/56. 0 of 60 checks thin.
  - P_LF_c08: 9 supports, 3 challenges (1 medium, 2 low). Greek 73/73. 6 of 72 checks thin. The orchestrator read all 6: each is step 4 ("parents and endings") answered "The row lies inside P21/P22" for a row wholly inside one parent. That is the complete true answer, not a stamp, so the checker is not changed.
  - P_CR_c08: 7 supports, 5 challenges (1 medium, 4 low). Greek 89/89. 0 of 72 checks thin.
  - No interruption in this wave.
- **Converging medium (OL and CR, blind):** W5-006's rationale says the 9:38/9:39 edge "has the same speaker on both sides". This is false on the bytes: the man speaks at 9:38, and at 9:39 a new speech margin introduces Jesus. It is a factual byte error in a rationale.
- **Converging (two lanes):** the claim at W5-010 that the 10:22 feast is "the subject of its verb" is tagged EXTRACTED and should be INFERRED, because no morphology layer is staged (LF, OL and CR). On W5-007, the grade C at 9:41/10:1 is tagged EXTRACTED, but no strategy file grades that seam (LF medium, MEASURED by regex; CR notes the same).
- **OL medium:** W5-004 leaves the RP/SBLGNT differences at 9:21-9:23 undisclosed. The 9:22 verb-form difference carries no SBLGNT sign, so a sign-keyed check misses it. That raises a policy question for the triage: does C4 require naming form-only differences?
- **CR lows:** W5-004 and W5-011 do not describe the referent of the group label inside their own span (§8 item 7, the same book-wide referent question as c04 and c05). W5-005's observed signals leave out the 9:29-9:32 differences.
- **Primary round at its halfway point:** 8 of 16 clusters landed (24 lanes). There is no high finding. The medium findings cluster in four classes:
  - factual byte errors in rationales (5:38, 6:51, 9:38/39, the "named in prose" labels);
  - tier tags (EXTRACTED for an INFERRED reading);
  - undisclosed C4 differences;
  - the referent rule.
  All four can be fixed with wording; none so far moves a seam. The triage plan is unchanged.

## 2026-12-07 Lens wave 9 landed (c09, John 11:1-54) after a session interruption (cursor JOHN_LENSES wave 10; covers receipts lines 153-158)

- Lines 153-155 record the launches of LF, CR and OL on c09 at 2026-12-07T23:40:34Z, appended right after the Agent calls returned.
- The coordinating Claude Code session ended while all three lanes were running. The new session found each OUT holding only work\ (no deliverable, no cursor). All three were resumed in the same execution (#e1) by SendMessage, with pins and brief unchanged. No new execution and no new launch row was made. LF and CR report that their context was intact. LF and OL saved their items in one pass after the resume, not row by row; this was self-disclosed.
- Lines 156-158 record the completions:
  - P_LF_c09: 7 supports, 4 challenges (2 medium, 2 low). Greek 19/19. 5 of 66 checks thin. The orchestrator read them: they are step-4 "Inside P23/P24; no straddle" answers and seam checks written in "16/17" form. The median check is 136 characters, so this is not a stamp pattern.
  - P_OL_c09: 6 supports, 5 challenges (2 medium, 3 low). Greek 97/97. 0 of 55 thin.
  - P_CR_c09: 6 supports, 5 low challenges. Greek 89/89. 0 of 66 thin.
  - Usage on all three rows covers the resumed segment only; the first segment is UNAVAILABLE.
- **Converging medium (LF and OL, blind):** W6-004's device_notes says the RP quote at 11:17 stops before the word-order site. It actually runs through the transposed pair (MEASURED by skeleton test). The SBLGNT reading is disclosed, so C4 is met, but the description is a factual byte error.
- **Converging (all three):** W6-010 leaves 11:47 out of its RP/SBLGNT difference and sign list. W6-011 does not disclose the 11:54 verb difference (RP one stay verb, SBLGNT a signed other); this is C4.
- **Single-lane mediums:**
  - W6-001: the 11:6 delay particle is taken up by the 11:7 sequence adverb, so 11:6 does not close on its own (OL). Confidence should move from high to medium; the link itself is INFERRED, though both words are MEASURED in both witnesses.
  - W6-006: the 11:32/11:33 far seam is a focus turn with the same place, time and participants, so it should be grade C and confidence medium_low (LF).
- **False rival claims (CR, low; the same class as c07's false "named in prose" labels):**
  - W6-005: "the speakers never change", though the speaker changes at 11:23 and 11:25.
  - W6-003: "11:16 has no onset of its own", though 11:16 opens with a change of speaker to Thomas.
  - W6-003 (LF): the claim that 11:11 opens on a sequence formula is wrong; the inventory hit there is internal.
- No high finding in c01-c09. 9 of 16 clusters are landed.

## 2026-12-08 Lens wave 10 landed (c10, John 11:55-12:50) (cursor JOHN_LENSES wave 11; covers receipts lines 159-164)

- Lines 159-161 record the launches of LF, CR and OL on c10 at 2026-12-08T00:04:58Z, appended right after the Agent calls returned.
- Lines 162-164 record the completions:
  - P_OL_c10: 8 supports, 3 challenges (1 medium, 2 low). Greek 81/81. 0 of 55 checks thin. Self-disclosed: one read-only `python -c` one-liner.
  - P_LF_c10: 5 supports, 6 challenges (1 medium, 5 low). Greek 89/89. 2 of 66 checks thin.
  - P_CR_c10: 4 supports, 7 challenges (1 medium, 6 low). Greek 167/167. 0 of 66 checks thin.
  - No interruption in this wave.
- **Converging medium (OL and CR, blind):** W6-019's device_notes says, tagged MEASURED, that the 12:30 and 12:33 quoted runs "sit before the variant sites". This is false for 12:30, where the SBLGNT signed span lies inside the quoted run. At 12:33 there is no sign, only a verb-form difference. This is a factual byte error, the same class as W6-004 at 11:17.
- **Converging (LF, CR and OL):** W6-018's rival says "Jesus speaks throughout 12:23-33", but the heavenly voice speaks at 12:28 and the crowd at 12:29. This is a false rival claim, the same class as c09.
- **Converging (LF and CR):**
  - W6-016 is typed narrator_comment, but 12:19 is direct speech, against the §6 definition.
  - W6-017's rejection of its rival leans on the referent of the pronoun at 12:23, which the text leaves open.
  - W6-012 (LF and OL): to_pascha is labelled FESTIVAL, but the inventory files it under festival_control.
- **LF medium:** W6-020's 12:33/12:34 seam falls inside one continuing crowd exchange, with no rival recorded, so confidence should be medium_low. LF also notes that W6-019 lacks the same rival.
- **CR lows:**
  - W6-022 C4 gap at 12:44: RP elides the conjunction where SBLGNT prints it in full.
  - W6-021 mislabels the 12:39 narrator clause as the citation.
  - W6-014 and W6-015 rivals are stated without their strongest evidence (the 12:9 echo of 12:1, and the 12:16 uptake of 12:14).
- **Book-wide convention question (LF):** is an RP pilcrow read from pmarks MEASURED or EXTRACTED? This goes to the round triage with the other tier questions.
- No high finding in c01-c10. 10 of 16 clusters are landed.

## 2026-12-08 Lens wave 11 landed (c11, John 13:1-14:31) (cursor JOHN_LENSES wave 12; covers receipts lines 165-170)

- Lines 165-167 record the launches of LF, CR and OL on c11 at 2026-12-08T00:16:24Z, appended right after the Agent calls returned.
- Lines 168-170 record the completions:
  - P_OL_c11: 8 supports, 4 challenges (1 medium, 3 low). Greek 151/151. 0 of 60 checks thin.
  - P_LF_c11: 7 supports, 5 challenges (3 medium, 2 low). Greek 90/90. 7 of 72 checks thin; all 7 are step-4 "Inside P30/P31; no straddle." answers, read by the orchestrator, and are not stamps.
  - P_CR_c11: 8 supports, 4 low challenges. Greek 96/96. 0 of 72 checks thin.
  - No interruption in this wave.
- **Converging (all three, blind):** W7-009's SBLGNT sign list leaves out 14:14 (MEASURED), and the closing quote crosses both signs there (OL medium; LF and CR low). W7-012 lists only 14:28, while pmarks holds 14:26, 14:28 and 14:31 (OL, LF and CR).
- **Converging (LF and CR): a strategy conflict at 14:24/14:25 (W7-011/W7-012).** §2 lists the 14:25 formula "these things I have spoken to you" as SPEECH_CLOSING that "closes a speech row", and the TOOLKIT spine rule puts a closing formula with the unit before it. The rows instead open W7-012 on it, reading the 14:26 particle as binding forward (§7: Paraclete sayings stay row-internal). LF grades the seam C and moves W7-011 to medium_low; CR asks the row to name its departure from §2. The strategy does not say which rule wins. This goes to the round triage as ONE strategy question (§2 against §7).
- **LF mediums:** W7-007 (14:1) and W7-010 (14:15) each state a grade-C onset while keeping confidence at medium, while the neighbouring rows grade the same seams medium_low. This joins the book-wide pattern where row confidence does not match the seam grade.
- **Other lows:**
  - W7-001's "public speech" quietly settles the 12:44-50 setting question that is routed to Fable (CR).
  - W7-010's "advocate" gloss is not neutral; the text has παράκλητον and WEB "Counselor" (CR).
  - W7-001's "rests on no word where the witnesses part" is false for the 13:1 hour-clause verb (OL).
  - W7-007's 14:4 close rests on an undisclosed RP/SBLGNT difference (OL).
- **Process pattern for the playbook (not a stop):** a fourth lane (OL_c11) wrote items.jsonl and cursor.json in one build run instead of row by row. The earlier ones are LF_c05, LF_c09 and OL_c09. The continuation contract's per-unit save is not being followed literally. No loss has resulted so far, because the resumed lanes kept their context. For the triage or playbook: consider having the brief name the per-row save as a checklist step.
- No high finding in c01-c11. 11 of 16 clusters are landed.

## 2026-12-08 Lens wave 12 landed (c12, John 15-16) (cursor JOHN_LENSES wave 13; covers receipts lines 171-176)

- Lines 171-173 record the launches of LF, CR and OL on c12 at 2026-12-08T00:29:38Z, appended right after the Agent calls returned.
- Lines 174-176 record the completions:
  - P_CR_c12: 4 supports, 6 challenges (1 medium, 5 low). Greek 69/69. 0 of 60 checks thin. Self-disclosed: items.jsonl was written in one generator pass (the fifth such lane).
  - P_OL_c12: 5 supports, 5 low challenges. Greek 135/135. 0 of 50 checks thin.
  - P_LF_c12: 3 supports, 7 challenges (1 medium, 6 low). Greek 108/108. 0 of 60 checks thin.
  - No interruption in this wave.
- **Converging (all three, blind):**
  - The SBLGNT sign lists of W7-013, W7-015, W7-021 and W7-022 each leave out one pmarks sign site: 15:10, 15:18, 16:27 and 16:32 (MEASURED).
  - OL's hypothesis (INFERRED): the writers built the sign lists from rp_sbl_differences, not from sbl_variant_sites. 16:32 breaks that pattern.
  - LF adds that mark_symmetry is GREEN while the lists are incomplete, so the suite does not test sign-list completeness.
  - This is deterministic, so the round triage should run ONE scripted book-wide comparison of every row's stated sign list against pmarks sbl_variant_sites. The same class appeared in c08, c09 and c11.
- **Converging (all three): W7-017.** The row sets the 16:5 onset against "the formula that closed 16:4", but that formula OPENS 16:4. What 16:5 answers is 16:4b, so the near side of the seam is misdescribed (CR medium; OL and LF low). This is a factual byte error in a rationale.
- **Medium (LF):** W7-022's 16:28/16:29 seam is B-type. 16:29-30 picks up the wording of 16:25-28, and the 16:25-33 rival is not recorded, so confidence should move from high to medium.
- **Lows:**
  - W7-018 says the refrain "returns at 16:15", but it stands at 16:13, 16:14 and 16:15 (LF).
  - W7-020's onset does not weigh 16:19's word-for-word repeat of 16:16 (LF).
  - W7-021 does not weigh the pickup of 16:23-24 at 16:26 (LF).
  - W7-019 discloses only one of the two signs at 16:16, and RP's closing clause is absent in SBLGNT, which moves the antecedent of the 16:17 quote (CR).
- **Tool question for the triage (CR and LF, independently):** the refs_mirror suite member reads "verse 15:26" in W7-015 as John.15.15. It is a parse artifact under a GREEN member. Check the refs_mirror regex.
- **Strategy reading (CR and LF):** "Paraclete sayings are row-internal" can mean either "never split across rows" (the cluster complies) or "never opens a row" (then W7-016's 15:26 onset would not comply). This joins the §2 against §7 question from c11 as ONE strategy ruling for the triage.
- No high finding in c01-c12. 12 of 16 clusters are landed.

## 2026-12-08 Lens wave 13 landed (c13, John 17) (cursor JOHN_LENSES wave 14; covers receipts lines 177-182)

- Lines 177-179 record the launches of LF, CR and OL on c13 at 2026-12-08T00:43:14Z, appended right after the Agent calls returned.
- Lines 180-182 record the completions:
  - P_OL_c13: 1 support, 3 challenges (1 medium, 2 low). Greek 45/45.
  - P_CR_c13: 2 supports, 2 challenges (1 medium, 1 low). Greek 54/54.
  - P_LF_c13: 0 supports, 4 challenges (1 medium, 3 low). Greek 39/39. 0 of 24 checks thin.
  - No interruption in this wave.
- **Converging medium (all three, blind): W7-025's onset at 17:20.** The chapter-17 disposition licenses a row start only where an address or vocative restarts. 17:20 has none; the vocative is MEASURED only at 17:1, 5, 11, 21, 24 and 25 (CR). W7-024 rejects a 17:9 onset on exactly that ground, although 17:9 carries the same "I ask" verb, which occurs in chapter 17 only at 17:9, 17:15 and 17:20 (LF, MEASURED). The two rows therefore apply different tests. Repair options for the triage: (a) cite the 17:21 vocative as standing inside the sentence 17:20 opens (INFERRED from RP punctuation; no morphology layer), or (b) grade the seam C, record the rival 17:11-17:23 and lower confidence to medium_low. This joins the chapter-17 disposition as ONE strategy ruling: does a renewed "I ask" count as an address restart? If yes, 17:9 becomes licensed too.
- **Lows:**
  - W7-023 calls 17:10 the end of the report on the disciples; in RP punctuation 17:9-10 is one sentence that announces the 17:11 intercession (LF).
  - W7-024 says 17:19 ends with "I sanctify myself"; in RP those words are mid-verse and the verse ends with "in truth" (LF, MEASURED). Factual byte error in a rationale.
  - W7-026: the 17:24 inventory hit is labelled "the inverted self-identification", but the inventory files it under ego_eimi_control and the words form a place clause (LF). The verse-initial vocative at 17:25 is not weighed as a rival onset (LF and CR).
- No high finding in c01-c13, and no finding yet moves a seam on the evidence alone. 13 of 16 clusters are landed.

## 2026-12-08 Lens wave 14 landed (c14, John 18:1-19:16) (cursor JOHN_LENSES wave 15; covers receipts lines 183-188)

- Lines 183-185 record the launches of LF, CR and OL on c14 at 2026-12-08T00:53:02Z, appended right after the Agent calls returned.
- Lines 186-188 record the completions:
  - P_CR_c14: 5 supports, 6 challenges (3 medium, 3 low). Greek 132/132. 2 of 66 checks thin; both are the step-4 "silent adoption" check answered "No adoption found." This is a true negative given without evidence; it goes to the playbook as a brief-wording note, not a stop.
  - P_LF_c14: 6 supports, 5 challenges (1 medium, 4 low). Greek 75/75. 6 of 66 checks thin; all are step-4 "Inside P34/P35; no straddle." answers, read by the orchestrator, and are not stamps.
  - P_OL_c14: 8 supports, 3 challenges (1 medium, 2 low). Greek 149/149. 1 of 55 checks thin.
  - No interruption in this wave.
- **Converging (all three, blind): W8-011.** The row says, tagged EXTRACTED, that the 19:16 mid-verse RP pilcrow falls "before the soldiers take him". The verb in 19:16b has no expressed subject. The nearest named group is the chief priests at 19:15, and in 18:1-19:16 the soldier stem occurs only at 19:2 (MEASURED). CR grades it medium, LF medium and OL low. The repair is to drop the identification or tag it INFERRED. This is the referent rule (§8 item 7), the same book-wide class as c04, c05 and c08.
- **Converging (CR and LF): W8-007** names one audience two ways, "Judean leaders" at 18:38 and "the crowd" at 18:40. No crowd noun occurs in either witness in chapters 18-19 (MEASURED), and "all" at 18:40 is RP-only (CR medium, LF low). LF adds W8-008: the 19:4 addressees are called "the crowd", though 19:6 names the chief priests and the officers. Referent rule.
- **Converging (all three): W8-004.** The row reads SBLGNT's 18:24 connective as making the sending a consequence of the hearing, with no tier; RP has no connective there. The seam stands under either wording, because it rests on the 18:25 resumption. CR medium also challenges "before Annas", since the 18:19 questioner is unnamed and the narrator gives the high-priest title to Caiaphas at 18:13 and 18:24. W8-002's "the Annas hearing" takes the same side (CR low).
- **Converging (OL medium, LF low): W8-009.** The 19:4 onset quote contains an RP-only connective; the skeleton test fails, and SBLGNT opens with a span-signed conjunction. No SBLGNT reading is named, so C4 is unmet; the seam stands on shared wording. LF also finds an unnamed SBLGNT difference inside W8-011's 19:13 onset clause. Both go to the C4-scope question (§8 item 5) already queued for the triage.
- **Lows:**
  - W8-001: the rejected-alternative text calls the seizure the garden scene's one action, but the seizure verb is at 18:12, outside the row (CR). device_notes tags the 18:5/18:6/18:8 "without a predicate" reading EXTRACTED, but the inventory class behind it is a heuristic based on edition punctuation (OL).
  - W8-006: "the temple leadership" carries no tier; the text names "the Jews" at 18:31 and "your nation and the chief priests" at 18:35 (CR).
  - W8-009: "display formula" is not an inventory device family, and the 19:5 mood claim carries no tier (LF and OL).
- **Tier convention (LF and OL, both as observations):** W8-001 to W8-007 tag the same RP pilcrow facts MEASURED in boundary_rationale and EXTRACTED in the signals field. This joins the pmarks-pilcrow tier question from c10.
- The 18-19 scrutiny target follows its disposition in all three lanes. No high finding in c01-c14, and no seam is moved. 14 of 16 clusters are landed.

## 2026-12-08 Lens wave 15 landed (c15, John 19:17-42) (cursor JOHN_LENSES wave 16; covers receipts lines 189-194)

- Lines 189-191 record the launches of LF, CR and OL on c15 at 2026-12-08T01:04:51Z, appended right after the Agent calls returned.
- Lines 192-194 record the completions:
  - P_LF_c15: 0 supports, 7 challenges (2 medium, 5 low). Greek 58/58. 0 of 42 checks thin. Self-disclosed: one read-only `python -c` spot-check, and a sed edit of its own OUT build script.
  - P_OL_c15: 4 supports, 3 challenges (1 medium, 2 low). Greek 114/114. 0 of 35 checks thin.
  - P_CR_c15: 3 supports, 4 challenges (1 medium, 3 low). Greek 171/171. 0 of 42 checks thin. Self-disclosed: three read-only `python -c` inspection one-liners.
  - No interruption in this wave.
- **Converging medium (all three, blind): W8-016.** The rationale quotes RP 19:28 with the participle of seeing, then glosses it "knowing", which is the SBLGNT reading. The row's own device_notes assigns that reading to SBLGNT, and 19:28 is in rp_sbl_differences. This is a factual byte error in a rationale, the same class as 5:38, 6:51, 9:38/39 and 17:19. The seam and its confidence stand, because both witnesses print the onset formula.
- **Converging (all three): W8-012.** Its rejected alternative is dismissed because the RP pilcrow at 19:23 lies beyond the title scene, so a pilcrow decides (§8 item 3). LF (medium) and OL (low) add that the 19:16/19:17 onset is argued from one side only: 19:17 opens with a connective continuing 19:16b, the real Greek division is the RP mid-verse pilcrow in 19:16, and 19:16b is itself an RP/SBLGNT difference. The B grade and medium confidence hold only if the in-verse cut is disclosed.
- **Converging (LF and CR): W8-017.** The rationale says the 19:35 aside and both citations comment on "the piercing", but the 19:36 citation answers the unbroken legs of 19:33, and its introduction refers to "these things" in the plural. Only 19:37 answers the 19:34 piercing. The keep decision stands, and is stronger once corrected. CR adds an untiered present-subjunctive claim at 19:35.
- **Converging (LF and CR): W8-018** lists the chapter onset at 20:1 as a substrate signal and closes "at the chapter end", so the chapter division corroborates (§8 item 3). The text signal is the 20:1 time clause.
- **OL low:** W8-015 does not name the link at its own opening seam, where the 19:25 particle answers the 19:24 particle pair (OW-3); W8-014 records it from the other side.
- **Tier pattern (all three, as observations):** every c15 row tags RP pilcrow positions MEASURED in the rationale and EXTRACTED in the signals. LF counts 19 such rationales book-wide. This goes to the pilcrow-tier ruling from c10 and c14, to be applied by ONE scripted sweep (E-18), not row by row.
- **Strategy wording for the triage:** strategy_plan device_review_items calls the 19:38 disagreement "row-internal", yet W8-018 opens a row there (OL and CR; both support the row on shared wording and a new actor). CR also notes that §7 grades 19:30/19:31 A as a "tier-1 formula", though 19:31 is in neither the TRANSITION nor the FESTIVAL list. No row is affected. Both join the "row-internal" meaning question from c12.
- The 18-19 scrutiny target follows its disposition in all three lanes. No high finding in c01-c15, and no seam is moved. 15 of 16 clusters are landed.

## 2026-12-08 Lens wave 16 landed (c16, John 20-21); PRIMARY ROUND COMPLETE 16/16 (cursor JOHN_TRIAGE; covers receipts lines 195-200)

- Lines 195-197 record the launches of LF, CR and OL on c16 at 2026-12-08T01:16:57Z, appended right after the Agent calls returned.
- Lines 198-200 record the completions:
  - P_LF_c16: 9 supports, 3 challenges (2 medium, 1 low). Greek 106/106. 0 of 72 checks thin.
  - P_CR_c16: 8 supports, 4 challenges (1 medium, 3 low). Greek 123/123. 0 of 72 checks thin.
  - P_OL_c16: 6 supports, 6 challenges (1 medium, 5 low). Greek 148/148. 0 of 60 checks thin. Self-disclosed: the last step of a build script was appended with a heredoc inside OUT\work.
  - No interruption in this wave.
- **Converging medium (all three, blind): W9-011.** device_notes says, tagged EXTRACTED, that 21:23 repeats the 21:22 command to follow. On the RP bytes, 21:23 contains no form of that verb; it repeats the conditional saying of 21:22 (MEASURED). This is a factual byte error in a rationale. OL and LF add that the quoted 21:22 words sit at an undisclosed RP/SBLGNT word-order difference (C4).
- **Converging (LF and CR): the 21:19/21:20 seam has an unrecorded merge rival.** Peter and Jesus go on talking at 21:21-22, with no change of time or place, and the command returns at 21:22. W9-010's "the command at 21:19 ends the exchange" is contradicted by 21:21-22. LF asks for medium_low with the forward merge recorded as the rival.
- **Converging (all three): W9-002.** The SBLGNT 20:18 first-person reading is a grammatical claim tagged EXTRACTED, which should be INFERRED. LF and CR add that the row's speaker list gives 5 turns, but RP 20:13-17 has 7 speaker clauses (MEASURED).
- **Lows:**
  - W9-004: the backward rival 20:19-20:25 is not weighed (CR).
  - W9-003: the "Judean authorities" referent at 20:19 is not drawn from the scene; there is no authority stem in 20:19-23 (CR, MEASURED).
  - W9-002, W9-003, W9-005, W9-010 and W9-012 quote RP words just outside their own spans at differences, without naming the SBLGNT reading (OL). This is the brief's step 2 against the narrower C4 / §8 item 5 wording, which goes to the C4-scope ruling.
- **Strategy notes:**
  - §7 grades 20:18/20:19 and 21:14/21:15 A ("tier-1 formula") with no inventory formula hit at either seam (LF; CR saw the same pattern at 19:30/19:31 in c15).
  - The brief's copy of the 20-21 disposition leaves out the last sentence of §7 on the class of the two endings; the strategy wins (CR).
- The 20-21 scrutiny target follows its disposition in all three lanes.
- **PRIMARY ROUND SUMMARY:** 16 clusters, 48 lanes, all landed with 0 landing problems. No high finding anywhere, and no finding moves a seam on the evidence alone. Findings fall into these classes:
  - (1) Factual byte errors in rationales: 5:38/39, 6:51, 8:56, 9:38/39, 11:17, 12:30, 16:4, 17:19, 19:28, 19:36 and 21:23.
  - (2) Tier tags: EXTRACTED used for INFERRED grammar or function claims, and pmarks pilcrows tagged MEASURED in the rationale but EXTRACTED in the signals.
  - (3) C4 disclosure scope.
  - (4) The referent rule (§8 item 7).
  - (5) Unrecorded rivals, and row confidence against seam grade.
  - (6) Pilcrow or chapter division used as decider or corroboration (§8 item 3).
  - (7) Strategy wording: §2 against §7 at 14:25; "row-internal" at 15:26 and 19:38; the chapter-17 vocative disposition against W7-025; §7 A grades with no formula hit.
- **Triage prep (read-only, orchestrator):**
  - T1 sign-list sweep (scratch john_w/triage/sweep_signs.py): 24 rows complete, 11 incomplete, 110 with no list, 8 with no sites. It reproduces every lane-reported W7 miss. The W5 lists are seam-scoped, so the defect is an UNSTATED SCOPE.
  - T2 refs_mirror: root cause CONFIRMED. VERSE_WORD (check_refs_mirror.py lines 93-95) reads the chapter number of "verse 15:26" as a verse. The output is a FAR_SIDE worklist only, which is never a defect, so no hard status was ever wrong.
  - Both are recorded in scratch notes T1_sign_sweep_notes.md and T2_refs_mirror_notes.md. Neither is applied yet.
- **Next:** round triage under OW-40, with a cap of 2 fix-up rounds. Steps: one decision record on the strategy rulings; one scripted fix-up generator for the byte errors, tier tags, scope wording and referents; an E-88-style tool_fix for refs_mirror and the sign-scope check; then the close kit.

## 2026-12-08 Round triage started: FIXUP-5 byte-error candidate built and validated, not installed (cursor JOHN_FX5_BUILD; covers receipts lines 200-200)

- **Authority:** OW-40. John has had 4 fix-up rounds, so the cap is past. Later factual byte errors get an orchestrator fix plus ONE blind confirm lane (FX5C, by the FX4C precedent). Tier, wording, rival and confidence items and strategy rulings go to fable_end_review; no further fix-up round is held for them.
- **Candidate (scratch, not in SP):** john_w/triage/draft_rows_fixup5_candidate.jsonl, sha 67caee9e618a.
  - Built by gen_fix5.py from fix5_spec.json over draft_rows_fixup4_applied.jsonl (06b273e9...61c4). Report: fix5_report.json.
  - 15 one-sentence fixes in 15 rows: W3-006, W3-007, W3-013, W3-014, W4-019, W5-006, W6-004, W6-019, W7-017, W7-024, W8-016, W8-017, W9-002, W9-010 and W9-011.
  - Guards held: every `old` occurs exactly once; untouched rows round-trip byte-identical; 20 bound Greek runs in the new text are byte substrings of their cited witness lines.
- **Validation on a copy (john_w/triage/val5):** check_tiling GREEN 879/879; run_validator_suite hard GREEN with 50 triage flags (baseline fixup4 = 50); citation_sweep GREEN; part validator W3-W9 GREEN.
  - The first draft raised 2 new universals flags ("only" and "unbroken"). They were reworded, and the 12:33 claim now quotes both verb forms.
- **Not in FIXUP-5:**
  - The "(named in this row's prose)" label sweep (W4-013, W4-017 and W4-018; c07 CR). It is a scripted check, still to run.
  - The tier and wording items. They are routed to fable_end_review.
- **Triage prep notes:** T1 sign-scope sweep and T2 refs_mirror root cause (scratch john_w/triage/).
- **Next:**
  1. Run the named-in-prose sweep. If it finds a byte error, add it to fix5_spec.
  2. Install draft_rows_fixup5_applied.jsonl and its manifest in SP/John/fixup/, following the fixup4 pattern.
  3. Build BRIEF_FX5C.md from BRIEF_FX4C.md. Add the FX5C lane to make_review_landing.py and append_review_launch_row.py as a recorded tool_fix_install.
  4. Run E-62 and launch FX5C.
  5. Land FX5C, then write the fable_end_review routing record and build the close kit.

## 2026-12-08 FIXUP-5 installed (OW-40 rule 3, primary-round byte errors); next FX5C blind confirm (cursor JOHN_FX5_CONFIRM; covers receipts lines 201-201)

- Line 201: **FIXUP-5** rows fix, recorded under tool_fix_install with record_subject rows_fix_ow40_rule3. It was appended with John/review/tool_fixes/append_tool_fix_row.py; the landing appender refuses this kind of row.
  - `John/fixup/draft_rows_fixup5_applied.jsonl` 4ca3476a29ed and manifest 9107016ba137, built from fixup4 06b273e91859. Installed by campaign/_create_only_install.py with sha pins; the in-flight pin guard was CLEAR on both targets.
  - 31 one-span fixes in 21 rows:
    - 15 byte-error fixes: W3-006, W3-007, W3-013, W3-014, W4-019, W5-006, W6-004, W6-019, W7-017, W7-024, W8-016, W8-017, W9-002, W9-010 and W9-011.
    - 16 label fixes, each "(named in this row's prose)" changed to "(inside a range named in this row's prose)": W4-001 x3, W4-005 x5, W4-008, W4-013 x3, W4-017 x3 and W4-018.
  - Every old and new span is listed in the manifest's changes[], and field digests are given per row. Untouched rows are byte-identical (MEASURED).
  - Generator: scratch john_w/triage/gen_fix5.py, with spec fix5_spec.json. The manifest records four attempts: v1 (two universals flags), v2 (crash on a list field before writing), v3 (12 CWO-JOHN-02 hits and 1 CWO-JOHN-05d hit, all on my own new wording, which was reworded to "MEASURED on the witness bytes") and v4 (installed).
  - Checks on a scratch copy:
    - suite hard GREEN, triage 50 (baseline 50), 0 dead members;
    - tiling 879/879;
    - citation_sweep GREEN;
    - part validators W3-W9 GREEN;
    - ngram7 gate 10, 0 offending;
    - CWO 47 hits: 0 new against fixup4 (48), and 1 removed (the replaced W6-019 sentence).
  - Lesson for the playbook: a fix written by the orchestrator must pass the same CWO and universals sweeps as the writer rows. The first draft failed both, and running the sweeps before install caught it.
- Receipts: 201 lines.
- **Next (FX5C):**
  1. Build BRIEF_FX5C.md from BRIEF_FX4C.md. The lane re-measures each of the 31 new spans on the witness bytes and checks that only the manifest fields changed. It must try to refute each fix; a verdict without its own measured bytes is thin.
  2. Add the FX5C lane to make_review_landing.py and append_review_launch_row.py as a recorded tool_fix_install, using the FX4C precedent at line 95.
  3. Run E-62, launch FX5C, and land it.
  4. Write the fable_end_review routing record and build the close kit.

## 2026-12-08 FX5C prepared: lane tools patched, brief installed (cursor JOHN_FX5_CONFIRM launch; covers receipts lines 202-202)

- Line 202: tool_fix_install for the FX5C lane (OW-40 rule 3), on the FX4C precedent at line 95.
  - `review/append_review_launch_row.py` 0201cf00c94f -> 6507ffcb599e: PARTS, OUTDIR and BRIEFNAME entries for FX5C.
  - `review/tools/make_review_landing.py` 4b4d0c0d5baa -> 1e327a044322: LANES FX5C, with the same schema as FX4C; the thin-work check now applies to both lanes.
  - Both were installed by campaign/_replace_inplace.py, with pre copies kept beside them. Staged by scratch john_w/triage/patch_fx5c_tools.py, where each anchor occurs exactly once, and both sources compile.
- `John/review/BRIEF_FX5C.md` 392dc14e36aa, with 12 pins, all MATCH (measured by mk_fx5c_toolrow.py).
  - It is derived from BRIEF_FX4C.md by exact asserted replacements (scratch gen_fx5c_brief.py).
  - The lane is BLIND: it is not told which spans changed. It must find every changed span between fixup4 and fixup5, test every claim in each new span on the witness bytes, test the range labels against the row's own prose, run the suite, citation_sweep, check_tiling and cwo_sweep_john on both files, and try to refute each edit.
- The launch message is john_r/john_review_msgs/launch_message_FX5C.txt (sha 039eb3fd7770). It differs from the FX4C message only in the BRIEF line and the OUT line. OUT is john_r/john_fx5c, and its work folder exists.
- Next: E-81 check, prelaunch gate, `date -u`, one Agent launch, and the launch row written by the edited recorder with --lane FX5C.

## 2026-12-08 FX5C landed (confirmed_with_notes); FIXUP-6 applied; routing record installed; TRIAGE DONE (cursor JOHN_CLOSE_KIT; covers receipts lines 203-205)

- Line 203: FX5C launch at 2026-12-08T01:39:06Z.
  - The message was corrected before launch. v1 (039eb3fd7770, moved aside to scratch triage/fx5c/) carried the FX4C preamble's "one edited field". v2 is 57de638d992c ("edited spans"); the prelaunch gate PASSED on v2.
- Line 204: FX5C completion, landed with 0 problems. Usage: 148879 tokens, 29 tool uses, 438778 ms. The deliverable was installed as `John/review/john_fixup5_confirm_FX5C.json` (f70a797d1359).
  - The lane found, blind, all 21 changed rows: one field each, and 132 rows byte-identical.
  - All 76 cited Greek runs are byte-exact, and all 27 prose labels are true book-wide.
  - The corrections at 5:39, 6:51, 9:39, 11:17, 12:33, 16:4, 17:19, 19:28 and 21:23 hold on the bytes.
  - Suite, citation and tiling are GREEN on both files, with triage 50/50. CWO-JOHN-02 went from 18 to 17, with nothing added.
  - **F1 (minor) refuted one of the orchestrator's own FIXUP-5 sentences.** W6-019 said the quoted 12:30 run "contains an SBLGNT signed word-order span". The signed span inside the run (over the reply formula) has RP words and order; the word-order difference lies in a different signed span, outside the run.
  - Notes: N1, the W9-002 count of seven depends on an unstated clause rule; N2, W5-006 "audience continue" is not a byte fact, since Pharisees are hearers at 9:40; N3 and N4 need no change; N5 is two tier points, routed under PR-05.
- **Mistake disclosure (orchestrator, F1).**
  - Root cause: the sentence described the sign from the c10 lanes' summary ("the SBLGNT signed span lies inside the quoted run") together with the visible order sign at 12:30. It was never measured which signed span lay inside the run. gen_fix5.py verified Greek runs but not claims about signs.
  - Blast radius: one row, one clause, wording only. No seam, no tier gate and no other row is affected. The designed control, the blind FX5C lane, caught it before any close input pinned FIXUP-5.
  - Sibling audit: FX5C tested every other new span and found no other false claim.
  - Prevention, for the playbook and ledger: an orchestrator-written sentence about an SBLGNT sign must name the sign's own words and be measured by a skeleton comparison inside the signed span in the generator. In addition, orchestrator fixes pass the same CWO and universals sweeps as writer rows; this caught 15 issues across the FIXUP-5 and FIXUP-6 drafts.
  - Ledger candidate: E-class "orchestrator fix text not measured at claim granularity", major-DAD candidate under the E-88 family, to be appended in the next ledger batch.
- Line 205: **FIXUP-6** rows fix, recorded under tool_fix_install with record_subject rows_fix_ow40_rule3.
  - `John/fixup/draft_rows_fixup6_applied.jsonl` 36b1cc0ab4a8 and manifest 7c9427a28f92, built from fixup5 4ca3476a29ed. There are 3 one-span narrowings:
    - W6-019: "signed span whose words and order match RP";
    - W5-006: "while the place continues (INFERRED)";
    - W9-002: "opened by λέγουσιν (rp:John.20.13) or λέγει (rp:John.20.16)".
  - Attempts: v1 RED (unbound Greek), v2 refused by the guard (λέγει is capitalised in 20:13), v3 installed.
  - Checks: suite GREEN 50; tiling 879/879; citation GREEN; W5, W6 and W9 parts GREEN; ngram7 0; CWO 47 with 0 new.
  - **No second confirm lane.** Each change narrows a span to exactly what FX5C measured and adds no new factual claim. This basis is recorded in the manifest and receipt. OW-40 bounds fix-up loops.
- **Routing record installed:** `John/review/john_primary_round_routing.v1.json` (8543f661b355).
  - It routes PR-01..PR-10 to fable_end_review: the chapter-17 disposition; §2 against §7 and "row-internal"; C4 scope; the referent rule; tier conventions; rivals and confidence; edition marks as decider; sign-list scope; §7 A grades; and the three open Fable questions.
  - It holds a tool backlog TB-01..TB-03 (the refs_mirror VERSE_WORD guard, a sign-completeness suite member and the brief per-row save step). These are not blocking.
  - The record is in the rulings shape, so campaign/close_kit/gen_routed_items.py collects it when it is listed in the close params.
- **The rows the close pins are `John/fixup/draft_rows_fixup6_applied.jsonl` 36b1cc0ab4a8.**
- **Next: the John close kit.**
  1. Write John/close/close_spec.v1.json on the 1Cor pattern (1Cor/close/; 1Cor CS lines ~1195-1310), then run `campaign/_make_close_params.py --book John --allow-pending`.
  2. BOSS on the fixup6 rows, then the final rows, then D1, D2 and D3 in parallel, then D5, then the two blind merged lanes (campaign/close_kit/README.md).
  3. The close gate, then `--close` after a clean dry run (OW-37).
  4. Afterwards: the README PR (ask the owner), the book-close status report, and start recording active hours.

## 2026-12-08 John close kit: BOSS kit installed (cursor JOHN_BOSS launch; covers receipts lines 206-206)

- Line 206: tool_fix_install for the John BOSS kit.
  - New files:
    - `John/review/boss/boss_john.py` and its output `John/review/boss/boss_conditions_effective.v1.json` (10 conditions, TRANSCRIBED, --check MATCH). The picks are r1 slots 1, 2, 5, 6, 7 and r3 slots 4, 5, 8, 9, 10. The left_out and read_with notes are the orchestrator's (INFERRED).
    - `John/close/task_BOSS.md` and `John/close/close_lanes.v1.json` (lanes BOSS_A, BOSS_B and BOSS_C).
    - `John/review/BRIEF_CLOSE.template.md` and `John/review/build_close_launch.py`, ported from 1Cor's close-kit branch.
    - `John/review/lane_spec_BOSS_{A,B,C}.json`.
  - Patched: `John/review/append_review_launch_row.py` 6507ffcb599e -> 88af5b88b6d7, which adds the close-table hook.
- Design: three boss lanes by writer part.
  - BOSS_A covers W1-W3 (44 rows) and also tests conditions B1-B10 over all 153 rows.
  - BOSS_B covers W4-W6 (53 rows).
  - BOSS_C covers W7-W9 (56 rows).
  - Reason: John's rows are 437533 bytes, against 1Cor's 233298 (MEASURED).
  - An orchestrator script, staged and receipted before it runs, will merge the three records into one boss record for the close spec.
- Precheck on the fixup6 rows (MEASURED, scratch john_w/close/pre/precheck_boss.json):
  - Against draft_rows_combined: 0 span, unit_type, parent_collection or confidence differences.
  - Part validators W1-W9 all return rc 0.
  - mark_as_agent hits in W8: 0.
  - Greek normalize fixes 0; the manifest digests match.
  - Of the 47 CWO hits, 46 carry a post-FIXUP-3 disposition by exact match. The remaining one is W6-021 CWO-JOHN-02, which FIXUP-4 moved.
- Next: build the three briefs, run the E-62 gate on each, launch with `date -u` last, and record the three launch rows.

## 2026-12-08 BOSS_A, BOSS_B and BOSS_C launched (cursor JOHN_BOSS landing; covers receipts lines 207-209)

- Lines 207-209 are the launch rows, all at 2026-12-08T02:17:06Z. Each prelaunch gate PASSED, and E-81 was aligned at 206/206 before launch.
  - BOSS_A: john_boss_audit_w13_a1, brief b0ee1a660fab, message 10525eda22b4.
  - BOSS_B: john_boss_audit_w46_a1, brief 61ecd1158358, message af7ea29e2cbe.
  - BOSS_C: john_boss_audit_w79_a1, brief 1e146a4a4888, message 42f53ccb8b52.
- 3 lanes are in flight, which is the cap.
- Next steps:
  - Land each lane with review/tools/make_review_landing.py.
  - Stage and receipt merge_boss_john.py, then run it to write review/john_boss_audit.v1.json.
  - Any RETURN goes under OW-40. A factual byte error gets an orchestrator fix plus one blind confirming lane; tier or wording goes to fable_end_review.

## 2026-12-08 BOSS round landed; merged record; FIXUP-7; boss routing; BOSS_E2 prepared (cursor JOHN_BOSS_E2 launch; covers receipts lines 210-215)

- **Line 210, BOSS_B (W4-W6): CONFIRM.** All 53 rows CONFIRM. Its findings are low only; most are already routed under PR-05 and S2-04. It escalated W5-4 and W6-16. Usage: 340835 tokens and 50 tool uses.
- **Line 211, BOSS_C (W7-W9): RETURN.** 53 rows CONFIRM and 3 RETURN: W8-1, W8-5 and W8-17. Each is a medium finding: pilcrow-as-agent wording under an EXTRACTED tag in observed_substrate_signals, a field that neither r1 S1-01 nor TF-1 reaches. It also has 47 low findings, 42 of them already routed. Usage: 332103 tokens and 59 tool uses.
- **Line 212, BOSS_A (W1-W3 plus conditions): RETURN.** Conditions B1-B10 are all MET. 41 rows CONFIRM and 3 RETURN, each a factual byte error:
  - W2-001 refs[7] puts the missing article at the wrong noun.
  - W2-004 says the scene "names" the temple authorities.
  - W3-2 names the wrong previous speaker at 5:10.
  - Escalations are BA-E1 to BA-E6. Usage: 122012 tokens and 74 tool uses.
  - All three lanes self-reported minor process deviations: one no-op `python -c` each, and helper scripts passed through the shell. Nothing was written under SP.
- **Line 213, merge.** merge_boss_john.py was installed and run. It wrote `review/john_boss_audit.v1.json` (802c775fa3f7). The result is 10/10 conditions MET, 147 CONFIRM and 6 RETURN; --check gives MATCH.
- **Line 214, FIXUP-7.** `fixup/draft_rows_fixup7_applied.jsonl` (6b1193fe0ac0) with manifest 45967e3b476d, built from fixup6.
  - It makes 3 one-span narrowings, applied by scratch gen_fix5.py from fix7_spec.json.
  - Checks: suite GREEN with triage 50; tiling 879/879; citation GREEN; W1-W9 parts all rc 0; ngram7 GREEN; CWO 47 hits with 0 new; changed lines 9, 12 and 29 only.
- **Line 215, boss routing and BOSS_E2 prep.**
  - `review/john_boss_round_routing.v1.json` (0212ceb9710a) routes PR-11 to PR-16 to fable_end_review and holds tool backlog TB-04 to TB-08.
  - PR-11 is the W8 signals class: 8 strings in 6 rows, found by an orchestrator sweep of all 153 rows (MEASURED).
  - Close table: lane BOSS_E2 added (ee840506 -> 2028f1c73f78).
  - BRIEF_BOSS_E2 is 1ab11a9ad570; the pin check and the message check both MATCH.
  - BOSS_E2 is the boss record e2: the one blind confirming lane for FIXUP-7, and it re-tests B1-B10 on the fixup7 rows.
- **Agreement with the lanes:** the orchestrator agrees with BOSS_B's low rating of W6-2, W6-3 and W6-21 (each is tagged INFERRED or quotes the true bytes beside it). Those go to PR-16.
- **Next:**
  1. Launch BOSS_E2 and land it.
  2. Build the final rows from fixup7, with boss e1 plus e2.
  3. Install the close spec (BOSS_E2_SUPERSEDES = B1..B10), then build the close params.
  4. Run D1, D2 and D3, then D5, then the merged lanes.
  5. Install the CWO lists adapter and the sweep's --out flag (BOSS lanes no longer pin the sweep once E2 lands).

## 2026-12-08 BOSS_E2 landed; final rows struck; close inputs built; D1-D3 prepared (cursor JOHN_CLOSE_D1_D3 launch; covers receipts lines 216-219)

- **Line 216, BOSS_E2 launch** at 2026-12-08T02:41:22Z.
- **Line 217, BOSS_E2 landed: CONFIRM.** It found the 3 FIXUP-7 lines blind before it opened the manifest; 11/11 claims are TRUE on the bytes; 150 rows are byte-identical; B1-B10 are all MET on the FIXUP-7 rows. 60 tool uses.
- **Line 218, close-kit inputs.**
  - `campaign/_cwo_parity.py` gained an additive `lists` adapter; the 1Cor parity --check still gives MATCH.
  - `review/cwo_sweep_john.py` gained `--out`.
  - New: `close/gen_cwo_hand_record_john.py`, `close/cwo_hand_supplement.v1.json` (one moved hit, W6-021 CWO-JOHN-02), `close/close_spec.v1.json` (built_from FIXUP-7; boss e1 + e2; BOSS_E2_SUPERSEDES B1..B10).
  - `close/lane_params.v1.json` now lists the boss routing record; D3 ground names FIXUP-7.
  - **Routed items corrected.** `fable_end_review/routed_items.v1.jsonl` was stale: it was written after r2 and lacked r3 (S3-05, S3-08, S3-10), S2-03 (routed by decision text) and PR-01..PR-16. The new `fable_end_review/gen_routed_items_john_v2.py` writes 44 items: 26 ruling items plus the 18 arm-b items, which stay byte-identical. --check MATCH. The old list is kept as .pre_fce2820509a7.
- **Line 219, final rows and close-lane inputs.**
  - `rows_v1_final.jsonl` (153 rows) was built from FIXUP-7 with `--boss-rows e1=147,6` and a merge sentence (e2 supersedes B1-B10; e1's 3 wording RETURNs go to PR-11).
  - Suite GREEN on rows_v1_final. The runner's `write_text` wrote CRLF on Windows; the report was converted to LF in place as in 1Cor, and the CRLF original is kept.
  - CWO hand record: residual 0 on every order with hits. Parity is GREEN, and --check gives MATCH.
  - The landed manifest has 124 LANDED outputs and 38 not matching (scratch-only final messages and reports; 1Cor had 27). The frozen copy for the close lanes is installed.
  - `make_close_lanes.py` added D1, D2 and D3. The brief dry runs give 23, 24 and 18 pins.
- **Tool backlog (not blocking):** TB-09: John's run_validator_suite.py writes its report with `write_text`, so CRLF on Windows. Write bytes with LF at the source (1Cor has the same line).
- **Next:**
  1. Launch D1, D2 and D3 (at most 3 in flight) and land them.
  2. Run D5 on D3's output.
  3. Run the merged A/B lanes, then fill LANES and READ_RECORD in the spec.
  4. Scholar record, sidecars, retention, Fable packet and close evidence.
  5. Dry run, then `--close`.

## 2026-12-08 D1-D3 launched; D2 and D3 landed; D5 prepared (cursor JOHN_CLOSE_D5 launch; covers receipts lines 220-224)

- **Lines 220-222: D1, D2 and D3 launched** at 2026-12-08T02:59:00Z. The prelaunch gate passed for all three.
- **Line 223, D2 landed: delivered.**
  - Atlas feed: 35 rows (2 low, 33 medium_low). Sidecar: 35 entries, each why_low_confidence unique. Frontier: 30 from the rival field, 5 from the rationale, 0 composed.
  - Checker: 28 PASS; 18/18 tampers caught.
  - 11 outputs were installed at `John/deliverables/`, `John/sidecar_src_john.jsonl` and `close/landed/D2_e1/build_notes.json` by install_close_outputs.py, with every digest matched.
  - Relocation was MEASURED from the installed folder: gen_atlas_rows --check DETERMINISTIC MATCH, gen_sidecars --check MATCH, checker PASS. The check record is unchanged.
  - 15 linked pairs are marked possible_inconsistency_unruled. They are end-review candidates.
- **Line 224, D3 landed: delivered.** Five proposals:
  - John-P01 (section 5) NECESSARY.
  - John-P02 (section 9) USEFUL.
  - John-P03 (section 19) USEFUL.
  - John-P04 (section 9, repair rules) NECESSARY.
  - John-P05 (section 13, a new question) USEFUL.
  - The proposals and notes are installed at `close/landed/D3_e1/`.
  - **Open, to settle before v9:** the shared proposals log holds only Dan-P01..P08, and 1Cor's six adopted proposals live in `1Cor/deliverables/method_change_proposals.1Cor.adjudicated.jsonl` and in v8's text. Check whether the log append is a step the 1Cor close owed.
- **D5:** added to the close table by make_close_lanes.py. The brief pin check and the message check both MATCH.
- **Next:**
  1. Launch D5 (2 lanes in flight with D1).
  2. Land D1 and D5.
  3. Port the method generator to v9, then the merged lanes.

## 2026-12-08 D5 launched; D1 and D5 landed; v9 and the shared log; merged lanes built (cursor JOHN_CLOSE_MERGED launch; covers receipts lines 225-229)

- **Line 225: D5 launched** at 2026-12-08T03:14:38Z. The prelaunch gate passed.
- **Line 226, D1 landed: delivered.**
  - `John/scholar_record/` holds the record (1.5 MB), its generator, checker, check record and book params; build notes are in `close/landed/D1_e1/`.
  - Default-path check IDENTICAL; checker PASS 15/15.
  - Stated gap: the record prints the first boss execution's RETURN as given; e2 lay outside the frozen manifest. Carried to the merged lanes as NQ-11.
- **Line 227, D5 landed: delivered.** All five proposals ADOPT. P01 NECESSARY; P02-P05 USEFUL (P04 lowered from NECESSARY). Three corrections to proposal facts: P01 6 not 8; P05 9 to 11; P03's causal claim removed.
- **Line 228: v9 and its inputs installed.**
  - `gen_proposals_adjudicated.py` gives 5 adjudicated rows; --check MATCH.
  - `BIBLE_CHUNKING_METHOD.v9.md` and `gen_method_v9.py` installed. Checker 14 PASS, selftest PASS, gen v9 and gen v8 --check MATCH.
  - Shared log: 9 rows became 20. 1Cor-P01..P06 were owed from the 1Cor close; John-P01..P05 added. Act record `John/close/method_proposals_shared_append.v1.json`. Ezekiel's proposals are still owed.
  - Tool fixes:
    - retain_scratch_outputs.py: absolute listed paths had silently copied nothing.
    - close_spec LANDED_ROOTS: the boss records were outside the roots. The manifest was rebuilt: 133 outputs, 33 not_matching, all Phase 0, strategy or toolkit scratch, UNAVAILABLE.
    - _close_book.py: the e2-supersedes gate now sorts both sides (B10 against B2).
    - ruling_duties.py: now finds John's r-named rulings.
  - `close/lf_support_sample.v1.json` built: a frame of 79, a sample of 16. --check MATCH.
- **Line 229: merged-lane inputs installed.**
  - `close/merged_params.v1.json`: read_every_row false, MEASURED (ruling_duties: 3 rounds, 0 duty sentences). 27 named rows and 78 pins.
  - Addendum `review/task_MERGED_john_addendum.md` (duties J1-J4).
  - The frozen-for-merged-lanes manifest copy.
  - make_merged_lanes added MERGED_A and MERGED_B: 29 mandatory rows, 6 extra rows, 6 scholar units and 5 atlas ids per lane.
  - Two corrections before launch:
    - The addendum seam needed a blank line; without it the duties read as part of the hard stops.
    - NQ-13 named another book (E-65 refusal). It was reworded in the params and both specs.
- **Close dry run (before the lanes):** 80 gates, 4 unmet, all expected: pending params (LANES, READ_RECORD, CLOSE_EVIDENCE_PIN); close evidence; landing manifest; the two lanes.
- **Next:**
  1. Launch MERGED_A and MERGED_B (2 in flight).
  2. Land them with land_merged_lanes.py.
  3. Set LANES, set READ_RECORD to null (1Cor-only R8-PAIR), and build the close evidence (items 1, 14 and 25 from the J1-J3 keys; 16, 18 and 19 at the act).
  4. Dry run to 0 unmet, then `--close --acf item22 --next-book Rom`.

## 2026-12-08 MERGED_A and MERGED_B launched and landed; close act inputs; dry run 0 unmet (cursor JOHN_CLOSE_ACT; covers receipts lines 230-234)

- **Lines 230-231: MERGED_A and MERGED_B launched** at 2026-12-08T03:39:50Z. The prelaunch gate passed for both.
- **Line 232, MERGED_B landed: delivered.**
  - Postcheck fit_to_assemble, with 4 low residuals.
  - Final check fit_to_close on 4687702e. The transcript audit is OWED; the Fable end review is DEFERRED.
  - Items 20-23 are fit_to_accept with reservations.
  - J1: 0 of 16 defective. J2: match. J3: 9 rows, 0 defects.
- **Line 233, MERGED_A landed: delivered.**
  - Postcheck fit_to_assemble, with 6 low residuals.
  - Final check fit_to_close.
  - J1: 2 of 16 low defects, off the boundary, 0 LF-attributable. J2: match. J3: 9 rows, 2 low defects (W2-002 wording, W3-001 tier).
  - Continued once from its own progress file after a compaction.
  - Low wording and tier findings go to the end review (OW-40).
- **Landed** by land_merged_lanes.py: `merged_close/landing_manifest.v1.json`, lane_a_e1, lane_b_e1, and `john_merged_close_attempt_receipts.jsonl`. The close spec now has LANES set and READ_RECORD null.
- **Line 234: close-act inputs.**
  - Metrics were regenerated; John's subtotal is 17,211,668 tokens across 86 of 155 folded executions, a FLOOR.
  - OW-12 status for John closed, Romans next.
  - Learning log L-0124..L-0131, through the new guarded `campaign/_append_learning_log.py`.
  - ORCHESTRATION_PLAYBOOK.v6.md.
  - `close/gen_close_evidence.py`.
  - Capture index: John has 110 executions and 107 jobs, GREEN. The first write was RED and was restored; drop_mirrors was added (E-89).
  - Census: 107 attempts, 0 transcripts.
- **Dry run (before the final evidence pin):** 105 gates, 0 unmet.
- **Next:**
  1. Regenerate the metrics, OW-12 and close evidence at the final receipts.
  2. Pin, dry run, then `--close --acf item22 --next-book Rom`.

## 2026-12-08: JOHN CLOSED (29/66); Romans next (covers receipts lines 235-235)

- **Line 235: E-73 recurrence corrected.**
  - Row 234 had recorded three evidence stdout files written CRLF by shell redirection of Python output. Git Bash `grep -c $'\r'` printed 0 for them; `_eol_digest_audit.py --tree` caught them.
  - The files were converted to LF in place, and 3 correction rows were appended to `campaign/eol_digest_corrections.v1.jsonl`.
  - The 4 CRLF pre copies were moved out of the tree to session scratch. Each CRLF form is reproducible from the LF bytes.
  - The tree audit is LF_CLEAN.
- **Final inputs.** Metrics, the OW-12 status and the close evidence were regenerated at the final receipts (evidence --check MATCH). Params had 0 pending; the dry run showed 105 gates and 0 unmet.
- **The close.** `_close_book.py --book John --close --acf item22 --next-book Rom` (OW-37):
  - status CLOSED, 153 chunks;
  - receipts/John_completion.json 7fbe67353f4d;
  - progress "John complete -> Rom (29/66)";
  - wrote book_chunks/John/chunks.jsonl, the retention manifest, the four shared feeds, marathon_progress.yaml and model_manifest.yaml.
  - EOL --tree after the close: LF_CLEAN.
- **Carried open items.**
  - The Fable end review stays DEFERRED (OW-28), with 44 routed items plus the merged lanes' low findings.
  - The transcript audit is OWED (107 attempts, 0 transcripts).
  - WEB licence terms are unstated in pinned files; settle before publication (owner's act).
  - Ezekiel's adjudicated proposals are still owed to the shared log.
  - Ledger E-81..E-89 is owed to DAD intake.
  - Row 234's metrics digest is superseded by the final regeneration.
- **NEXT:**
  1. Checkpoint: validator, EOL --tree, commit/push/PR on scratch/t423-m8-fable; the README refresh needs the owner's word.
  2. The OW-12 status update to the owner.
  3. Then Romans Phase 0 in a NEW session (owner order: one session per book).

CURSOR: phase = JOHN_CLOSED_ROM_NEXT (2026-12-08); John closed 29/66, completion 7fbe67353f4d; Romans Phase 0 next in a new session.
