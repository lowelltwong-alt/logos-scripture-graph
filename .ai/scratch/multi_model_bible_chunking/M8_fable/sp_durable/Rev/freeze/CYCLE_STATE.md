# REVELATION - CYCLE STATE (immutable, append-only)

The live book's log from 2026-12-09. Romans is PARKED by owner order (it resumes right after Revelation closes); its
own log, SP/Rom/freeze/CYCLE_STATE.md, carries its park point. This file is append-only: entries are added, never
edited, and a correction is itself an appended entry. Every section heading after this header is stamped from the
system clock by p0_scripts/append_cycle_state.py (E-90 control), never typed.

Revelation is fourth in the owner's hardest-first order (1 Corinthians, John, Romans, Revelation, Hebrews, Matthew;
OW-36) and the campaign's fourth New Testament book, read against the committed Greek substrate (OW-31/OW-35:
Byzantine RP primary, SBLGNT secondary). OW-36's six-book grant covers Revelation and expires at
receipts/Rev_completion.json. OW-25's model rule (every role on claude-opus-5-5), OW-28's tracked-not-enforced
ceilings, OW-30's no-Fable-call rule, OW-37's merged-verdict close and OW-40's fix-up cap (at most 2 fix-up rounds)
stand. Playbook v6 is current. Owner order 2026-12-09 (relayed by the orchestrator session): "skip to a different
book" - Revelation - with Romans "Park after landing", and "Remember that we have to do Romans after this is
completed. But continue with Revelation." The close therefore runs with --next-book Rom.

## 2026-12-09T06:02:59Z (clock) - log opened; Revelation Phase 0 opened in a new session (owner order 2026-12-09)

This section covers receipts lines 0 (E-81): Rev/rev_phase0_attempt_receipts.jsonl does not exist yet.

- Resume source: the task relayed by the orchestrator session local_f077ec81 (2026-12-09), executing the owner's
  order above. RESUME_PROMPT_CURRENT.md still names Romans; its binding rules are followed, not its choice of book.
- Workspace (MEASURED this session): validate_workspace_policy.ps1 -ScopeWorktreeId logos-t423-m8-fable: status pass,
  mode relationship_scoped, blocking_failures 0, warnings 4 (historical lifecycle counts of other scoped lanes; the
  M8 orchestration notice), registry 905125b2ddab, mutation_performed false, rc 0. No re-pin was needed.
- Concurrency with the parking Romans session (binding): at this session's start SP/Rom/freeze/CYCLE_STATE.md had no
  CURSOR line containing ROM_PARKED (its last cursor: ROM_WRITER_WAVE, W4-W6 in flight). Until it does, this session
  writes only inside SP/Rev/ and never under SP/Rom/.
- Greek substrate (OW-31): greek_substrate/byzantine_rp_PRIMARY/REV.csv and sblgnt_SECONDARY/Rev.txt are already
  staged and covered by the staging receipt (greek_lib.verify_staged() GREEN at the staging run). No download.
- Active hours: this session's first tool call read the clock at 2026-12-09T05:55:01Z (date -u, MEASURED). Each
  section heading is a clock stamp, so the book's active hours are summed from them at the close.
- CURSOR: phase = REV_P0_OPENED. Next: record the staging and mark inventory already run in this session.

## 2026-12-09T06:02:59Z (clock) - staging and mark inventory (MEASURED)

This section covers receipts lines 0 (E-81; no receipts file yet).

- Pin guard (--book Rev) CLEAR on Rev/ before each write; in_flight empty. SP/Rev was made by one mkdir after a test
  showed it absent.
- Rev/_stage_phase0_rev.py bccd53db1f44 was ported from Rom/_stage_phase0_rom.py 37b270afbcaa by
  p0_scripts/port_stage.py eb7f0141fd13 (16 count-asserted replacements: book constants, member pin, output names,
  two book notes; the remaining Romans/John mentions are provenance only). First run rc 0.
- WEB member 96-REVeng-web.usfm, sha256 5611fc446010957b77bc8f213d8affb8fa7ab98140ce77f9624bf1531fc35a82, 296986
  bytes, 0 CR, MEASURED from the member at this staging (zip a745365f53ab). RP REV.csv ed98308c4113; SBLGNT Rev.txt
  61419de79706.
- Counts: WEB 404 verses in 22 chapters; RP 404; SBLGNT 405. Divergent chapter: 12 (WEB 17, RP 17, SBL 18). No WEB
  empty marker (greek_lib.WEB_EMPTY holds no Revelation verse; asserted equal). No crosswalk flag.
- Numbering: WEB = RP in every verse. The one divergence is a split, not an absence (MEASURED):
  - SBLGNT 12:18 reads "kai [U+2E00]estathe epi ten ammon tes thalasses" ("and he stood on the sand of the sea").
  - RP 13:1 opens "Kai estathen epi ten ammon tes thalasses; kai eidon ..." (first person); WEB 13:1 opens "Then I
    stood[fn] on the sand of the sea", and its footnote reads "NU reads he stood".
  - SBLGNT 13:1 therefore opens at "Kai eidon ek tes thalasses" and lacks the clause WEB and RP print at its head.
- RP pilcrows: 80 over 67 verses (MEASURED on REV.csv). 65 verses begin with one; 15 pilcrows sit inside 11 verses:
  one before "Tade legei" in each of the seven letters (2:1 2:8 2:12 2:18 3:1 3:7 3:14; 2:1 and 3:1 carry no
  verse-start pilcrow) and two in each of 7:5-8 (the tribe list).
- WEB: 55 footnote sites over 49 verses; 5 cross-reference notes removed whole; 128 paragraph starts, 13 mid-verse
  paragraph marks (1:17, the seven letter openings with two in 3:1, 7:14, 10:9, 14:13, 22:20).
- SBLGNT signs: U+2E00 339, U+2E01 1, U+2E02/2E03 101 each, over 264 verses; no double brackets. RP/SBLGNT differ at
  the skeleton tier in 262 of 404 shared verses (13:1 among them, by the split).
- Rev/_build_pmarks_rev.py d5201e24c5e4 was written by hand from Rom/_build_pmarks_rom.py 8e754738fbf0, because the
  change is semantic:
  - exception sets SBL_ONLY {12:18} and SBL_SPLIT_REMAINDER {13:1}, each asserted, with the split's three skeleton
    prefixes asserted;
  - a new RP pilcrow model. A verse whose body begins with a pilcrow is a start, whether or not it also carries mid
    pilcrows; rp_paragraph_midverse keeps Romans' {ref: first offset} shape; rp_paragraph_midverse_offsets lists every
    mid offset. Asserted: total 80 = 65 starts + 15 mid offsets. Romans' model (starts = pilcrow verses minus mid
    verses) would have dropped the 9 verses that carry both;
  - offset map zones sbl_only_verse (12:18, web_rp_home 13:1) and sbl_split_remainder (13:1); identity_throughout
    false, ref_offset_zero_throughout true.
  - DISCLOSED SLIP (mine, caught by the builder's own assert, nothing written): the first draft typed the split's
    skeleton constants with final sigma from recall; greek_lib.skeleton folds it to a medial sigma. The constants were
    replaced by the measured values through campaign/_replace_inplace.py (f940a07c9502 -> d5201e24c5e4, pre copy kept
    in Rev/). Control: a constant a builder asserts is copied from a measured print, never typed.
- Outputs (sha256, LF):
  - Rev_web.usfm 5611fc446010957b77bc8f213d8affb8fa7ab98140ce77f9624bf1531fc35a82
  - Rev_web_clean.txt da11ac95555ebf45fec90692dd4c59a652da03c78670f757eaa1c9c35577e915
  - Rev_rp.txt fd99547277308430ac12d16823daae05aca70b98c7ae0bc6c26e9ee6f6894319
  - Rev_sbl.txt f7dbfab52dd14181e7bc7ecc6344fef4f0cada35e8248510362048dd9626b473
  - verse_inventory.json fba584719e2e7bf6cad22c627a85d2f8a961074df67c24a71c6f88c6916801dc
  - web_greek_verse_check.json e20856aaf02defbdfe20ad5f07a8ccaea81a332411de4786f50522c43b14e3fc
  - rev_stage_report.json 80ab3c59b8e2c86d3a0f79dd526b3cb901e3bba4ac58306ef91adacca53e3628
  - pmarks_Rev.json 3f8a30213fe180780ddf3cbb63ac5cd8fa3862a6c0c4f4a981772682921c9a9b
  - web_greek_offset_map.json 95dd4263e5e1703489a4514382374a870361de095a6906899d215865225e8ef5
- Scratch generators kept durably, create-only, in Rev/p0_scripts/ (playbook v6, L-0126): port_stage.py,
  probe_rev.py, probe_fn.py, port_acs.py and append_cycle_state.py 2ace61e9d0f5 (ported from Romans' 2fed656ed74e; an
  absent receipts file reads as 0 lines; selftest 8/8). DISCLOSED: the first port_acs draft was a heredoc carrying
  backslashes, against the playbook v6 rule; it failed at its own anchor assert and wrote nothing; rewritten as a file.
- Gaps routed to the toolkit lanes and the strategy lane, not fixed here:
  - G1 (strategy, lane S): the 12:18 / 13:1 split. Whether the standing clause closes chapter 12's dragon narrative
    (SBLGNT numbering, third person) or opens chapter 13's beast vision (WEB and RP, first person), and how a row
    discloses the other reading.
  - G2 (strategy): the letters' RP mid-verse pilcrows before "Tade legei" (7 sites) and WEB's matching mid-verse
    marks: the commission formula and the speech sit in one verse.
  - G3 (strategy, toolkit): the 7:5-8 tribe list, with two RP mid-verse pilcrows per verse.
  - G4 (toolkit): a web: or rp: citation of 12:18 must fail; an sbl: citation of 12:18 is real; an sbl:13:1 citation
    for the standing clause cites the wrong verse.
  - G5 (strategy, review): RP and SBLGNT differ in 262 of 404 verses, far more than in any earlier NT book here; a row
    whose argument rests on wording must quote RP and disclose SBLGNT.
- Not yet run: a sandboxed selftest and mutation run of _build_pmarks_rev.py (Romans precedent; owed before the
  toolkit selfcheck).
- CURSOR: phase = REV_P0_STAGED. Next: rev_lib.py from rom_lib.py (semantic, by hand), selftest and mutation run;
  then the adapter, then the phase0_lanes machinery (D, T2, S, C1/C2, T1, T3, T4, K1/K2).

## 2026-12-09T06:24:56Z (clock) - toolkit base, launch machinery, D and T2 briefs (MEASURED)

This section covers receipts lines 1-2 (both pending: the D and T2 launch rows, written right after it by append_launch_row.py).

Toolkit base and launch machinery (MEASURED; all files LF, written create-only or through `_replace_inplace.py` after the pin guard said CLEAR):
- `Rev/tools/rev_lib.py` b1694c0ec9e54a23 (PROTECTED), hand-ported from rom_lib. Exception set: SBL_ONLY {12:18}, SBL_SPLIT_REMAINDER {13:1}; SBL_ABSENT and WEB_EMPTY empty, kept for API parity; LAST_VERSE[12] 17, SBL_LAST_VERSE[12] 18; TOTAL_VERSES 404, SBL_TOTAL_VERSES 405; REF refuses a preceding word character or dot. `--selftest` 30/30 GREEN. Mutation run (`p0_scripts/mutate_rev_lib.py`) 15/15 killed.
- `Rev/tools/_adapt_tools_rev.py` 7261edd8143011d3 (PROTECTED), ported from Rom's adapter 7f6aac6c297e. Pass 1 swaps rom_lib/ROM/Rom/rom in code tokens only; the residual scan flags Romans tokens and facts, John and 1 Corinthians facts, "identity", Daniel/Ezekiel/Hebrew lineage, and every ref past the face (NO SUCH VERSE; the sbl: face uses SBL_LAST_VERSE). `--install` verifies every tool before writing any. It imports `_adapt_tools_rev_spec` (T2 writes it). Sandboxed test `p0_scripts/test_adapter_rev.py`: 17 controls GREEN, 9/9 mutants killed.
- `Rev/rev_start_readiness.v1.json` 142543bb55a4e5c4 (11 prepared scrutiny targets; unmapped axes literature_type_difficulty and prophecy).
- Residual load with an empty spec (`p0_scripts/size_residuals.py`, in memory): T2 215 lines over fourteen tools; T1 294 (citation_sweep 83, _test_tools_rev 211); T3 229 (check_marks 110, normalize 12, suite 14, _test_marks_tools_rev 93). Rev and Rom tools unchanged by the run.
- `Rev/phase0_lanes/`: build_launch.py 2dc63f3230e628de (ported from Rom's a30f744149c9 by scratch generator port_build_launch.py: book swaps, line-range fixes measured on Rom's tools, the Revelation docstring and the zone/split/marks sentences derived at build time from web_greek_offset_map.json and pmarks_Rev.json); append_launch_row.py b6416040432ec890; append_landing_row.py 615dca7da5cccc33; _test_append_launch_row_entries.py dddea41e2689bb1c (3/3 GREEN). Builder and recorder carry the same eleven lanes (D T2 S T1 T3 C1 C2 T4 W0 K1 K2; E-87).
- Templates: BRIEF_D.template.md c44915a5969e411c (written new for Revelation: letter, vision, septet, hymnic, beatitude, catalogue and frame families; Revelation reading candidates; gaps G2, G3, G6, G7); BRIEF_T2.template.md dc7bfa6e312bb5dd (Romans' template with count-asserted fact fixes: 22 chapters, 404/405, the 12:18 ref rules, the measured 215-line residual load, Revelation fixtures).
- Slip, disclosed: the first D template said the standing clause is "the same words" in both witnesses; it is one clause in two wordings (RP first person, SBLGNT third). Caught before launch; fixed through `_replace_inplace.py` (pre-copy BRIEF_D.template.md.pre_389a9b516576); the unlaunched brief and message were set aside as BRIEF_D.md.unlaunched_57c3865bd5d0 and launch_message_D.txt.unlaunched_c008420d8279, never sent.
- New gaps this section opens (lane D measures them): G6, sigla outside U+2E00-2E03 in either Greek witness (orchestrator pre-count: 0 double brackets in SBLGNT); G7, formula hits inside the standing clause.

Briefs built (brief pin check MATCH, launch message check MATCH, gaps []):
- D: BRIEF_D.md c9e211fda536cc88, message abb43393f62ae814, 15 pins.
- T2: BRIEF_T2.md f9af6cccd486104b, message dab1abb9b303b01e, 33 pins.

Still owed: the sandboxed selftest and mutation run of `_build_pmarks_rev.py` (before T4); `_validate_strategy_rev.py` (before S); the S, C1, C2, T1, T3, T4, W0, K1 and K2 templates.

CURSOR: phase = REV_P0_D_T2_LAUNCHING. Next: launch rows for D and T2, then the two launches on claude-opus-5-5 (2 lanes in flight); while they run, the pmarks sandbox run and the strategy validator port.

## 2026-12-09T06:27:29Z (clock) - correction: OW-36 book list damaged by the port swap, caught at the gate (MEASURED)

This section covers receipts lines 1-2 (both still pending: the D and T2 launch rows; no lane has launched). It corrects the previous section's builder and message digests.

Slip, disclosed (near-miss, caught at the prelaunch gate, nothing sent):
- What: the ported MESSAGE told every lane that OW-36 covers "1 Corinthians, Rom, Revelation, Revelation, Hebrews and Matthew". The owner's option text (ledger OW-36) is "1 Corinthians, John, Romans, Revelation, Hebrews and Matthew". The prelaunch gate printed the damaged line; the D launch was held.
- Root cause: port_build_launch.py swaps the current book (Romans -> Revelation) and then the predecessor (John -> Romans) across the whole file. The one line where "John" and "Romans" were book names in a list, not predecessor and current book, was swapped too. `_launch_message_check.py` checks the preamble strings it knows (E-13, OW-11, E-19, OW-36 tags) but not the six names, so it returned MATCH.
- Counterfactual: every Revelation lane would have carried a false authority statement (John dropped, Revelation named twice) in the message that grants its authority. Scored on that blast radius, not on the luck of the catch.
- Sibling audit: every Romans source ported this session (build_launch.py, the three recorders, the T2 template; the D template is new text) was scanned for book lists (Revelation, Hebrews, Matthew, 1 Corinthians, "six books"). Only this line was damaged. The same swap generator ports the remaining nine templates; each will be scanned the same way before install.
- Fix: a count-asserted FIX entry restores the list, and the builder now refuses at load time unless MESSAGE carries the six names verbatim (blk_guard.txt). Adversarial test (scratch t_guard.py, AST slice of MESSAGE and the guard): intact list runs; two damaged lists refuse. GUARD TEST PASS.
- Installed through `_replace_inplace.py`: Rev/phase0_lanes/build_launch.py 2dc63f3230e628de -> 7e77f62bf0794491 (pre-copy build_launch.py.pre_2dc63f3230e6). The damaged messages were set aside unsent as launch_message_D.txt.unlaunched_badauth and launch_message_T2.txt.unlaunched_badauth.
- Preventive control proposed (campaign tool, not changed here): `_launch_message_check.py` should verify the OW-36 six-name list verbatim for every book it admits. Routed to the ledger as an E-candidate at the close; DAD learning-loop candidate (privacy-safe: a book-token swap altered an authority quotation; the gate's printed prompt caught it).
- Batched owner question (for the next owner-decision message, not sent alone): whether a persistent global prevention rule should be added that forbids book-token swaps over quoted authority text.

Rebuilt (briefs unchanged; brief pin check MATCH, launch message check MATCH, gaps []):
- D: BRIEF_D.md c9e211fda536cc88, message f7b0361c5337c5c6.
- T2: BRIEF_T2.md f9af6cccd486104b, message 98279f53285dc244.

CURSOR: phase = REV_P0_D_T2_LAUNCHING. Next: E-81 check, prelaunch gate last, launch D, then T2; launch rows after each.

## 2026-12-09T06:36:19Z (clock) - D and T2 running; marks selftest; strategy validator; S, C1, C2 templates (MEASURED)

This section covers receipts lines 1-2 (no row added since the two launch rows).

- Launched behind the E-62 gate (prelaunch_gate PASS as the last command before each Agent call; the prompt copied from its output), both on claude-opus-5-5, in the background:
  - line 1: rev_p0_device_inventory_a1#e1, brief c9e211fda536, message f7b0361c5337, launched 2026-12-09T06:27:29Z (date -u at the gate); receipts 8df5b8dcceef;
  - line 2: rev_p0_toolport_t2_a1#e1, brief f9af6cccd486, message 98279f53285d, launched 2026-12-09T06:28:01Z; receipts 7417a0b79e10. The T2 gate ran twice: the first run's output was filtered, so it was re-run in full to stay the last command and to copy the prompt whole (E-69).
- The marks-builder selftest owed since staging: p0_scripts/pmarks_selftest_rev.py 4db8c8cf3fa6 (ported from Rom's 27d780041878; each case in its own temp sandbox with the builder, staged inputs, greek_lib and the RP csvs; real trees fingerprinted). 16/16 on the first run (p0_scripts/pmarks_selftest_out.json ce35c1ba5e90): m0 reproduces pmarks_Rev.json and web_greek_offset_map.json byte for byte; m1-m14 each refused by its own assert (staged drift, the 12:18 set, 12:18 not SBL-only, divergent chapters, a crosswalk flag, stage-report empty markers, RP csv drift, a new mid-verse pilcrow at 4:1, the 7:5 multiplicity, RP/SBL ref sets, RP 13:1 head, SBLGNT 12:18, SBLGNT 13:1 head, WEB's 13:1 footnote); real trees unchanged. No builder gap found. The output JSON was captured from stdout with CRLF (88 CR) and normalised to LF at install.
- `_validate_strategy_rev.py` aa72df9044b8, ported from Rom's c69a43474c8e by p0_scripts/port_validator_rev.py 4322213cf4d5 (count-asserted; docstring head from blk_validator_head.txt). Changes: zone kinds sbl_only_verse and sbl_split_remainder (Romans' absent_in_sbl and web_empty_marker and John's pericope kind refused); readiness numbering lists checked against the offset map; the token arm inverted (web:/rp:Rev.12.18 unreal, sbl:Rev.12.18 real, sbl:Rev.12.19 unreal); predecessor_mentions counts Romans and no longer counts the bare word John, which names the seer in Revelation. Selftest 39/39 (p0_scripts/val_selftest.json c01d1e8f2293). Sandboxed real-input run (p0_scripts/sandbox_validator_rev.py 439a66458a6f) 18/18 (p0_scripts/sbx_val_out.json 129d96ebb931): ctx zones, 404 verses in 22 chapters, 11 targets and 3 kinds; readiness and offset-map mutants refused; a GREEN real-context plan; web:12:18, rp:12:18, sbl:12:19 and 22:22 tokens refused; the 13:1 zone required; a parent ending 12:18 refused; SP/Rev unchanged. That script expects the validator beside it (scratch layout).
- Templates installed create-only (pin guard CLEAR): BRIEF_S.template.md 0d8b7ad6b7f03bac (written new for Revelation: hardness 15/15 on five severe axes; five candidate shapes; the recapitulation question held as contested; hymn and epilogue voice extent; the 12:18/13:1 rules; the Romans strategy read as lines 1-108 then 109-253, matching its pin); BRIEF_C1.template.md 07fdb3fd36192728 and BRIEF_C2.template.md 683eb33b57d07b18 (Romans' with count-asserted fixes, p0_scripts/fix_C1.json 08fde4e5d9e6 and fix_C2.json fefd3c0521a3; C2's hardness range corrected to 258-290, matching its pin). Each scanned for book lists after the OW-36 slip: none. fix_C2.json was first written with CRLF by Path.write_text and normalised to LF before install.
- Generators installed in p0_scripts for re-runs: port_build_launch.py, port_rows.py, port_tpl.py, blk_doc.txt, blk_zone.txt, blk_guard.txt, t_guard.py, fix_T2.json.

Still owed in Phase 0: the T1, T3, T4, W0, K1 and K2 templates (T1/T3 after T2 lands, since they extend its spec); the D and T2 landings and installs.

CURSOR: phase = REV_P0_D_T2_RUNNING. Next: on each landing, the landing row, a builder re-run on the real inputs, install; then S (after D's inventory is installed), C1/C2 after S, and T1/T3 after T2.

## 2026-12-09T06:40:06Z (clock) - owner order OW-42: Fable mesh for Revelation; Fable probe PASS; retrofit plan (MEASURED)

This section covers receipts lines 1-2 (no row added; D and T2 still running).

Owner order OW-42 (relayed by local_f077ec81, 2026-12-09): Revelation runs on a Fable mesh. Fable lanes (Agent model "fable") are ARCHITECT (strategy, method changes), CHECKER (C1/C2, K1/K2, writer-part reviews, lenses, merged close lanes, and every Opus lane's output) and BOSS (every reconciliation, every accept or reject of a strategy, toolkit or writer part, every disputed finding; each ruling recorded with its receipt). Opus lanes do bounded build and writer work, always checked by Fable. The orchestrator never stands in for a Fable ruling. OW-19, OW-40, E-62, E-81, E-89 and the 3-lane cap hold. Supersedes OW-25 for Revelation only.
- Recorded: ledger OW-42 appended by `_guarded_md_append.py` after a scratch-copy check (copy and real append both 7fb6cb045cf1 -> 249fe5a1c8fb; the before digest equals the Romans session's REPORTED OW-41 digest). Draft kept as Rev/freeze/OW-42_draft.md. Next free number by a scan of every OW mention in the ledger, carriers and CYCLE_STATEs: 42.
- Fable probe: dispatched 2026-12-09T06:38:38Z, model "fable", message sha 9a365e95d6a7; answered "FABLE_PROBE_OK rev 2026-12-09", 0 tool uses, 942 ms, 56267 subagent tokens, no 429. Receipt Rev/fable_probe_receipts.jsonl line 1 (00750999accb). The completion block names no model: model_actual UNAVAILABLE beyond the request.
- Plan card (get_usage, 06:39Z, MEASURED): Ultra; Weekly · Fable 17%; Weekly · all models 23%; reset 2026-12-14T14:00Z. Gate: ask the owner before Fable would pass 80% before the close.
- The Romans park cursor exists (Rom CYCLE_STATE line 853, `- CURSOR: phase = ROM_PARKED_WRITER_WAVE_W7_NEXT`, reported by the parent); writes outside SP/Rev are allowed from now. Handed over: `m8_execution_efficiency.py --check-resume` fails on the old and new resume prompts (predates the park); diagnose and fix at the next Revelation carrier write, and record the cause.

Mesh retrofit plan (to do before the next launch; nothing launched under it yet):
1. D and T2 stay Opus build lanes (allowed by OW-42). On landing: landing row, builder re-run on the real inputs, then a Fable check of each before install counts as accepted (Fable BOSS accepts or rejects; the orchestrator does not).
2. The launch MESSAGE names "Every role runs on claude-opus-5-5, as a recorded grader_fallback (OW-25)". For Revelation it must name OW-42 and the lane's own model and role. Check what `campaign/_launch_message_check.py --book Rev` requires (it may require the OW-25 string) and extend it without weakening it; re-pin briefs as needed.
3. S becomes a Fable ARCHITECT lane: BRIEF_S.template.md's grader lines ("claude-opus-5-5 in the controlling role", grader_fallback) change to Fable. C1/C2 become Fable checkers (two blind Fable lanes, or one Fable and one Opus lane); their reconciliation is a Fable BOSS lane, not the orchestrator. K1/K2 likewise, with a Fable BOSS reconcile. T1, T3, T4 and W0 stay Opus build lanes, each checked by Fable.
4. Builder and recorder need a per-lane model field (fable or opus) and the recorder's model field must stop hard-coding claude-opus-5-5; add BOSS lane kinds (strategy reconcile, toolkit reconcile, D/T2 acceptance). Builder and recorder must agree (E-87).
5. Every round report carries the Fable weekly percentage.

CURSOR: phase = REV_P0_D_T2_RUNNING_MESH_RETROFIT_NEXT. Next: on each D/T2 landing, the landing row and builder re-run; meanwhile the mesh retrofit (items 2-4), then a Fable acceptance check of D and T2, then S on Fable.

## 2026-12-09T06:49:18Z (clock) - lane D landed and re-run on the real inputs; acceptance waits on Fable (MEASURED)

This section covers receipts lines 1-3 (line 3: the D landing row; T2 still running).

Lane D landed (rev_p0_device_inventory_a1#e1; agent a1109e93f8ad738b4; 39 tool calls, 296044 subagent tokens, 1230826 ms; model_actual UNAVAILABLE):
- Outputs in scratch lane_D: build/_build_device_inventory_rev.py 33f8941cf8a1, build/rev_device_inventory.json d8bd8e1851f7, final_message.md 8e54a5edb5c9, report.json c1af60d76dbb (output_sha256 equals final_message.md), delta_01_final.json. All LF.
- Lane's own checks: 23 self-assertions and 13 selftest cases PASS; two runs byte-identical. REPORTED findings: 101 formulae kept (zeros included); 39 families with RP-derived *_PAIRS; SBLGNT-only pairs only in VISION (6:2, 6:5, 6:8) and PANTOKRATOR_TITLE (19:6); split_zone_hits empty (no formula hits the standing clause); DEVICE_NO_ONSET []; 17 families pass Romans' mechanical claim-arm test (the port lane decides); Romans' eight claim forms score 0/0. Seal formula needs hote/hotan/hoti (RP 6:1 hoti, SBLGNT 8:1 hotan). Reading candidates all hit except 10:11 and 17:15 (three of the four nation nouns; no phyle); 2:5 extra (RP only). G2: in all seven letters the RP mid-verse pilcrow sits at the start of Tade legei, after the commission formula (offset reading INFERRED by the lane: offsets reduced by earlier pilcrows in the verse); a verse pair cannot say which side a unit opens on. G3: per-verse counts, no formula hits 7:5-8. G6: zero other signs or brackets. G7: no hit in the clause. WEB footnote wording is not in Rev_web_clean.txt (only [fn] markers).
- Orchestrator re-run on the real SP/Rev inputs (`--root SP/Rev --out scratch rerun_D`): inventory d8bd8e1851f7 byte for byte; `--root SP/Rev --selftest` PASS (without --root the selftest looks for tools beside the builder and fails: a usage fact, not a defect); SP/Rev fingerprint unchanged.
- E-19: the lane self-reported os.path.exists on two of its own OUT files (OUT only; no SP access). Recorded, not excused.
- Not installed. Under OW-42 a Fable lane accepts or rejects D's builder and inventory before install; the orchestrator does not.

CURSOR: phase = REV_P0_D_LANDED_T2_RUNNING_MESH_RETROFIT_NEXT. Next: the mesh retrofit (MESSAGE names OW-42 and the lane's model; `_launch_message_check.py` needs no OW-25 string, MEASURED: its OW36 set is the E-13 NT preamble, AUTHORITY (OW-36, the owner's answer and the authorization_ref; tighten it with the six-name list and a Revelation OW-42 line); per-lane model in builder and recorder; Fable lane kinds for acceptance and reconciliation), then a Fable acceptance lane for D (and for T2 when it lands), then S on Fable.

## 2026-12-09T06:53:29Z (clock) - mesh retrofit step 1; Fable check lanes DA1 and DA2 on lane D launched (MEASURED)

This section covers receipts lines 1-5 (line 4: DA1 launch; line 5: DA2 launch; file sha after line 5 8bac5f1b8a8823f3237f6347ec9f56976c44e62a5f11bfed0334ac1288d3c736).

Mesh retrofit, step 1 (OW-42), at the parent's request to fill free slots:
- build_launch.py 7e77f62bf079 -> 3593dec9d994 and append_launch_row.py b6416040432e -> a62d29f5d197, both by `_replace_inplace.py` (pre-copies kept). Generator: scratch retrofit_mesh.py with blk_mesh_builder.txt and blk_mesh_recorder.txt (count-asserted edits). Changes:
  - The MESSAGE's model sentence is per lane (`{model_line}`). Default OPUS_LINE names the lane as Opus build work checked by Fable under OW-42. FABLE_CHECK_LINE names a blind Fable CHECKER under OW-42, superseding OW-25 for this book, with a Fable BOSS ruling. The old line "Every role runs on claude-opus-5-5, as a recorded grader_fallback (OW-25)" is gone from new messages; already-sent D/T2 messages keep it (they were launched under OW-25).
  - New lanes DA1 and DA2 in both tools (13 attempts each, builder and recorder agree; E-87). The recorder's model field is per lane (`MODEL`, default claude-opus-5-5; DA1/DA2 "claude-fable-5-2 (Agent model 'fable')") and the orders string adds "; OW-42 Fable mesh" for Fable lanes.
  - Recorder tests 3/3 GREEN after the change. The OW-36 six-name guard still holds (both messages carry the exact list; the launch check MATCH).
- Landed copies of lane D's outputs installed create-only at Rev/phase0_landed/D: _build_device_inventory_rev.py 33f8941cf8a1, rev_device_inventory.json d8bd8e1851f7, report.json c1af60d76dbb. These are the pinned objects of the check, not an install of accepted work.
- Templates create-only: BRIEF_DA1.template.md 0aa200745bc1 (by the bytes: re-run the builder, re-measure every figure with scripts written blind to the builder, test every report claim); BRIEF_DA2.template.md 6ff984066962 (by the code: BRIEF_D clause by clause, checks that cannot fail, hard rules: final sigma, critical signs in spans, pilcrow offsets, zones, word bounds, zero-score formulae).
- Briefs BRIEF_DA1.md 168b2c3df931, BRIEF_DA2.md df7e561816c0; messages 6f41716bfe27 and a37dd8c56678 (differ only in the BRIEF and EFFICIENCY-OUT lines). Both brief_pin_check and launch_message_check MATCH; E-81: 3 lines, 2 launched, 1 landed, in flight T2 only; prelaunch gate PASS run last before each Agent call.
- Launched on Agent model "fable": DA1 agent a2df6ff646574ff8f at 2026-12-09T06:52:31Z; DA2 agent a4d85607f6442cd18 at 06:52:55Z. In flight: T2, DA1, DA2 (3, the cap).

Still owed in the retrofit: S as a Fable ARCHITECT lane (its template still names Opus), C1/C2 and K1/K2 as Fable checkers, a Fable BOSS lane kind (the D ruling first, after DA1 and DA2 land), the six-name check in `_launch_message_check.py` (shared tool; a tightening).

CURSOR: phase = REV_P0_DA1_DA2_T2_RUNNING. Next: when DA1 and DA2 land, a Fable BOSS lane rules on lane D; when T2 lands, record it, re-run its stage on the real inputs and give it its own pair of Fable checks (the parent's order: do not hold D to batch).

## 2026-12-09T06:58:57Z (clock) - lane T2 landed and re-run on the real inputs; DB, TA1, TA2 lanes added; TA1 launched (MEASURED)

This section covers receipts lines 1-7 (line 6: T2 landing; line 7: TA1 launch; file sha after line 7 4f1889ee3a364b1b802c2ee06bddb777bcb7c462204432b7bea7f68f49de1391).

Lane T2 landed (rev_p0_toolport_t2_a1#e1; agent a55fdb07adc63bc41; 57 tool calls, 348073 subagent tokens, 1602633 ms; model_actual UNAVAILABLE):
- REPORTED by the lane: spec 8a1cd531e088 (105 SUBS, 83 KEEP); 14 tools staged, 9 token-portable and 5 with a logic change (check_refs_mirror reads `sbl:` refs on SBLGNT's own face; check_tiling refuses a span whose end names no WEB verse; cap_sweep 22 chapters / 404 verses; check_register's witness file-name regex; _audit_book_token_transform's predecessor Rom and token pattern); stage 4 residual 0; 7/8 self-test flags PASS (check_brief_vs_suite 2/6 fail: Rev/tools/run_validator_suite.py not yet ported); 57 synthetic rows and 14 zone cases as expected; rev_lib parity complete, no SBL_ABSENT/WEB_EMPTY use; ngram7 tested on a synthetic inventory. Adapter finding (low): a KEEP that exempts a missing-verse ref is tool-wide, not line-scoped (proposed fix: `and k in line` in residual_of). E-19 slip self-reported: one os.path.exists on its own OUT output file in run 1.
- Orchestrator re-run on the real SP inputs (MEASURED): the 24 pins whose use line says copy were mirrored from SP to scratch rerun_T2 with the landed spec; `_adapt_tools_rev.py --stage` from the mirror: residual 0, the tool table equals the landed adapter_report's, 14/14 staged files byte-identical to the landed stage. report.json output_sha256 equals final_message.md. adapter_report.json is a CRLF stdout capture (raw CR count recorded in the landing row); its digest is recorded on LF-normalized bytes (E-73), and the landed copy is stored LF-normalized (4671dd1faceb).
- `_audit_book_token_transform.py` not yet run: it compares SP/Rev/tools against SP/Rom/tools, so it runs after install.
- Not installed. Landed copies at Rev/phase0_landed/T2 (spec, stage/14 tools, adapter_report.json LF, report.json, final_message.md), create-only.

Mesh lanes added (builder 3593dec9d994 -> ea97ac4336f9 -> 41f3f48adde1; recorder a62d29f5d197 -> c76e58841d11 -> e4eaccab2fbb; both by _replace_inplace; generator scratch retrofit_add_lanes.py with block files; 16 attempts each, agree; recorder tests 3/3 GREEN after each):
- DB: the Fable BOSS ruling on lane D (template d08d6378d11d): rules ACCEPT, ACCEPT_WITH_CORRECTIONS or REJECT_FIXUP from DA1 and DA2, measuring disputed points itself, judging the check lanes' coverage. Its pins include Rev/phase0_landed/DA1 and DA2 outputs, installed when those lanes land.
- TA1 (template 0be88f6328c9; by running: own mirror, re-stage, byte compare, self-tests, its own adversarial rows written blind to T2's, ngram7 on the landed D inventory, a predecessor-fact scan) and TA2 (template 54c2f5b12330; by the code: BRIEF_T2 clause by clause, each SUB, KEEP, class and logic change against the Romans sources, the adapter finding, suite notes).
- TA1 launched on Agent model "fable": agent a305be3a84439ba11 at 2026-12-09T06:58:18Z (brief a35c65ef58a5, message 81ea961230ff; E-81 6 lines, in flight DA1 and DA2; gate PASS last). TA2 built (brief 7345524fed67, message 8ede090c6467; both checks MATCH) and waits for a free slot, per the parent's order to give T2 its own pair without holding D.

CURSOR: phase = REV_P0_DA1_DA2_TA1_RUNNING_TA2_BUILT. Next: the first slot that frees launches TA2 (E-81, gate last); DA1 and DA2 landed -> landing rows, copies to Rev/phase0_landed/DA1|DA2, then DB on Fable; TA1 and TA2 landed -> a TB boss lane (template still to write).

## 2026-12-09T07:07:03Z (clock) - DA1 and DA2 landed; DB launched; INCIDENT: orchestrator-made brief digest in the TA2 prompt, contained and controlled; TA2 #e2 launched; check-resume cause (MEASURED)

This section covers receipts lines 1-13 (8: DA1 landing; 9: DA2 landing; 10: TA2 #e1 launch; 11: TA2 #e1 stop; 12: DB launch; 13: TA2 #e2 launch; file sha after line 13 a40d772180920040d424845b1422481752784a124d1cc167a97b6afed90b215b).

Check lanes on lane D landed (both Fable, blind):
- DA1 (bytes; agent a2df6ff646574ff8f; 34 tool calls): not_fit on ONE DEFECT. reading_candidates[69] (Rev.5.9) web_slice carries the stage file's poetry marker ` |q2 `; web_quote_found is False with it and True without; nothing else depends on it. Every other figure, list, pair and constant reproduced by its own scripts; its builder re-run gave d8bd8e1851f7. Outputs: d_check_da1.json c76f86b44f56, final_message.md 096b4c01d9e5.
- DA2 (code; agent a4d85607f6442cd18; 21 tool calls): not_fit on four DEFECTS of form, no figure wrong. D1: the count-equals-list-length assertion (builder line 967) cannot fail. D2: seven more self-assertions cannot fail (judgement). D3/D4: logic_changes falsely say STOPS and U+E000 are written as escapes. 33 clauses: 30 met, 3 partial. A patched copy with D1/D3/D4 writes a byte-identical inventory. Latent: a clause hit in SBLGNT wording only would sit only in split_zone_hits. Could not verify OW-42 (the message gave only the OW-36 ledger range). Outputs: d_check_da2.json 548f680761ac, final_message.md d4230623ecac, corrections.json d4c806e50c16.
- Landed copies at Rev/phase0_landed/DA1 and DA2 (create-only). DB (Fable BOSS on lane D) launched: agent ace57658ab7fbd27b at 2026-12-09T07:05:47Z (brief 47ca672038a9, message e04279150174).

INCIDENT (orchestrator mistake, 2026-12-09T07:02Z; disclosed, contained, controlled):
- What: the TA2 #e1 prompt (agent ae6ad0144602eab26) was not copied from the gate's PROMPT block. I printed only the GATE line and a 16-character prefix of the brief digest, composed the prompt by hand from the TA1 prompt, and typed a full digest whose last 48 hex characters I made up (sent 7345524fed674587b5fa5d8d...; file 7345524fed674587fba9fc0a...). The gate had passed on the message FILE, which was correct; the gate cannot see what is pasted into the Agent call.
- Contained by design: the lane verified the digest first, hard-stopped, read no brief, wrote nothing (1 tool call, 64000 subagent tokens). No file, receipt or state changed through it. Observed impact: one wasted Fable dispatch. Counterfactual: a made-up value in a launch prompt is a fabricated identity; in a receipt or a ledger it would be a provenance falsehood (OW-18). Severity scored on the counterfactual: major near-miss.
- Root cause: composing a launch prompt from memory instead of copying the gate's output, plus a habit of truncating digests in command output (cut -c1-16) that left only a prefix on screen. Same family as E-62 (launch text drift) and E-69 (gate must be last).
- Sibling audit (MEASURED where possible): every other prompt this session was pasted from a printed full digest: D, T2 and DA1 reported their brief digest matched; DA2 and TA1 passed brief verification (DA2 landed; TA1 still running past its first step). Only TA2 #e1 was affected.
- Controls installed: (1) Rev/phase0_lanes/p0_gate.py 2a373880b914: runs the E-62 gate and prints the prompt IN FULL between =====SEND===== markers only on PASS, after checking the gate's block equals the message file and every BRIEF digest equals the file on disk; prints nothing on FAIL. Adversarial test: a copy of the TA2 message carrying the made-up digest -> REFUSED, no SEND block (exit 1); positive test on TA1's message -> block equals the file. DB and TA2 #e2 were both launched by pasting its SEND block whole. (2) build_launch.py STOPS gained STOPPED_ON_BRIEF_DIGEST_MISMATCH, so a relaunch names its cause. (3) append_launch_row.py gained --sent-differs: the TA2 #e1 launch row records sent_prompt_matches_message false with both digests and the reconstructed sent text (scratch sent_TA2_e1_reconstructed.txt 06a5bb0cf14a, INFERRED as the gated file with the digest swapped). Builder 56f34c306ab5 -> e38b420d3119, recorder 79cbe927f9d6 -> a32befcb3430, by _replace_inplace; recorder tests 3/3 GREEN.
- TA2 relaunched as #e2: agent af20e0152e222d33e at 2026-12-09T07:06:07Z (brief BRIEF_TA2_e2.md 7595c8e859a4, message b9a8ca8df8d8). Fable lines now give OW-42's ledger range (lines 3974-4012) so a lane can verify it (DA2's gap).
- Owed: an E-candidate in the ledger at the close; a DAD learning-loop candidate (major near-miss); the owner's answer on a global prevention rule (asked through the parent).

`--check-resume` (handed over by the parent), cause FOUND (MEASURED): `m8_execution_efficiency.py --check-resume` requires the resume prompt to contain the exact resume block, which pins marathon_progress.yaml by digest. RESUME_PROMPT_CURRENT.md pins 10c70cf5159249da, the marathon_progress.yaml of the Daniel close (0cc796b4, 2026-10-13); the file has been 138135f84387ded9 since the John close (c05f391f, 2026-12-07; unchanged since, git status clean for it). The block was carried forward by copy at the 1Cor and John closes and the Romans park instead of being regenerated with `--resume-block`. Fix at the next Revelation carrier write: splice in the `--resume-block` output and run `--check-resume` to PASS (and add that run to the carrier-write step). The tool itself is not wrong.

CURSOR: phase = REV_P0_TA1_DB_TA2E2_RUNNING. Next: DB ruling -> apply it (guarded edits of the builder if ruled, re-run on the real inputs, install D at SP/Rev) -> S on Fable; TA1 and TA2 #e2 landed -> TB boss (template ready in scratch tpl_TB.md; builder entry still to add).

## 2026-12-09T07:15:19Z (clock) - TA1 landed; DB ruled ACCEPT_WITH_CORRECTIONS, applied and verified, lane D installed; S launched on Fable (MEASURED)

This section covers receipts lines 1-16 (14: TA1 landing; 15: DB landing; 16: S launch; file sha after line 16 e3cc9c3ee8d6e5e40f21441511b0df720df7384783592180859d4c0fa73d9dab).

TA1 landed (Fable, by running; agent a305be3a84439ba11; 35 tool calls): not_fit on ten DEFECTS. D1 check_tiling still clamps an rp:-prefixed span to 12:18 or 22:25 (T2's logic change incomplete; exact spec correction). D4 an unmirrored sbl:Rev.12.18 is always far-side (T2's disclosed design). Eight inherited from unchanged Romans lines: D2 check_tiling --range clamp; D3 check_refs_mirror reads Rev.12.17-13.1 as a dotted-list member; D5 check_role_tokens refuses sbl:Rev.12.18 as an anchor and calls 12.17/12.18 not adjacent; D6 KeyError outside the book; D7 check_atomic_isolation crashes on single-verse or web:-prefixed spans; D8 sweep --web false zero across [fn] markers and apostrophes (13:1 "Then I stood on the sand"); D9 ngram7 does not strip bare Rev.C.V; D10 check_universals dampener knows nfd, not nfc. Stage 14/14 byte-identical, residual 0; 322 adversarial runs, 23 unexpected. Outputs t2_check_ta1.json 5354610fb048, final_message.md a6a7f9554f82; copies at Rev/phase0_landed/TA1. For the TB ruling.

DB landed (Fable BOSS on lane D; agent ace57658ab7fbd27b; 40 tool calls): RULING ACCEPT_WITH_CORRECTIONS, no fix-up round. 17 items: 6 UPHELD, 10 DISMISSED, 1 ROUTED_TO_END_REVIEW (formula set, family roles, web_triggers, claim-arm families). Seven exact edits E1-E7 (web_slice strips continuation markers; the WEB-quotation assertion tests each quotation in its own verse and now fails on the landed defect; an independent bounded recount; STOPS and GLUE written as escapes; self_assertions gain kind test/construction_invariant; produced_by gains corrected_by). Outputs d_ruling_db.json d20f875634b7, corrections.json 1fcc952f1e8c; copies at Rev/phase0_landed/DB.
- Applied by the orchestrator (MEASURED): the 7 edits count-asserted (each find once) on Rev/phase0_landed/D/_build_device_inventory_rev.py -> bd2d0af9ac53, exactly the ruled digest and byte-equal to DB's corrected copy; re-run on the real inputs (`--root SP/Rev`): exit 0, 23 PASS, inventory 639dc5e5a783, exactly the ruled digest; `--selftest` 13/13.
- INSTALLED create-only: SP/Rev/_build_device_inventory_rev.py bd2d0af9ac53f1a7 and SP/Rev/rev_device_inventory.json 639dc5e5a78310dc. Lane D is accepted under the Fable ruling (OW-42); the orchestrator did not rule.
- Carried to the citation_sweep port (T1) brief, per DB: read split_zone_hits beside the pair lists; the 7:5-8 pilcrow offsets are pre-removal coordinates; [fn] stays in WEB slices; confirm rom_key_crosswalk against Romans' own files (tier REPORTED until then).
- DB and DA2 could not verify OW-42 because the COMMON ledger pin allowed only lines 3412-3434. Fixed: the pin now reads "READ lines 3412-3434 and 3974-4012 only" (builder e38b420d3119 -> 4d3437809396 with TB, -> 316a3767eab3; _replace_inplace).

TB added to builder and recorder (17 attempts each, agree; recorder tests 3/3; template BRIEF_TB.template.md 6443ac78fcf7). It waits for TA2 #e2.

S launched on Agent model "fable" as the ARCHITECT: agent abeaf99195b9cb949 at 2026-12-09T07:14:37Z (brief fce14f83feaa, message 615adf3042c3; E-81: 15 lines, in flight TA2 #e2; p0_gate PASS, SEND block pasted whole). BRIEF_S.md names no Opus role and no grader_fallback; it pins the installed inventory.

Fable weekly usage (get_usage 07:09Z): 20% (17% at 06:39Z). All models 25%. Reset 2026-12-14T14:00Z.

CURSOR: phase = REV_P0_S_TA2E2_RUNNING. Next: TA2 #e2 lands -> landing row, copies to Rev/phase0_landed/TA2, TB on Fable; S lands -> landing row, validator re-run on the real inputs, then C1 and C2 (blind Fable checkers) and an SB boss lane (template and builder entry to write).

## 2026-12-09T07:19:59Z (clock) - TA2 #e2 landed; SB lane added; TB launched on Fable (MEASURED)

This section covers receipts lines 1-18 (17: TA2 #e2 landing; 18: TB launch).

TA2 #e2 landed (Fable, by the code; agent af20e0152e222d33e; 40 tool calls): not_fit on three low DEFECTS. D1 check_tiling's new refusal skips rp:/sbl:-prefixed spans (exact spec correction; the same defect TA1 found as its D1, reached by a different method). D2 check_refs_mirror labels an unmirrored sbl:Rev.12.16-12.18 with a bare Rev.12.18 (exact spec correction). D3 check_role_tokens' DEVICE_WORD regex is not inert in Revelation (son of man, hand, mark) and gates :interior annotations (judgement). It reproduced all 14 staged files from the Romans sources by its own re-implementation of pass 1; fixtures equal witness bytes; classes agreed; adapter finding real, inherited from Romans, the one-line fix right. Outputs t2_check_ta2.json 434164741054, final_message.md b865441ec4e0; copies at Rev/phase0_landed/TA2.

SB (Fable BOSS on the strategy) added to builder and recorder (builder 316a3767eab3 -> d92c49793998, recorder 70ccdf743df2 -> f7afceb7a083; 18 attempts each, agree; tests 3/3; template BRIEF_SB.template.md 4e9b0bd67509). Its pins name Rev/phase0_landed/C1 and C2, installed when those lanes land.

TB launched on Agent model "fable" as the BOSS on lane T2: agent acbf0d641f8c0028c at 2026-12-09T07:19:34Z (brief 7f15df6252ef, message 2daa1b529c46; E-81: 17 lines, in flight S; p0_gate PASS, SEND block pasted whole).

CURSOR: phase = REV_P0_S_TB_RUNNING. Next: TB ruling -> apply to the spec (and the adapter if ruled) by guarded edit, re-stage from SP, re-run self-tests, install the 14 tools with --install, run _audit_book_token_transform.py; S lands -> landing row, validator re-run on the real inputs, install the candidate under Rev/strategy_candidate, then C1 and C2 on Fable.

## 2026-12-09T07:37:17Z (clock) - S landed (validator GREEN), C1 and C2 launched; TB ruled ACCEPT_WITH_CORRECTIONS, applied and verified, lane T2 installed (MEASURED)

This section covers receipts lines 1-22 (19: S landing; 20: C1 launch; 21: C2 launch; 22: TB landing; file sha after line 22 30a0a7c876b11248b024efc8bf1699f9807bd165deac17808683c51b965e84af).

S landed (Fable ARCHITECT; agent abeaf99195b9cb949; 33 tool calls): candidate strategy, a one-level formula-keyed spine of 38 parents with no cycle layer; transition passages 8:1-8:5, 11:15-11:19, 15:1-15:8 and 22:6-22:9 as their own parents; series membership travels with rows; 10 parts tile 404 WEB verses with 28 disclosed internal parent seams; seam grades A10 B18 C9; the standing clause is not placed (seam 12:17/13:1 graded C; the row holding 13:1 must disclose sbl:Rev.12.18); lens count 3 (the CROSS_BOOK third counts only if closed OT corpora are pinned; assumed, unchecked); 15 items for the Fable end review. Orchestrator re-run of SP/Rev/_validate_strategy_rev.py on the landed files: GREEN, 0 problems, 38 parents, 10 parts, 28 straddles, 0 off-face lines, 0 unreal refs, 4 predecessor mentions. Installed create-only as the CANDIDATE (not accepted): Rev/strategy_candidate/book_strategy_Rev.a1.md ffd0273ba0b4, strategy_plan_Rev.a1.json 7a37f38daff2, report_S.a1.json, final_message_S.a1.md.
- S's upward Phase 0 defects (8), open: rev_start_readiness.v1.json and campaign/grader_models.v1.json still say every role runs on Opus (stale against OW-42; grader_models is a shared carrier, so a change needs care); the inventory lacks a speech-introduction/hode family and no hymn family hits 12:10-12:12; some family role labels misfit measured positions; the WEB 13:1 footnote wording is pinned nowhere; the validator does not read book, cal_no_onset or for_fable_end_review; the pre-writer obligation list was not pinned to S; hardness claims refined.

C1 (bytes and architecture) and C2 (text first) launched on Fable, blind: C1 agent aa2d19c12b416e7e5 at 2026-12-09T07:34:35Z (brief 720ddaeecbff, message c46ce1c1db2d); C2 agent a083acaf525dea8e6 at 07:34:55Z (brief a2f97a7403b3, message 0ef3cbafbd1a). p0_gate PASS last before each; SEND blocks pasted whole.

TB landed (Fable BOSS on T2; agent acbf0d641f8c0028c; 47 tool calls, over its ~40 budget, disclosed): RULING ACCEPT_WITH_CORRECTIONS, no fix-up round. 27 items, 16 UPHELD, 9 DISMISSED, 2 routed to the end review; all 13 lane findings stand. 17 spec edits (K1-K11b) -> spec 1fc1fd5b52d1; adapter finding UPHELD (line-local KEEP exemption plus docstring). Three items carried forward to the spec-extension lane (T1/T3), gated at the K1/K2 review: role-token polarity for sbl:Rev.12.18 on SBLGNT's own order; Revelation's DEVICE_WORD vocabulary from the accepted inventory; citation_sweep refusing a range end that names no verse.
- Applied and verified (MEASURED): scratch apply_TB.py applied the 17 spec edits count-asserted to the landed spec -> 1fc1fd5b52d1 exactly, equal to TB's copy; the 2 adapter edits -> adapter 0ea90506dcb5. Re-stage from a mirror of the real SP inputs: residual 0, all 14 staged digests equal TB's expected digests (check_refs_mirror, which TB only predicted, now measured equal).
- INSTALLED: Rev/tools/_adapt_tools_rev.py 7261edd81430 -> 0ea90506dcb5518c (_replace_inplace; pre-copy kept); Rev/tools/_adapt_tools_rev_spec.py 1fc1fd5b52d1 (create-only); stage from SP: residual 0, identical to the mirror stage; --install: 14/14 tools in Rev/tools equal the stage.
- In place (MEASURED): check_web_quotes --selftest PASS and --a6-selftest 7/7; check_refs_mirror --a4-selftest 66/66; check_universals, check_register, check_role_tokens, check_placeholders --selftest PASS; check_brief_vs_suite --selftest exit 1, failed cases foreign_pass and foreign_fail, the deferred pair T2, TA1 and TB name (Rev/tools/run_validator_suite.py not yet ported); re-run after the suite port. _audit_book_token_transform.py (run by the orchestrator, as no lane may): 15 files, 260 source token lines, 260 changed, 0 kept verbatim, 0 unpaired, 0 authored-not-ported.
- Lane T2 is accepted under the Fable ruling (OW-42); the orchestrator did not rule.

Owed for the T1 brief (citation_sweep port and the Greek-bound spec extension), from DB and TB: read split_zone_hits beside the pair lists; the 7:5-8 pilcrow offsets are pre-removal coordinates; [fn] stays in WEB slices; confirm rom_key_crosswalk against Romans' files; the three TB carry-forward items above; the adapter digest is now 0ea90506dcb5518c.

CURSOR: phase = REV_P0_C1_C2_RUNNING. Next: C1 and C2 land -> landing rows, copies to Rev/phase0_landed/C1|C2, SB on Fable; meanwhile write the T1 template (a rewrite, not a token swap: the swapped Romans text carries John's facts and Romans' zone rules) and launch T1 as an Opus build lane when a slot frees.

## 2026-12-09T07:38:29Z (clock) - planning note: T1 brief design and saved facts (pre-compaction)

This section covers receipts lines 1-22 (no row added: a planning note for the T1 brief, written before the context compacts).

T1 brief design (the citation_sweep port and the Greek-bound spec extension; an Opus build lane, checked by two blind Fable lanes and a Fable BOSS ruling under OW-42):
- Facts measured for it are saved in scratch rev_p0/t1_facts.txt (adapter docstring rules incl. the TB line-local KEEP exemption and --extra-spec/RENAME; rev_lib names: SBL_ONLY, SBL_SPLIT_REMAINDER, SBL_LAST_VERSE, sbl_prints, web_to_greek, greek_to_web, web_quote_found, plus legacy names SBL_ABSENT, WEB_EMPTY, MT_*, PSALM_RULES, SPLIT_MT still defined; inventory keys incl. citation_sweep_constants with 39 *_PAIRS / *_SBL_ONLY_PAIRS families, DEVICE_NO_ONSET and its statement, rom_key_crosswalk; Romans' sweep: 904 lines, DEVICE_CLAIM_FAMILIES = tuple(DEVICE_CLAIM_RX), DEVICE_NO_ONSET from the inventory, SBL_ABSENT/WEB_EMPTY referenced 6 times).
- The swapped Romans T1 template is NOT usable as is: its "what this pass is" section (lines 9-153) states John's facts as Romans' (879/878 verses, 21 chapters, the pericope) after the double swap, and Romans' zones (14:24-26, SBL_ABSENT, WEB_EMPTY). Rewrite that section for Revelation; reuse the later sections with fixes.
- `--extra-spec` refuses any tool the base spec already adapts, so TB's carry-forward items on check_role_tokens (sbl:Rev.12.18 role-token polarity on SBLGNT's own order; Revelation DEVICE_WORD vocabulary from the accepted inventory) cannot ride in T1's extra spec: the lane proposes them as exact base-spec amendments (find/replace on Rev/tools/_adapt_tools_rev_spec.py) for the BOSS lane to rule and the orchestrator to apply and re-stage. TB's third item (citation_sweep refusing a range end that names no verse) is in T1's own extra spec.
- Carry from DB: read split_zone_hits beside the pair lists; 7:5-8 pilcrow offsets are pre-removal; [fn] stays in WEB slices; confirm rom_key_crosswalk against Romans' own files.
- Check the T1 pin `Rom/tools/TOOLKIT.md READ lines 45-109 only` against Romans' TOOLKIT headings before building (ported from a John-era range).
- After T1: TA-style check pair (by running, by the code) and a boss lane, as for T2; T3 follows the same pattern.

CURSOR: phase = REV_P0_C1_C2_RUNNING (unchanged). Next: write BRIEF_T1.template.md (and its check pair and boss entries); launch T1 when written; C1/C2 landed -> SB.

## 2026-12-09T07:42:28Z (clock) - T1 launched (Opus build lane; brief written fresh, facts measured first)

This section covers receipts lines 1-23 (23: T1 launch; file sha after line 23 82894691e893383c9e14c9bcd98d99ecd83d7cb3d5d22559a763cfe377dfcfca).

T1 (citation_sweep port and its test; an Opus build lane under OW-42) launched: agent ab920adf9bd3de94a at 2026-12-09T07:42:00Z, brief dc7459a87ed9, message 33891df7f0b5; p0_gate PASS last; SEND block pasted whole. In flight: C1, C2, T1 (3 of 3).
- BRIEF_T1.template.md written fresh for Revelation (not a token swap of Romans'): every Revelation fact in it was measured first (inventory: 39 families; SBLGNT-only pairs only VISION 6:2/6:5/6:8 and PANTOKRATOR_TITLE 19:6; DEVICE_NO_ONSET []; split_zone_hits {}; Romans' eight claim-family forms count 0 in RP and SBLGNT; 17 claim_arm_candidates_measured_clean; family list from family_members per consumer_keys_absent_in_rev; Romans' sweep names SBL_ABSENT 3 times and WEB_EMPTY 3 times). Three unmeasured statements in the first draft (a Romans verse count, a critical-sign count, a "six references" count) were removed or replaced by measured values before install. The stage command follows the adapter pin's use line (run in place from cwd SP, --extra-spec OUT\spec_t1.py), not a mirror.
- Scope from the TB ruling: I19 (the sweep refuses a range end that names no verse) and I13 (DEVICE_WORD in check_role_tokens from the accepted inventory) are T1's; I13 is a base-spec tool, which --extra-spec refuses, so T1 proposes exact base_spec_amendments and reports the sha256 of its mirror-edited check_role_tokens.py; the orchestrator applies, re-stages and must get that digest. I06 (role-token polarity for sbl:Rev.12.18) needs the accepted strategy's seam wording, so it waits for SB.
- build_launch.py d92c49793998 -> ec68ff2b045d2241 (_replace_inplace; one pin added to T1: Rev/tools/check_role_tokens.py, mirror copy only). brief_pin_check and launch_message_check MATCH.

CURSOR: phase = REV_P0_C1_C2_T1_RUNNING. Next: C1 and C2 land -> landing rows, copies to Rev/phase0_landed/C1|C2, SB on Fable (its pins read phase0_landed/C1|C2). T1 lands -> landing row, a two-lane blind Fable check (by running, by the code) and a Fable BOSS, as for T2 (templates still to write: model them on TA1/TA2/TB); then T3. Fable weekly %: re-measure at the next round report.

## 2026-12-09T07:48:25Z (clock) - C1 landed (not_fit, 11 defects); C1-brief Romans carry-over found, contained and gated in p0_gate (MEASURED)

This section covers receipts lines 1-24 (24: C1 landing; file sha after line 24 ea9faa0771ea5b711a5326b509f1779b3a78b71193b856a74f88a10111071658).

C1 landed (blind Fable CHECKER on the strategy, by the bytes; agent aa2d19c12b416e7e5; 37 tool calls): verdict not_fit, 11 DEFECTs, none touching the tiling, the numbering or the bytes of a Greek quotation. 6 carry exact corrections (D01/D02 E-23: 'not a WEB paragraph start' as counter-evidence in P17/P38; D03 stop-punctuation corroboration overclaimed in section 5; D04 'W2 is the longest' false, W2 51 vs W5 54, W8 52; D05 the 21:5 speech-formula count; D06 the 63-verse 'speech-introducing participles' pattern includes four finite legousin); 5 are for judgement, all low (D07-D11). Clean: validator GREEN; tiling re-derived independently; zones; 39 device rows; grades A10 B18 C9; 122 Greek runs are witness slices. Copied LF to Rev/phase0_landed/C1 (strategy_check_c1.json cdd33c414bcc, final_message.md 2696f9707136).

INCIDENT (the orchestrator's; disclosed; a near-miss, contained): C1 reported that its own brief named a citation-family and question-family list at verses Revelation does not have (4:18, 9:25, 15:10, 3:27, 10:19 ...) and stale counts (9 scrutiny targets, 5 review items; the files have 11 and 4).
- Verified independently: BRIEF_C1.template.md lines 71-73 carried a Romans bullet (the Romans candidate's report on its citation and question families, 9 + 8 refs) and lines 92-93 Romans' counts. Cause: the C1 template was ported from Romans' by token swap plus edits; bare chapter:verse refs carry no book token, so nothing caught them, and the counts were not re-measured. Same class as the OW-36 list slip: a book swap over text that carries another book's facts.
- Impact: none on state; C1 flagged the bullet rather than acting on it, and its verdict does not rest on it. Counterfactual: a checker could have reported the Romans claims as Revelation findings, or the SB ruling could have read the void bullet as an obligation.
- Sibling audit (MEASURED, script over every installed template and every rendered brief, each ref checked against rev_lib LAST_VERSE / SBL_LAST_VERSE): only C1 carries unreal refs that are not deliberate; T1, T2 and TA1 name Romans' zones as Romans', or refs a lane must refuse (22:22, sbl:Rev.12.19), on purpose. Counts in C2, S and SB checked: S states 11 targets (true); C2 and SB state none.
- Corrective: BRIEF_C1.template.md -> b0c888aa45e6 (the Romans bullet removed; 11 and 4); the rendered BRIEF_C1.md is kept as sent, because C1 worked to it and SB pins it. BRIEF_SB.template.md -> 24d945236669: a disclosure section names the three defects and asks SB to judge C1 against the corrected brief.
- Preventive control: Rev/phase0_lanes/p0_gate.py 2a373880b914 -> aa3f6e6e2218ca97 (two _replace_inplace steps): before printing a prompt it scans every brief the prompt names, and refuses any bare chapter:verse ref or [web:|rp:|sbl:]Rev.C.V ref that names no Revelation verse unless ALLOW lists that exact ref for that brief (12:18 is the declared zone). --scan-only BRIEF prints the refs.
- Tests (MEASURED): adversarial, p0_gate --message launch_message_C1.txt (the message exactly as launched) -> exit 1, REFUSED, no SEND block, naming the nine Romans refs; positive, launch_message_C2.txt -> exit 0 with one SEND block; --scan-only over all 13 rendered briefs -> only BRIEF_C1.md flagged (9 refs); the three scratch T1 check templates flag only their allowlisted refs.
- Owed: an E-candidate in the ledger at the close (with the TA2 fabricated-digest incident and the OW-36 slip: three template-port or composition errors in one book); a DAD learning-loop candidate. It adds evidence to part (c) of the question already pending with the owner (no new question sent).

T1 check lanes prepared in scratch (not installed; their pins need T1's landed files): tpl_T1A1.md (by running), tpl_T1A2.md (by the code), tpl_T1B.md (Fable BOSS), from gen_t1_checks.py over TA1/TA2/TB. T1B carries TB's lesson: run each stage once, as its own command.

Fable weekly usage (get_usage, about 07:45Z): 26% (all models 29%; reset 2026-12-14T14:00Z), up from 20% at about 07:09Z.

CURSOR: phase = REV_P0_C2_T1_RUNNING. Next: C2 lands -> landing row, copy to Rev/phase0_landed/C2, build SB (Fable BOSS on the strategy) and launch it. T1 lands -> landing row and copies to Rev/phase0_landed/T1, apply/verify T1's base-spec amendment in scratch, install the T1A1/T1A2/T1B builder and recorder blocks and templates, launch T1A1 and T1A2.

## 2026-12-09T07:49:22Z (clock) - C2 landed (not_fit, 9 defects, spine supported); SB launched on Fable

This section covers receipts lines 1-26 (25: C2 landing; 26: SB launch; file sha after line 26 8408b2ebc50b15018c164cef281032f135cd4cceae9dad0838bb429b5bb0c4a4).

C2 landed (blind Fable CHECKER on the strategy, text first; agent a083acaf525dea8e6; 27 tool calls): verdict not_fit, 9 DEFECTs, none against the spine (D4, D5, D6 with exact corrections; D1, D2, D3, D7, D8, D9 for ruling; D1 notes that no chapter-first verse carries an RP verse-start pilcrow, 0 of 22, yet the md argues from that absence at three seams; D9 notes that WEB departs from RP's person at 5:10 and no rule covers it). Independent reading (Stage A sha 9e5952fcfd15, unchanged after Stage B): 37 parent seams, 22 SUPPORTED, 15 ARGUABLE, 0 UNSUPPORTED; every major seam of its own reading is a parent seam. Copied LF to Rev/phase0_landed/C2 (strategy_check_c2.json 6082759ae242, final_message.md f709c0a3fee5, c2_independent_reading.json 9e5952fcfd15).

SB (Fable BOSS on the strategy) launched: agent a36f352081ddca50b at 2026-12-09T07:49:02Z, brief 9fa0f0f1f76b (carries the C1-brief disclosure section; p0_gate ref scan: 0 unreal refs), message 6a098599710d; p0_gate PASS last; SEND block pasted whole. In flight: T1, SB (2 of 3).

CURSOR: phase = REV_P0_T1_SB_RUNNING. Next: write BRIEF_T3.template.md (a rewrite for Revelation over Romans' structure; Romans' head section lines 9-128 states Romans' facts and does not port) and launch T3 in the free slot; SB lands -> apply its ruling to the candidate by guarded edit, re-run the validator, install as accepted; T1 lands -> as in the 07:48:25Z cursor.

## 2026-12-09T07:51:08Z (clock) - T3 launched (Opus build lane; brief written fresh, facts measured first)

This section covers receipts lines 1-27 (27: T3 launch; file sha after line 27 e351c58dfce7234fea86b60f69c5fbf3d7986c3c45bf8c6b3a9c072c7a719144).

T3 (check_marks, the Greek normalizer, the suite runner and their test; an Opus build lane under OW-42) launched: agent a3d2e1d15c858dee4 at 2026-12-09T07:50:47Z, brief 45a26df8ee81 (p0_gate ref scan: 0 unreal refs), message 19ef1354c7c2; p0_gate PASS last; SEND block pasted whole. In flight: T1, SB, T3 (3 of 3).
- BRIEF_T3.template.md written fresh for Revelation over Romans' structure (Romans' head states Romans' facts). Facts measured first (MEASURED this round): no Hebrew code point and none of the Hebrew-class words in any of the three witnesses; SBLGNT signs U+2E00 339, U+2E01 1, U+2E02 101, U+2E03 101 (542), none outside U+2E00-U+2E03; no double bracket in any witness; 65 RP verse-start pilcrows, none on a chapter's first verse (0 of 22, confirming C2's D1); 49 WEB footnote verses; rev_lib SBL_ONLY {(12,18)}, SBL_SPLIT_REMAINDER {(13,1)}, SBL_ABSENT and WEB_EMPTY empty. The installed check_brief_vs_suite --selftest failure (pending run_validator_suite.py) is put to T3 to re-run in its mirror.

CURSOR: phase = REV_P0_T1_SB_T3_RUNNING. Next, in landing order: SB -> apply its ruling to the candidate (guarded, count-asserted), re-run the validator, install as the accepted strategy; T1 -> landing row, copy to Rev/phase0_landed/T1, verify the base-spec amendment in scratch, install the T1A1/T1A2/T1B blocks and templates (scratch tpl_T1A1/T1A2/T1B.md, gen_t1_checks.py), launch T1A1 and T1A2; T3 -> the same pattern (its check pair and boss still to write). Then T4 (TOOLKIT.md) and W0, then K1/K2.

## 2026-12-09T08:02:31Z (clock) - SB ruled ACCEPT_WITH_CORRECTIONS; strategy corrected, verified and installed as accepted; WR launched

This section covers receipts lines 1-29 (28: SB landing; 29: WR launch; file sha after line 29 4fa2c44988bac88282a4becff52239d928f35c3acae23b3be384469340f8b39f).

SB landed (Fable BOSS on the strategy; agent a36f352081ddca50b; 46 tool calls, budget ~45): RULING ACCEPT_WITH_CORRECTIONS, no fix-up round, no parent or part boundary moves. 35 items: 24 UPHELD, 9 DISMISSED, 2 ROUTED_TO_END_REVIEW; 39 exact corrections K01-K39 (35 md, 4 plan). Substance: 19:21/20:1 regraded B to C with its rival recorded (grades now A10 B17 C10); RP pilcrow absence at chapter openings (0 of 22) counts neither way; the closing-family bar keyed to a closing formula at the head of a multi-verse row (3:14, 11:15, 11:14 no longer refused); a WEB-departs-from-RP disclosure rule (5:10); hymn end signals (12:12); the 19:9-19:10 speaker; septet rows one per member by default; E-23 breaches struck. Lane quality: both checkers did what their briefs asked; the three C1-brief errors weakened nothing the boss found.
- Applied and verified (MEASURED): K01-K39 count-asserted, each find exactly once, on the installed candidate -> md 7902ee4a24f0 and plan e343203bfd88, equal to the ruled digests and the boss's corrected copies; validator GREEN, 0 problems, 38 parents, 10 parts, 28 straddles, 3 lenses (on the scratch copies and again in place).
- INSTALLED create-only: SP/Rev/book_strategy_Rev.md 7902ee4a24f0 and SP/Rev/strategy_plan_Rev.json e343203bfd88, the accepted strategy (accepted under the Fable ruling; the orchestrator did not rule). Landed copies: Rev/phase0_landed/SB (strategy_ruling_sb.json 0bc8b385c4c9, final_message.md, corrections.json).
- Open from SB, not gating: (1) a WEB-against-RP person and number sweep before writers run -> lane WR, launched now; (2) the RP source's chapter-opening pilcrow convention (unchecked; no source staged); (3) the writer-brief builder must copy section 3's attribution lines, section 5's series register and section 6's unit_type table beside section 8 (owed at W0); (4) Convention C1's check ported as corrected (owed at the writer-wave tooling). I06 (role-token polarity for sbl:Rev.12.18) is now unblocked by the accepted strategy; it waits for T1's base-spec amendment to check_role_tokens to be ruled and applied, so two amendments never meet in one tool.

WR (WEB-against-RP person and number sweep; Opus build) launched: agent a408c937a20b65fe5 at 2026-12-09T08:02:04Z, brief 3367077d0955, message c5948992c1f6; p0_gate PASS last (0 unreal refs). Builder and recorder gained lane WR by retrofit_add_lanes.py: build_launch.py -> 796991b9f087f70e, append_launch_row.py -> ee48b37fdc9e5f6f (_replace_inplace); _test_append_launch_row_entries 3/3 GREEN. Its check pair will be one Fable and one Opus lane (OW-19 allows it; it spares Fable budget while the 80% question is open), with a Fable boss. In flight: T1, T3, WR (3 of 3).

CURSOR: phase = REV_P0_T1_T3_WR_RUNNING. Next: T1 lands -> landing row, copy to Rev/phase0_landed/T1, verify the base-spec amendment in scratch, install T1A1/T1A2/T1B (scratch tpl_T1A1/T1A2/T1B.md; builder/recorder blocks to write against the landed file names), launch T1A1 and T1A2. T3 lands -> same pattern (check pair and boss still to write). WR lands -> landing row, check pair (WRA1 Fable by running, WRA2 Opus by reading) and WRB (Fable). Then T4, W0, K1/K2, the I06 lane.

## 2026-12-09T08:11:53Z (clock) - T1 landed and verified (both re-stages reproduce it); T1 check lanes added; T1A1 launched

This section covers receipts lines 1-31 (30: T1 landing; 31: T1A1 launch; file sha after line 31 7f36e4845e160c095da5c26f3a0f4226979404d54b7002b4149aca34ece47b21).

T1 landed (Opus build: citation_sweep.py and _test_tools_rev.py; agent ab920adf9bd3de94a; ~42-46 tool calls, tallied by hand across a compaction, disclosed): extra spec spec_t1.py 0cc1d92eb226, residual 0, both compile, the ported test 516/516. Faces per own verse table; zones warn when undisclosed; a range end that names no verse refused (I19); dual cites on sbl:12:18 refused; 14 claim families armed (each built from the inventory, hitting exactly its listed verses), LETTER_OPENING, SIGN_OPHTHE, WOE_DEPARTED unarmed (gapped formulae); I13 proposed as 2 base-spec amendments (DEVICE_WORD -> a 47-term Revelation vocabulary). Disclosed for the checks: the CROSS list is unmeasured; 7:5's pmarks offset 48 falls one character inside a word; dropped device words 'son of man', 'formula', 'mark'.
- Verified by the orchestrator (MEASURED, scratch apply_T1.py): spec_t1.py re-staged from cwd SP -> residual 0, both files byte-identical to landed; the 2 amendments applied once each to the installed base spec 1fc1fd5b52d1 -> e496d119008a, mirror re-stage residual 0, check_role_tokens.py == ff669433eeef (T1's mirror digest) and the other 13 tools equal the installed ones. Nothing installed yet: it waits for T1B.
- Landed copies (create-only, LF): Rev/phase0_landed/T1/ spec_t1.py, stage/citation_sweep.py, stage/_test_tools_rev.py, adapter_report.json, report.json, final_message.md, check_role_tokens.mirror_edited.py.

Lanes T1A1, T1A2 (blind Fable checkers) and T1B (Fable BOSS) added: builder -> e3236e1619f0b7cc, recorder -> 0b1b008d0964b9b9 (retrofit_add_lanes.py, _replace_inplace); _test_append_launch_row_entries 3/3 GREEN; templates BRIEF_T1A1/T1A2/T1B.template.md installed from gen_t1_checks.py output; T1A1 and T1A2 briefs built, MATCH/MATCH, 0 unreal refs each.
T1A1 (by running) launched: agent abee6fc5b58bc0da4 at 2026-12-09T08:11:28Z, brief 8ec0986d3ab3, message 9e40f11659b8; p0_gate PASS last. In flight: T3, WR, T1A1 (3 of 3). T1A2 waits for the next free slot (its brief is built).

CURSOR: phase = REV_P0_T3_WR_T1A1_RUNNING. Next: first slot to free -> T1A2 (rebuild its brief, E-81, p0_gate last). T3 lands -> verify as for T1, check pair and boss (to write). WR lands -> WRA1 (Fable) / WRA2 (Opus) / WRB (Fable). T1A1 + T1A2 land -> T1B; then apply T1B's ruling, install citation_sweep and the test by --extra-spec --install, and apply the I13 amendment; then the I06 lane.

## 2026-12-09T08:21:05Z (clock) - WR and T3 landed and verified; T1A2 and T3A1 launched (3 Fable checks in flight)

This section covers receipts lines 1-35 (32: WR landing; 33: T1A2 launch; 34: T3 landing; 35: T3A1 launch; file sha after line 35 a90414315048a7492113ef36f5a8202ac1ccae073b21421edb2e4ae234b56a83).

WR landed (Opus build: the WEB-against-RP person and number sweep; agent a408c937a20b65fe5; 34 tool calls): 13 of 404 verses raised, all classified (tier INFERRED): translation_choice 6 (2:27, 5:10, 6:14, 8:7, 16:4, 21:7), follows_other_greek 1 (12:8), false_positive 6, undecided 0; the standing clause raised (RP 13:1 head 1st singular, SBLGNT 12:18 3rd singular, WEB follows RP); recall sample 49 unraised verses, no departure. Self-test 32/32, two runs identical. Limits: 133 verses held behind ambiguous Greek endings; 32 RP/SBLGNT person differences computed but unread, and that list misses 11:12 (seen by chance). Orchestrator verification (MEASURED): the builder re-run on the real SP inputs (--root SP/Rev, output to scratch verify_WR) -> rev_web_rp_person.json 9339aa12c52b, byte-identical to landed; --selftest 32/32 GREEN. Copied to Rev/phase0_landed/WR (5 files). Not installed; its check pair and boss are still to write.
- The gate refused T1A2's first attempt at the cap (3 in flight, WR unrecorded): the cap control worked; T1A2 launched after WR's landing row.

T1A2 (blind Fable check of T1, by the code) launched: agent a58b3bacaf64fa056 at 2026-12-09T08:19:21Z, brief ba1c34d9cc02, message 88de7e60c00d; p0_gate PASS last.

T3 landed (Opus build: check_marks, the normalizer, the suite runner, their test; agent a3d2e1d15c858dee4; ~50 tool calls): spec_t3.py c7a7b9fe3ee2, residual 0 at stage run 3 of 6; check_marks --marks3d-selftest 32/32; _test_marks_tools_rev.py 1016/1016 over 852 vectors; check_brief_vs_suite --selftest 6/6 in its mirror; suite RED only for the missing citation_sweep (no stub). Logic changes in check_marks only (mid-verse marks at their own verse; sbl:Rev.12.18 on SBLGNT's face; no crash on a 12:18 range; Hebrew-only denials pass). Six items for the ruling or the end review (variant-sign disclosure unenforced; bare-12:18 absence claim passes; chapter-12 absence scope; the denial fix applies to earlier books' tools too; ngram7 unmeasured; the mid-verse rule). Orchestrator verification (MEASURED): spec_t3.py re-staged from cwd SP -> residual 0, all four files byte-identical to landed. Copied to Rev/phase0_landed/T3 (8 files).

Lanes T3A1, T3A2 (blind Fable checkers) and T3B (Fable BOSS) added: builder -> 0b015a9853877858, recorder -> 5cb93ba73c060213; 3/3 GREEN; templates from gen_t3_checks.py installed. T3A1's brief names Romans' 14:24 and 16:25 on purpose (its predecessor-fact scan), so p0_gate's ALLOW gained BRIEF_T3A1 {14:24, 16:25} -> 4a4f2fcc353fe372; BRIEF_C1.md still scans 9 (the control still bites). T3A1 (by running) launched: agent adc3d5bae64194221 at 2026-12-09T08:20:36Z, brief 31939e0f1bfc, message 30cab4ec1c30; p0_gate PASS last. In flight: T1A1, T1A2, T3A1 (3 of 3). T3A2's brief is built and waits for a slot.

CURSOR: phase = REV_P0_T1A_T3A1_RUNNING. Next: first free slot -> T3A2 (E-81, p0_gate last), then WR's check pair (WRA1 Fable by running, WRA2 Opus by reading; templates and blocks to write) and WRB; T1A1 + T1A2 landed -> T1B; T3A1 + T3A2 landed -> T3B. After T1B and T3B: install both extra specs with --install, apply the I13 amendment, re-run every self-test and the suite, run _audit_book_token_transform.py; then T4, W0, K1/K2, the I06 lane.

## 2026-12-09T08:22:44Z (clock) - INCIDENT: T3A1 launch row recorded under a wrong attempt id (sed-derived recorder block); fixed, guarded at recorder load, tested

This section covers receipts lines 1-35 (no row added).

INCIDENT (the orchestrator's; disclosed; contained before any further T3 launch): receipts line 35, the T3A1 launch row, carries attempt_id rev_p0_t3_accept_t1a1_a1 and execution_id rev_p0_t3_accept_t1a1_a1#e1. The builder, the brief BRIEF_T3A1.md (31939e0f1bfc) and the launch message (30cab4ec1c30) all name rev_p0_t3_accept_t3a1_a1. The row's brief and message digests, lane tag (phase0_t3_accept_t3a1), agent id and launch time are right; only the two ids are wrong.
- Root cause (verified): I derived the T3 recorder block from the T1 block with one sed command whose rules ran in order: s/rev_p0_t1_/rev_p0_t3_/ fired first, so the later s/t1_accept_t1a/t3_accept_t3a/ and s/t1_ruling_t1b/t3_ruling_t3b/ never matched, leaving t1a1, t1a2 and t1b in three attempt ids. My leftover scan looked for T1, t1_ and the like and missed t1a1 (no underscore). The recorder's E-87 check compares lane NAMES with the builder, not attempt ids, so the load succeeded.
- Impact: one receipt row with a wrong id; no lane worked to a wrong brief (T3A1 is running on the right brief); nothing landed or installed under it. Counterfactual: T3A2 and T3B would have been recorded wrong too, and the close kit could find briefs whose attempts have no launch row.
- Sibling audit (MEASURED): every builder lane against the recorder: only T3A1, T3A2 and T3B differed (22 others equal). Every receipt row's ids against the builder, and every launched brief against its own attempt id: only line 35 is wrong.
- Corrective: append_launch_row.py -> b6f8f12d85dadb19: the three ids fixed. Line 35 is NOT rewritten (append-only; no amendment schema is defined for Rev receipts): T3A1's completion row will amend execution rev_p0_t3_accept_t1a1_a1#e1 as recorded and carry an explicit launch_row_id_correction field naming the right ids; the close kit's attempt checks must be run against that pair (owed at the close).
- Preventive control: append_launch_row.py now refuses AT LOAD unless every lane's attempt id equals build_launch.py's LANES[...]["attempt"] (and the lane sets agree). _test_append_launch_row_entries.py -> b7c931e71ee07b47 gains a vector that re-creates this exact error (T3A1's id set to t1a1) and must refuse: 4/4 GREEN; the real recorder loads (rc 0).
- Owed: an E-candidate in the ledger at the close (with the TA2 fabricated digest, the C1 Romans carry-over and the OW-36 slip: derivation and composition errors in one book); a DAD learning-loop candidate. Method note for this session: derive blocks by a generator with exact-count, ordered, anchored replacements and a leftover scan on the full old token set, never by sed.

CURSOR: phase = REV_P0_T1A_T3A1_RUNNING (unchanged; in flight T1A1, T1A2, T3A1). Next as in the 08:21:05Z cursor.

## 2026-12-09T08:26:40Z (clock) - T1A1 landed (not_fit, 8 defects, none in T1's own changes); T3A2 launched

This section covers receipts lines 1-37 (36: T1A1 landing; 37: T3A2 launch; file sha after line 37 3b377f4c16854556c998166299d7fed934b652bc6c5a3deef474270c507e1e47).

T1A1 landed (blind Fable check of T1, by running; agent abee6fc5b58bc0da4; 26 tool calls): verdict not_fit, 8 DEFECTs (5 medium, 3 low), none in a line T1 changed: D1 'suspended' read as a Hebrew device claim (exact, validated by a stage run); D2 'large/small letter' fire the special-letter arms; D3 an OT number beside an armed formula read as a Revelation verse; D4 ref entries validated on the first token only; D5 prose refs checked only when a quote binds; D6 parenthetical/comma refs unread by the claim arm; D7 a null boundary_evidence_refs entry crashes; D8 'amen' passes 'amendment' in the amended DEVICE_WORD (exact). Reproduced T1 (2/2 byte-identical, residual 0, 516/0, role-token selftests 15/0 and 17/0); zero unexpected verdicts on the Revelation-specific work; check_tiling agrees on all 33 no-verse spans. Copied to Rev/phase0_landed/T1A1 (t1_check_t1a1.json 4099b9c66e05, final_message.md, correction_suspended.json).

T3A2 (blind Fable check of T3, by the code) launched: agent a151f2b962ed080b7 at 2026-12-09T08:26:13Z, brief 0c63f9eb22d3, message 20f58e376a9f; p0_gate PASS last (SEND block printed from the gate output file and pasted whole); the recorder wrote the corrected id rev_p0_t3_accept_t3a2_a1 under its new load-time guard. In flight: T1A2, T3A1 (recorded as rev_p0_t3_accept_t1a1_a1#e1; see 08:22:44Z), T3A2.

Fable weekly (get_usage about 08:23Z): 29% (all models 32%; reset 2026-12-14T14:00Z). Context of this session at 89%: the next compaction is due; carriers are current.

CURSOR: phase = REV_P0_T1A2_T3A_RUNNING. Next: T1A2 lands -> landing row, copy to Rev/phase0_landed/T1A2, build and launch T1B (Fable BOSS on T1). T3A1 lands -> its completion row amends rev_p0_t3_accept_t1a1_a1#e1 with a launch_row_id_correction field naming rev_p0_t3_accept_t3a1_a1. T3A1 + T3A2 landed -> T3B. Free slot meanwhile -> write WR's check pair (WRA1 Fable by running, WRA2 Opus by reading) and WRB (Fable), by a generator. After T1B and T3B: install both extra specs (--extra-spec --install), apply I13 to the base spec, re-run every self-test, the test files and the suite, run _audit_book_token_transform.py; then T4, W0, K1/K2, the I06 lane.

## 2026-12-09T08:29:16Z (clock) - WR check lanes WRA1 (Fable), WRA2 (Opus) and WRB (Fable BOSS) installed and built

This section covers receipts lines 1-37 (no row added).

WR's check lanes written by a generator (gen_wr_checks.py; whole texts, no sed, per the 08:22:44Z method note): WRA1 (Fable, by running: re-run the builder and self-test into OUT, re-measure person and number with its own rules written without reading WR's, read every disagreement, the standing clause and 11:12), WRA2 (Opus, by reading: the builder against BRIEF_WR.md clause by clause, the 13 candidates, the unread RP/SBLGNT person differences and 11:12, a sample of at least 25 held verses over at least 15 chapters), and WRB (Fable BOSS: rules on both, settles or routes WR's open questions, and states the accepted departure list for the writer briefs under strategy section 8 rule 10). OW-19 floor met as one Fable plus one Opus blind lane, adjudicated by Fable (OW-42); the Opus checker spends no Fable budget. New OPUS_CHECK_LINE for the Opus checker's message. The builder use line requires --out and --selftest-out inside OUT (its defaults write elsewhere).
- Installed: build_launch.py -> f6824cbad0a62250, append_launch_row.py -> 3fa1523b47a020a1 (the new load-time attempt-id guard passed: recorder and builder ids agree for all 28 lanes); templates BRIEF_WRA1/WRA2/WRB.template.md create-only; recorder test 4/4 GREEN.
- Built: BRIEF_WRA1.md 91c60458f925, BRIEF_WRA2.md 598a428baa80; brief_pin_check and launch_message_check MATCH for both; p0_gate ref scan 0 unreal refs in both. They launch in the next two free slots (E-81, p0_gate last).

CURSOR: phase = REV_P0_T1A2_T3A_RUNNING (in flight T1A2, T3A1, T3A2). Next: first landing -> record it, launch WRA1 (Fable) or WRA2 (Opus) in the freed slot; T1A2 landed -> T1B; T3A1 + T3A2 landed -> T3B; WRA1 + WRA2 landed -> WRB. Then the installs (both extra specs, I13), the suite, T4, W0, K1/K2, I06.

## 2026-12-09T08:34:32Z (clock) - T3A1 and T1A2 landed (not_fit, inherited defects only); EOL slip fixed; WRA1 and T1B launched

This section covers receipts lines 1-41 (38: T3A1 landing; 39: WRA1 launch; 40: T1A2 landing; 41: T1B launch; file sha after line 41 4213b4fdcc9487495efc5a9dfbe9ba3cafc8339a523211041f3ecad0101b839e).

T3A1 landed (blind Fable check of T3, by running; agent adc3d5bae64194221; 31 tool calls): verdict not_fit, 4 DEFECTs in check_marks.py, all inherited unchanged from Romans, none from T3's substitutions, all judgement: D1 (fail-open) the row's own span string discloses its first and last verse for rule 2; D2 'majuscule'/'minuscule' flagged as Hebrew special-letter claims; D3 true denials worded 'no WEB section break' etc. read as positive; D4 '3.5' read as 3:5. Reproduced T3 (4/4 byte-identical, residual 0, 41/41 pins, 32/32, 1016/1016, 6/6); everything T3 changed behaved as contracted. Its completion row amends rev_p0_t3_accept_t1a1_a1#e1 as recorded and carries launch_row_id_correction naming rev_p0_t3_accept_t3a1_a1#e1 (see 08:22:44Z). Copied to Rev/phase0_landed/T3A1 (t3_check_t3a1.json 4564b8acfe96, final_message.md, 4 evidence units).
- E-73 SLIP (the orchestrator's; disclosed; fixed): T3A1's four evidence units (unit_marks, unit_norm_xwalk, unit_suite_scan, input_identities) were CRLF in the lane's OUT, and line 38 recorded their digests on the CRLF bytes; I had not run _eol_digest_audit.py --check before recording. The landing copy's LF guard stopped the copy, which is how it surfaced. Fix: the four files landed as LF (proof: the CRLF form of each LF copy hashes to the recorded digest), and four m8_eol_digest_correction.v1 rows appended to campaign/eol_digest_corrections.v1.jsonl (528 -> 532 lines; scratch copy checked, prefix byte-equal, then _replace_inplace with --expect-before). _eol_digest_audit.py --check on landed copies: LF_CLEAN. The two files T3B pins were LF and their digests are right. Preventive: every landing now runs _eol_digest_audit.py --check on the lane's outputs BEFORE the row is written.

WRA1 (blind Fable check of WR, by running) launched: agent a10ceab0d5e2abfd7 at 2026-12-09T08:32:23Z, brief 91c60458f925, message e02cae9e12e0; p0_gate PASS last.

T1A2 landed (blind Fable check of T1, by the code; agent a58b3bacaf64fa056; 37 tool calls): verdict not_fit on 1 low DEFECT with an exact correction (D1: no Revelation counterpart for Romans' cs_dox_range_endpoints_ok vector; simulated 518/0); no logic defect in T1. Contract 18 met, 1 partial, 0 not met of 19; 73 synthetic rows; I13 amendment fit (reproduces ff669433, selftest 0); five comment-residue tuples offered; for the BOSS: a true quotation of an armed formula beside its own range ref goes RED. All files LF. Copied to Rev/phase0_landed/T1A2 (t1_check_t1a2.json 50f6b076578d, final_message.md, proposed_spec_correction.json). Both check JSONs carry their exact corrections (measured: T1A1 D1 and D8, T1A2 D1).

T1B (Fable BOSS on T1) launched: agent a8e15959e40ae41f0 at 2026-12-09T08:34:06Z, brief 537cdcd8216f, message 7254d3d2fa64; p0_gate PASS last. In flight: T3A2, WRA1, T1B.

CURSOR: phase = REV_P0_T1B_T3A2_WRA1_RUNNING. Next: T3A2 lands -> T3B; WRA1 lands -> WRA2 (Opus) in the slot (or T3B first if both free: T3B is on the install path); T1B lands -> apply its ruling (exact corrections by guarded edit to spec_t1.py, re-stage, re-run 516+ and the role-token selftest), install citation_sweep + test via --extra-spec --install, apply I13 to the base spec and install check_role_tokens; then the I06 lane.

## 2026-12-09T08:38:31Z (clock) - T3A2 landed (not_fit: 3 small exact defects + 1 judgement); T3B launched

This section covers receipts lines 1-43 (42: T3A2 landing; 43: T3B launch; file sha after line 43 568197d2f3b1eae45f910d687f7e3ca2f6cf5256f0720cb8b6c1f9ed6500ba91).

T3A2 landed (blind Fable check of T3, by the code; agent a151f2b962ed080b7; 43 tool calls): verdict not_fit on 3 small DEFECTs, each with an exact correction it tested (applied to a copy: adapter residual 0, test 1017/1017): D1 Romans' span-scoped SBL absence vector dropped with no Revelation vector; D2 normalizer docstring false at SBLGNT 15:4 (fails closed); D3 two KEEP reasons claim the test asserts SBL_ABSENT/WEB_EMPTY. J1 (judgement): a named absence at bare/web:/rp: 12:18 or past 22:21 passes silently. Contract 18 met, 4 partial, 0 not met of 22; 1212 exhaustive claim rows + 47 zone/Hebrew rows, 0 mismatches; suite member list fit. Outputs EOL-checked LF_CLEAN BEFORE the row (the new landing step). Copied to Rev/phase0_landed/T3A2 (t3_check_t3a2.json 4d42bb18835f, final_message.md, corrections.json); its check JSON carries all 4 correction finds (measured).

T3B (Fable BOSS on T3) launched: agent a85da58f9480cd7b1 at 2026-12-09T08:38:06Z, brief 9204f3fe206e, message f2a0b31683ed; p0_gate PASS last. In flight: T1B, WRA1, T3B. WRA2 (Opus) waits for the next slot.

Fable weekly (get_usage about 08:35Z): 32% (all models 33%; reset 2026-12-14T14:00Z); +3 points over the three Fable check landings since 08:23Z (about 1 per lane, as projected).

CURSOR: phase = REV_P0_T1B_T3B_WRA1_RUNNING. Next: first free slot -> WRA2 (Opus; E-81, p0_gate last). T1B lands -> apply (exact corrections to spec_t1.py by a count-asserted scratch edit, re-stage from cwd SP, re-run _test_tools_rev.py and the role-token selftest), install citation_sweep + _test_tools_rev via --extra-spec --install, I13 into the base spec, check_role_tokens installed. T3B lands -> the same for spec_t3.py (4 tools). Then the suite on real inputs, _audit_book_token_transform.py, the I06 lane, T4, W0, K1/K2.

## 2026-12-09T08:43:20Z (clock) - WRA1 landed (not_fit: 20:13 missed); WRA2 (Opus) launched

This section covers receipts lines 1-45 (44: WRA1 landing; 45: WRA2 launch; file sha after line 45 120933e7c48788a7f020d18a53cef67002ebd8646430241610bc1e9683d41958).

WRA1 landed (blind Fable check of WR, by running; agent a10ceab0d5e2abfd7; 25 tool calls, 2 builder runs): verdict not_fit on 1 DEFECT (judgement, 3 options): WR missed Rev 20:13 (RP and SBLGNT end with the plural possessive; the WEB has 'each one according to his works'; the 6:14 pattern; WR's rule T3b fires only when the WEB has no third-plural pronoun at all, and the verse's other plurals mask it). Re-run byte-identical 9339aa12c52b; selftest 32/32 identical (case 27 vacuous). Classes: agrees 12/13; 21:26 a judgement (translation_choice vs WR's false_positive). Standing clause and 11:12 confirmed. For the BOSS: 2:13 and 21:5; the 2:27/2:28 boundary clause (not a declared zone); 18:4 (RP singular vs SBLGNT plural imperative, absent from WR's list); verb-ending-only departures would hide among the 133 held. Blindness limit disclosed: the builder's stdout showed the 13 raised refs before the lane's own rules ran (its rules were still written without reading the builder's logic). EOL-checked LF_CLEAN before the row. Copied to Rev/phase0_landed/WRA1 (wr_check_wra1.json 3931dd842040, final_message.md 6cac23b8b30e, delta_01_my_classes.json, its three rule/slice scripts).

WRA2 (blind Opus check of WR, by reading) launched: agent a1b09288ec09fd8e9 at 2026-12-09T08:42:59Z, brief 598a428baa80, message 662be171da17; p0_gate PASS last; Agent model opus. In flight: T1B, T3B, WRA2.

CURSOR: phase = REV_P0_T1B_T3B_WRA2_RUNNING. Next: T1B / T3B land -> apply their rulings (count-asserted scratch edits to the extra specs, re-stage from cwd SP, re-run the tests), install by --extra-spec --install, I13 into the base spec; WRA2 lands -> WRB (Fable BOSS on WR). Then the suite on real inputs, the token audit, the I06 lane, T4, W0, K1/K2.

## 2026-12-09T08:45:02Z (clock) - Install path prepared: apply_ruling.py dry-run validated on T1 and T3

This section covers receipts lines 1-45 (no row added).

Install path prepared while T1B, T3B and WRA2 run. Scratch applier apply_ruling.py (571981869b92): refuses unless the ruling is ACCEPT or ACCEPT_WITH_CORRECTIONS; applies each UPHELD exact correction whose file is the lane's spec, each find exactly once when applied; refuses if any UPHELD exact correction targets another file (those go by their own guarded mechanism); stages from cwd SP with the installed adapter and the corrected spec (residual must be 0; every base tool must equal the installed one); builds a mirror from the lane's copy-byte-exact pins plus the staged files; runs the named tests from the mirror. Dry runs with an empty ACCEPT ruling (MEASURED): T3 -> spec c7a7b9fe3ee2 unchanged, residual 0, 4 extras, base tools all equal installed, 19 pins mirrored, check_marks --marks3d-selftest 32/32, _test_marks_tools_rev.py 1016 checks rc 0 (tools_dir = the mirror), check_brief_vs_suite --selftest rc 0; T1 -> spec 0cc1d92eb226 unchanged, residual 0, 2 extras, 13 pins mirrored, _test_tools_rev.py 516 checks 0 failed, check_role_tokens --selftest rc 0.

Install order (the adapter's --install refuses when an existing target differs from a fresh adaptation): (1) T1 extras by --install with the corrected spec_t1.py, base spec unchanged; (2) T3 extras the same way; (3) the I13 base-spec amendment (with any T1B correction to it) by _replace_inplace on Rev/tools/_adapt_tools_rev_spec.py, a fresh --stage from cwd SP, then _replace_inplace of Rev/tools/check_role_tokens.py with the staged copy and a check that every other base tool still equals its installed bytes; (4) the corrected specs copied to Rev/tools beside the adapter (create-only) for the record. Then the suite and the token audit on SP.

CURSOR: phase = REV_P0_T1B_T3B_WRA2_RUNNING (unchanged).

## 2026-12-09T08:53:03Z (clock) - T3 and T1 installed, I13 applied; I11 receipt triggered fix-up round 1 of 2; FX launched

This section covers receipts lines 1-48 (46: T3B landing; 47: T1B landing; 48: FX launch; file sha after line 48 11961f9a4daad9bd8ab297d036b4f34c38a6fd46b72bc2089adc2fed9ce1b40f).

T3B landed (Fable BOSS on T3; agent a85da58f9480cd7b1): ACCEPT_WITH_CORRECTIONS, 15 items (6 UPHELD, 4 DISMISSED, 5 routed to the end review), 5 distinct exact corrections to spec_t3.py (C5, a boss-written logic change to rule 2, is named under items I01 and I12 with identical find/replace; under OW-19 K1/K2 must take C5 as a named target). Two of its diagnostic files (disp_landed/disp_corrected.json) were CRLF in OUT: the row records LF digests (outputs_digest_basis) and the files landed as LF. Orchestrator verification (MEASURED): apply_ruling.py (now: list corrections, exact-duplicate skip) -> spec ad4355aa4ab0 == the boss's; residual 0; the 4 staged tools byte-equal the boss's stage; mirror: marks3d 32/32, marks test 1020 checks 0 failed (855 vectors), check_brief_vs_suite --selftest rc 0.
- INSTALLED T3: spec copied create-only to Rev/tool_specs/spec_t3.py; adapter --install with that extra spec from cwd SP, rc 0, residual 0: check_marks e97338710680, normalize_greek_in_json c77b97343afc, run_validator_suite d3c6a7db5e46, _test_marks_tools_rev ac61092ac44e (each == the verified stage, LF).

T1B landed (Fable BOSS on T1; agent a8e15959e40ae41f0): ACCEPT_WITH_CORRECTIONS, no fix-up; 23 items (7 UPHELD, 13 DISMISSED, 3 routed); corrections_in_order C1..C5 to spec_t1.py (including two new sweep arms that close T1A1's false GREENs; the boss names them for the K toolkit review, OW-19); I13 accepted with correction I09 (|amen| -> |amen\b|). Writer-brief rules W1-W7 in its JSON. Orchestrator verification (MEASURED): apply_ruling.py (now: explicit corrections_in_order, every UPHELD spec correction cross-checked, non-spec targets noted) -> spec e05c98f2b26a == expected; citation_sweep 59ab96b7b21f and _test_tools_rev 4064b92eaaa5 == expected; mirror: 531 checks 0 failed; role-token selftest rc 0.
- INSTALLED T1: spec to Rev/tool_specs/spec_t1.py (create-only); --install rc 0: citation_sweep 59ab96b7b21f, _test_tools_rev 4064b92eaaa5.
- INSTALLED I13 (with I09): apply_base_amend.py measured in a T2-pin mirror: base spec 1fc1fd5b52d1 -> 072f5468dfb3, residual 0, check_role_tokens 90a6340bc479 == T1B's simulated digest, the other 13 base tools equal installed, selftest 17 cases 0 failed, 6 planted defects flagged. Then _replace_inplace of Rev/tools/_adapt_tools_rev_spec.py (-> 072f5468dfb3), a fresh --stage from cwd SP (check_role_tokens == the mirror-measured copy; others equal installed), _replace_inplace of Rev/tools/check_role_tokens.py (-> 90a6340bc479). Final consistency (MEASURED): --stage base -> 14 tools, residual 0, none differ from installed; with spec_t1 -> 2, none differ; with spec_t3 -> 4, none differ.
- TB's ruling landed late to Rev/phase0_landed/TB (t2_ruling_tb.json, final_message.md, corrections_final.json; each equal to receipts line 22's digests); FX pins it.

I11 RECEIPT (T3B's conditional; MEASURED): the installed suite run in place on a scratch copy of T3B's j1_deferred_rows.jsonl (4 rows; report written beside the scratch copy) -> hard RED from citation_sweep on row 2 (rp:Rev.12.18 in prose) and row 4 (span end Rev.12.18, twice); rows 1 (bare 12:18) and 3 (22:22) flagged by no member for their no-verse number (row 3's two mark_symmetry flags are for the RP marks at 22:20/22:21). By T3B's ruling: one fix-up item is required, OW-40 ROUND 1 OF 2 for Revelation. TB's I06 (check_role_tokens polarity/adjacency on SBLGNT's order at 12:18; a carry-forward, gate before K1/K2) is at the same seam and was taken by neither T1 nor T3, so it rides in the same lane: one round spent, not two.

Lane FX (Opus build, the 12:18 seam fix-up) written by gen_fx.py (fresh text, no predecessor words), builder -> eb9d8c6d4af5ac9a, recorder -> b9579d02152126eb (attempt-id guard passed; test 4/4); p0_gate ALLOW gained BRIEF_FX {22:22} (T3B's test row; required vector) -> 9501de409434ded5; C1 still scans 9. FX launched: agent a6b89dd8c28243835 at 2026-12-09T08:52:30Z, brief 56cda26ee749, message 863f8cbdecae; p0_gate PASS last; Agent model opus. In flight: WRA2, FX.

Stale drafts noted (not installed): scratch tpl_T4/W0/K1/K2.md are Romans-derived (T4's title still reads ROMANS ... OW-25); each needs a fresh Revelation write by generator before its lane runs.

CURSOR: phase = REV_P0_FX_WRA2_RUNNING. Next: FX lands -> FXA1/FXA2 (Fable checkers) and FXB (Fable BOSS) to write and launch; WRA2 lands -> WRB. Free slot meanwhile -> T4 (fresh Revelation template; the toolkit generator can be re-run after FX). Then K1/K2 (gated on I06 closed), W0 (needs WRB's departure list and T1B's writer rules W1-W7), the Phase 0 close.

## 2026-12-09T08:55:17Z (clock) - T4 rewritten fresh for Revelation (stale Romans draft caught) and launched

This section covers receipts lines 1-49 (49: T4 launch; file sha after line 49 ec702e112657d225099fc166681d492ea1be4faf5439a9e32b078209262d9279).

T4 rewritten fresh (gen_t4.py) and launched. The scratch draft tpl_T4.md (never installed) was a token swap of Romans' brief carrying Romans' facts as "Revelation facts MEASURED" (16 chapters, 433/430 verses, zones 14:24-26 and 16:25, OW-25 grader fallback): the C1-incident pattern, caught before install. The fresh template states only Revelation facts measured today (pmarks_Rev.json tally: RP starts 65, RP mid-verse 11 verses / 15 sites, mid-verse-only 2 (2:1, 3:1), WEB starts 128, WEB mid-verse 13, SBLGNT sign-site verses 264, RP/SBLGNT difference verses 262, WEB footnote verses 49, RP-and-WEB agreeing starts 56; the inventory and pmarks key differences from Romans' artifacts, MEASURED). It tells the generator to compute every tool fact from bytes at run time, because FX is changing check_marks, its test, check_role_tokens, the base spec and spec_t3 meanwhile: the orchestrator re-runs the generator on SP\Rev after FX is installed.
- Builder override (block inserted before MESSAGE) re-cuts T4's pins: drops Rev/tools/_adapt_tools_rev_spec_t1.py and _t3.py (they never existed; the accepted specs are Rev/tool_specs/spec_t1.py and spec_t3.py, now pinned) and campaign/grader_models.v1.json (OW-25 does not govern Revelation under OW-42); adds Rom/verse_inventory.json for the broken-copy test's foreign figure (read, never typed). builder -> 993ed8d49d1dff98; recorder test 4/4; brief_pin_check and launch_message_check MATCH; p0_gate scan 0 unreal refs.
- T4 launched: agent ad74685e7120ca94b at 2026-12-09T08:54:53Z, brief ea4a01c7bd27, message 4fc8c59ea5f7; p0_gate PASS last; Agent model opus. In flight: WRA2, FX, T4 (3 of 3).
- Still stale in scratch (not installed): tpl_W0.md (25 Romans hits) and tpl_K1/K2.md; each gets a fresh Revelation write by generator before its lane.

CURSOR: phase = REV_P0_FX_WRA2_T4_RUNNING. Next: WRA2 lands -> WRB (Fable); FX lands -> verify (re-stage spec_t3 from SP; apply base_spec_amendments in a T2 mirror and compare check_role_tokens) and write FXA1/FXA2/FXB; T4 lands -> verify (run the generator and selfcheck on a copy of SP\Rev after FX's install). Then K1/K2 (fresh templates; gated on I06 closed), W0 (fresh template; needs WRB's list and T1B's W1-W7), the Phase 0 close.

## 2026-12-09T08:56:55Z (clock) - FX check lanes FXA1, FXA2 (Fable) and FXB (Fable BOSS) installed

This section covers receipts lines 1-49 (no row added).

FX's check lanes written by gen_fx_checks.py (whole texts, no sed): FXA1 (Fable, by running: re-stage FX's spec, reproduce the edited check_role_tokens by FX's own method, run the three tests and check_marks on T3B's four rows, at least 40 adversarial seam rows over every face at 12:17/12:18/13:1, no-verse numbers, chapter-scoped absences, role-token onset/close/far cases and a WEB/RP control), FXA2 (Fable, by the code: each change against T3B's I11 and TB's I06 rework text, vectors that cannot fail, weakened arms, untouched tools equal installed) and FXB (Fable BOSS: rules on both, rules whether I11 and I06 are closed, gives corrections_in_order, base_spec_amendments_final and expected digests if it corrects; a REJECT_FIXUP would spend Revelation's last OW-40 round). Two Fable checkers because T3B's I11 rework names two blind Fable lanes.
- Installed: build_launch.py -> 4d25de45be84cc0a, append_launch_row.py -> 98bcedece49c33e9 (attempt-id guard passed), BRIEF_FXA1/FXA2/FXB.template.md create-only; recorder test 4/4 GREEN; p0_gate ALLOW gained BRIEF_FXA1/FXA2/FXB {22:22} (T3B's row, quoted in each brief's receipt bullet) -> 721b64901ffcc036; C1 still scans 9, FX 0. Their briefs build once FX's outputs are copied to Rev/phase0_landed/FX.

CURSOR: phase = REV_P0_FX_WRA2_T4_RUNNING (unchanged).

## 2026-12-09T09:01:36Z (clock) - WRA2 landed (not_fit: 13:8 missed, vacuous self-tests); WRB launched

This section covers receipts lines 1-51 (50: WRA2 landing; 51: WRB launch; file sha after line 51 e266ba1dacf7ce84901996de8eac9c0b9e9007c8abbc4398d330bf58cf58180a).

WRA2 landed (blind Opus check of WR, by reading; agent a1b09288ec09fd8e9; 35 tool calls; builder runs 0 of 2): verdict not_fit on 3 DEFECTs (judgement): D1 a missed departure at 13:8 (WEB singular, RP relative plural, SBLGNT singular: the WEB follows SBLGNT; no rule reads relative pronouns; 13:8 sits on WR's own unread RP/SBLGNT list); D2 self-test cases that cannot fail (one vacuous, one tautological, ambiguity fixtures check only reading counts); D3 rules that guess (nouns/adverbs read as verbs; the -w ending rule at RP 2:13 and 22:17; measured: no candidate changes). Contract 16/18 met. Classes 13/13 agreed. All 32 RP/SBLGNT differences + 11:12 read: only 13:8 departs. Held sample 31 of 69 over 18 chapters: none. For the BOSS: 2:13, 3:3, 4:8, 21:5 (the WEB follows SBLGNT adding or dropping a pronoun; strategy rule 10 names 'speaker'). EOL-checked LF_CLEAN before the row. Copied to Rev/phase0_landed/WRA2 (wr_check_wra2.json 810ad1b72b84, final_message.md 3045992de777). Between the two checkers WR has two misses (20:13 from WRA1, 13:8 from WRA2) and one disputed class (21:26).

WRB (Fable BOSS on WR) launched: agent aa940f2f28a28c395 at 2026-12-09T09:01:10Z, brief de6b66a22b9b, message 8a16599fa7f5; p0_gate PASS last. In flight: FX, T4, WRB (3 of 3).

Fable weekly (get_usage about 08:57Z): 35% (all models 35%; reset 2026-12-14T14:00Z). Context of this session at 88%: compaction due; this cursor is the carrier.

CURSOR: phase = REV_P0_FX_T4_WRB_RUNNING. Next: FX lands -> EOL check, landing row, copy to Rev/phase0_landed/FX (spec_t3.py, stage/4 tools, check_role_tokens.mirror_edited.py, adapter_report.json, report.json, final_message.md), verify (apply_ruling-style re-stage of FX's spec from cwd SP; base_spec_amendments in a T2 mirror via apply_base_amend.py-style script against FX's mirror digest), build and launch FXA1 + FXA2 (installed; gate ALLOW has 22:22 for them), then FXB. WRB lands -> apply its ruling (builder corrections by guarded edit, re-run the builder and self-test), install the sweep output for W0. T4 lands -> run its generator and selfcheck on a copy of SP\Rev after FX's install. Fresh templates still owed (by generator): K1, K2 (gated on I06 closed by FXB), W0 (needs WRB's departure list and T1B's W1-W7). Scratch tools: apply_ruling.py (lists, duplicates, corrections_in_order, expected digests), apply_base_amend.py (amendment_ruling.amendments; adapt for FX's report.json base_spec_amendments dict shape).

## 2026-12-09T09:05:35Z (clock) - FX landed and verified (re-stage residual 0; I06 digest reproduced); FXA1 launched

This section covers receipts lines 1-53 (52: FX landing; 53: FXA1 launch; file sha after line 53 55e1bd8264a769e497626649d21d20af7e7d8e99e0a434524dd5e190d49c8b50).

FX landed (Opus, OW-40 fix-up round 1 of 2; agent a6b89dd8c28243835; 39 tool calls; all 43 pins matched). I11: 4 substitutions for check_marks.py + 3 for _test_marks_tools_rev.py appended to spec_t3.py (first 147035 bytes = the accepted spec); a named absence at a number with empty claim_readings now flags false_mark_absence_claim with a no-verse note and a no_verse_numbers field; an SBL chapter-12 absence reads SBLGNT's own 12:18. I06: one base_spec_amendment (9 substitutions to SUBS['check_role_tokens.py'], unique anchor) so sbl: entries at 12:18 take polarity and adjacency from SBLGNT's order; every other entry keeps WEB=RP. Lane-reported mirror tests: marks3d 32/32; _test_marks_tools_rev 1057/1057 (was 1020); check_role_tokens selftest 20 cases 0 failed 6 planted (was 17). T3B rows A, B, C flagged no-verse by check_marks; D caught by citation_sweep.
- ORCHESTRATOR-MEASURED at landing: EOL check LF_CLEAN on 9 outputs; re-stage of FX's spec_t3.py from cwd SP: residual 0, 4/4 staged tools byte-identical to FX's; FX's base_spec_amendment applied in a T2 mirror (apply_base_amend.py, via fx_amend_as_ruling.json): check_role_tokens sha 6e2108d55c14 = FX's mirror copy, base spec 072f5468dfb3 -> 696ccd7aca8f, the other 13 tools equal installed, selftest rc 0 with 20 cases. NOT YET re-run by me: _test_marks_tools_rev.py and check_marks on the j1 rows (FXA1 runs them; I re-run before install).
- Lane notes kept for FXB and the end review: read the specs in parts, not whole; report.json written at the end (E-29 departure, self-reported); own seams on the WEB face; an rp:/web: rival on 12.18/13.1 still passes adjacency (pre-existing); the sbl:12:18 pilcrow no-verse choice.
- Copied to Rev/phase0_landed/FX (9 files: spec_t3.py, stage/ x4, check_role_tokens.mirror_edited.py, adapter_report.json, report.json, final_message.md 48fc3dda7195). FXA1 and FXA2 briefs built: pin and message checks MATCH, 0 unreal refs each.

FXA1 (Fable checker, by running) launched: agent addce5dc239f03773 at 2026-12-09T09:05:10Z, brief a136baba0e79, message c7cf926f7485; p0_gate PASS last. FXA2 waits for a slot (in flight: T4, WRB, FXA1 = 3 of 3); its brief is built; rebuild and gate at launch.

CURSOR: phase = REV_P0_T4_WRB_FXA1_RUNNING. Next: first landing frees a slot -> FXA2 (build_launch --lane FXA2, scan, E-81, gate last). Then FXB once FXA1+FXA2 land. WRB lands -> apply ruling. T4 lands -> verify after FX's install.

## 2026-12-09T09:16:50Z (clock) - WRB accepted WR with corrections (reproduced); WR outputs and the 9-verse departure list installed; FXA2 launched

This section covers receipts lines 1-55 (54: WRB landing; 55: FXA2 launch; file sha after line 55 2b23c0d1bfba52f5b5b089e72e12241621060d88a9e7c93671993248fe73c061).

WRB landed (Fable BOSS on WR; agent aa940f2f28a28c395; 33 tool calls; 3 of 3 builder runs on its patched copy): ACCEPT_WITH_CORRECTIONS, no fix-up round spent. 5 UPHELD (20:13 and 13:8 missed; a never-run self-test counted as a pass; a tautological filter fixture; the 'nothing is guessed' claim withdrawn, 7 misread tokens recorded and pinned), 10 DISMISSED (21:26 ruled for WR), 1 ROUTED to the end review (whether the WEB renders a third Greek text at 5:10, 12:8, 13:8, 21:7, 21:26). The boss closed a gap neither checker had: all 147 holds read, no departure; count-swap over 404 verses found nothing beyond 20:13. EOL-checked LF_CLEAN on 7 outputs; copied to Rev/phase0_landed/WRB.
- ORCHESTRATOR-MEASURED: the 14 corrections K1-K14 (ruling's corrections_in_order = corrections.json, each find counted exactly once) applied to the landed builder 18ff9ad08373 give bab5c4c41fc0 = the boss's expected; two builds with --root SP\Rev give 0be65bc7176f, byte-identical to the boss's rerun output; self-test GREEN 42/42, 1 NOT RUN, selftest.json f82a5d619ba6 = expected.
- INSTALLED create-only in Rev/ after _inflight_pin_guard CLEAR: _build_web_rp_person_rev.py bab5c4c41fc0 (run it with --root SP\Rev; its DEFAULT_ROOT is the lane's mirror path), rev_web_rp_person.json 0be65bc7176f, rev_web_departures.v1.json 05db336be187 (the ruling's departure_list EXTRACTED byte for byte with its note and the routed item): 9 verses, translation_choice 2:27, 5:10, 6:14, 8:7, 16:4, 20:13, 21:7; follows_other_greek 12:8, 13:8; 13:1 not listed (WEB follows RP).
- For the orchestrator from WRB (carry to W0 and the Phase 0 close): verse-division differences at 2:27/2:28 (boss-measured) and 17:9 (WRA2-reported) lie outside the offset map's two zones; no lane has swept speaker changes (strategy rule 10 names 'speaker'); schema notes (an added subclass key; exact_correction ids point into corrections_in_order).

FXA2 (Fable checker, by the code) launched: agent af3c2a52d2c7ed85a at 2026-12-09T09:15:38Z, brief 86589f3baf80, message 56ba428d492e; p0_gate PASS last. In flight: T4, FXA1, FXA2 (3 of 3).

CURSOR: phase = REV_P0_T4_FXA1_FXA2_RUNNING. Next: FXA1+FXA2 land -> FXB (Fable BOSS; brief template installed). T4 lands -> verify after FX's install. W0 template (fresh, by generator) can now be written: pins rev_web_departures.v1.json, WRB's three orchestrator notes, T1B's W1-W7, T3B's routed writer bindings, SB's items 3/5/6. Open: the 2:27/2:28 and 17:9 division question goes to the Phase 0 close list.

## 2026-12-09T09:17:45Z (clock) - FXA1 landed (not_fit: D1 range ends never read; FX otherwise reproduced)

This section covers receipts lines 1-56 (56: FXA1 landing; file sha after line 56 4c9775f0020698f06f5f866cee8abd86e9685b85bc7f8ba25033fae9d49d06e4).

FXA1 landed (blind Fable check of FX, by running; agent addce5dc239f03773; 37 tool calls; 2 of 2 stage runs): verdict not_fit on 1 DEFECT, everything FX claimed reproduced (re-stage residual 0; check_role_tokens 6e2108d55c14; marks3d 32/32; marks test 1057/1057 with 870 vectors; role-token selftest 20/0/6; FX's new checks fail 31 against the installed check_marks, so they are not vacuous; the installed test fails exactly the 3 flipped vectors against FX's check_marks; 135 adversarial rows, one unexpected = its own wrong expectation: TB's 12.18/13.1 fixture already passed on the installed tool, so it does not discriminate).
- D1: a range's written end is never read: 'No SBL sign stands at 12:17-18.' and its sbl: form pass check_marks and the suite (the sbl: form is a false denial: SBLGNT's 12:18 carries a sign); '22:20-22' drops its end too. Cause: _range_items expands on the WEB order and drops the written end (FX left it unchanged). Exact correction: 2 unique find/replace edits in FX's spec_t3.py, staged and tested by the lane (residual 0; 32/32; 1057/1057; only range rows change; candidate spec 1e74e4e2b717); no vector added. Options for FXB: inside I11 and fix / outside T3B's scope / accept with D1 open gating the writer wave.
- End-review items (8 in the JSON): I11's criterion now flags other-book numbers and decimals in an absence clause ('Ezek 38:2', 'Dan 7:28', '0.75'); sbl:13.1 close:far and sbl:12.17 onset:far still pass on WEB order; an sbl:12.18 :merge rival can never pass.
- EOL-checked LF_CLEAN on 5 outputs; copied to Rev/phase0_landed/FXA1 (fx_check_fxa1.json 7b587c84ab38, final_message.md 792d828f6080, candidate_correction_D1.json cbb98ed3f0aa, candidate_result_D1.json 36b4d97d4058, spec_t3.py 1e74e4e2b717). FXB's pins name the first two; the D1 candidate is inside fx_check_fxa1.json.

Free slot: W0 pins Rev/tools/TOOLKIT.md (installed only after T4 lands and is verified), and K1/K2 need T4 too; FXB needs FXA2. So the slot stays empty until FXA2 or T4 lands. In flight: T4, FXA2 (2 of 3).

CURSOR: phase = REV_P0_T4_FXA2_RUNNING. Next: FXA2 lands -> record, copy, build FXB (pins FXA1+FXA2 landed), gate, launch. T4 lands -> install FX first (after FXB), then run T4's generator + selfcheck on SP\Rev's copy. W0's template is still the stale Romans draft: write fresh by generator before its lane.

## 2026-12-09T09:20:20Z (clock) - T4 landed; its toolkit reproduces on real inputs but the selfcheck is RED there (7 predecessor-number hits)

This section covers receipts lines 1-57 (57: T4 landing; file sha after line 57 93040b228faa756566278bc99dff7512080d03282836d0fd3f2c56d5b214f577).

T4 landed (Opus build; agent ad74685e7120ca94b; 55 tool calls by the notification, 57 by its message): generator 4 of 6 runs, TOOLKIT.md 367 lines; selfcheck final GREEN 173/173 in its mirror with the 36 unpinned predecessor JSONs and John's toolkit declared --absent-ok; broken copies all exit 1 by the intended pin. E-65 floor blind spots measured present, none fixed. Findings: pmarks_Rev 'Every ref is WEB.' yet lists Rev.12.18; rev_lib's docstring still allows a skeleton quote (citation_sweep makes it RED); 'NU' absent from citation_sweep (the WEB footnote at 13:1 names NU); RP 9 U+003B in 8 verses, no U+037E; SBLGNT 1 U+037E (15:4) + 7 U+003B in 7 verses; a new docstring-quote section the chapter:verse check skips (a narrowing, for Fable). EOL-checked LF_CLEAN on 9 outputs; copied to Rev/phase0_landed/T4 (gen_toolkit_rev.py 4aff85aeba31, _toolkit_selfcheck.py a51b1b18f971, TOOLKIT.md 011fede68cea, report.json c369593686af, final_message.md b1aed9bbcb63, runs.jsonl, e65_floor_measure.json, inputs_verified.json, progress.json).
- ORCHESTRATOR-MEASURED on the real inputs (trial tree = copy of SP/Rev top-level files + tools + tool_specs + all 38 predecessor files the selfcheck names + greek_lib; nothing written in SP; tools are PRE-FX): the generator (invocation: python -B gen_toolkit_rev.py TOOLKIT.md from Rev/tools; it takes the output path as argv[1]) writes TOOLKIT.md 011fede68cea = the lane's, byte for byte. The selfcheck is RED, 130 of 137 (0 declared unread, 7 e65 exemptions declared): 7 predecessor-only-number failures: citation_sweep.py and spec_t1.py [107, 113, 115, 118, 121, 122, 209, 220, 233] = the manuscript-number regex (papyri/uncials at citation_sweep lines 97 and 103: false hits); _test_tools_rev.py [115]; _test_marks_tools_rev.py [318]; _adapt_tools_rev.py [437, 879] and spec_t3.py [310, 879] (predecessor totals as lineage); TOOLKIT.md line 218 [118, 121, 122] (its description of that regex). Saved: scratch trial_T4/selfcheck_on_sp_preFX.json. Ruling on each exemption belongs to the K1/K2 review and its Fable boss (OW-42); the orchestrator does not patch the lane's code.

CURSOR: phase = REV_P0_FXA2_RUNNING (1 of 3 in flight). Next: FXA2 lands -> FXB. After FXB: install FX, regenerate the toolkit in a fresh trial tree (post-FX), then K1/K2 (fresh Revelation templates by generator; targets: the 7 RED exemptions measured on SP, T4's findings and narrowing, T3B's C5, T1B's two new sweep arms, I06 closed) and a K boss (KB). W0 needs TOOLKIT.md installed (after KB).

## 2026-12-09T09:25:21Z (clock) - FXA2 landed (not_fit: D1 confirmed, D2 new); FXB (Fable BOSS) launched

This section covers receipts lines 1-59 (58: FXA2 landing; 59: FXB launch; file sha after line 59 198176763dd283034fc2fc988af69859335e323d5b29e80824bed8198e3f7e4e).

FXA2 landed (blind Fable check of FX, by the code; agent af3c2a52d2c7ed85a; 39 tool calls; 1 stage run): verdict not_fit on 2 DEFECTs, both scope judgements for the BOSS. Clauses 13 of 14 met. D1 = the range-end gap ('No SBL sign stands at 12:17-18.' passes; _range_items drops 12:18 and 22:22), found independently of FXA1. D2 (new): a true absence at a real verse is now flagged when its clause cites another book's number that is no Revelation verse ('No pilcrow stands at 12:14, unlike the break at Dan 7:28.' -> Rev.7.28 'no verse on any face'); it fails closed (FXA1 listed the same effect as an end-review item, not a DEFECT). No weakened arm; untouched tools byte-equal. Reproduced: 53 pins, stage residual 0 with FX's 4 digests, 32/32, 1057/1057, 20/0/6, amendment -> 6e2108d55c14, 31 of 37 new checks fail on the installed tool. For the BOSS: sbl:12.17 rival:far still flagged not adjacent; web:13.1 rival:near passes by chapter roll-over; I06's 12.18/13.1 fixture and planted case would pass without the fix (inferred; FXA1 measured the fixture). EOL-checked LF_CLEAN on 5; copied to Rev/phase0_landed/FXA2 (fx_check_fxa2.json 6c1cc73bca62, final_message.md 130f0e2c604d, delta_01.json, probes_marks.jsonl, probes_role.jsonl).

FXB (Fable BOSS on FX) launched: agent a659158d956c649c7 at 2026-12-09T09:24:56Z, brief e59f1fcbbad8, message c77a7604db1d; build MATCH/MATCH, 0 unreal refs, E-81 0 in flight before, p0_gate PASS last. In flight: FXB (1 of 3). Both checkers agree D1 stands; a REJECT_FIXUP would spend Revelation's last OW-40 round.

CURSOR: phase = REV_P0_FXB_RUNNING. Next: FXB lands -> apply its ruling (apply_ruling.py-style for spec_t3 corrections_in_order with expected digests; apply_base_amend.py for base_spec_amendments_final vs expected_check_role_tokens_sha256), install (extra-spec --install for the T3 tools; base spec + check_role_tokens via _replace_inplace), re-run the j1 suite (all 4 rows must flag) and every test, then regenerate the toolkit in a fresh trial tree post-FX and write K1/K2/KB fresh by generator.

## 2026-12-09T09:29:13Z (clock) - K1/K2/KB written fresh for the generated toolkit; templates installed (one overwrite-before-look slip, contained)

This section covers receipts lines 1-59 (no row added).

K1, K2 and KB written fresh by gen_k.py (whole texts, no sed) for a GENERATED toolkit under OW-42: K1 (Fable, by the bytes: every figure, absence and number re-measured; the seven E-65 floor failures read line by line; may run the candidate generator and selfcheck in its mirror), K2 (Fable, by the code: tool contracts and write sites; the four ruled changes T3B C5, T1B's two arms, FX as FXB ruled, TB's I13/I09; generator computed-vs-typed; selfcheck pins; the docstring-quote section's narrowing; the E-65 guard and the seven exemptions; T4's NU / skeleton-docstring / fixture write-site findings), KB (Fable BOSS: rules every item and every floor failure; corrections only to gen_toolkit_rev.py or _toolkit_selfcheck.py, never TOOLKIT.md; measures a GREEN selfcheck on a full mirror with no input declared unread; expected gen/selfcheck/toolkit digests; installed-tool faults routed). Candidate location: Rev/toolkit_candidate/ (gen_toolkit_rev.py, _toolkit_selfcheck.py, TOOLKIT.md, gen_on_sp.json, selfcheck_on_sp.json), created by the orchestrator after FX's install. The builder block (blk_mesh_builder12.txt) parses the selfcheck's PREDECESSOR_JSON, PREDECESSOR_TOOLKITS, TOP_JSON and OWN_PY from the candidate at build time, so it and the recorder block (KB) are installed only once the candidate exists (the recorder guard refuses a builder/recorder id mismatch).
- Installed now: BRIEF_K1.template.md -> 1f906dbe7c01, BRIEF_K2.template.md -> 481317799e3d (both by _replace_inplace), BRIEF_KB.template.md 8a3580e5dcf2 (create-only).
- SLIP (overwrite before look): I replaced the installed K1/K2 templates (fd2a341962a6, 36946256dce5) assuming they were the scratch drafts; they were an earlier in-place revision. Contained: _replace_inplace kept .pre_fd2a341962a6 and .pre_36946256dce5; their diff against the drafts (.pre_33aa61bd7eed, .pre_ad840faae154) is only the OW-42 role relabel (Fable CHECKER; a Fable BOSS rules; OW-28 still applies), which the fresh templates carry. No content lost. Prevention: diff an installed target against its known source before any _replace_inplace of a template. E-candidate for the close.

CURSOR: phase = REV_P0_FXB_RUNNING (unchanged).

## 2026-12-09T09:39:06Z (clock) - FXB accepted FX with corrections (reproduced, installed; I11 and I06 closed); toolkit candidate regenerated; K1 and K2 launched

This section covers receipts lines 1-62 (60: FXB landing; 61: K1 launch; 62: K2 launch; file sha after line 62 8b10821ec608332f3f1c4402cfdd34a215a7309ddcd791d296640de6f378e34d).

FXB landed (Fable BOSS on FX; agent a659158d956c649c7; 43 tool calls): ACCEPT_WITH_CORRECTIONS, no fix-up round spent (OW-40 round 2 unused). 1 UPHELD (F01 = D1 range end), 13 DISMISSED (10 routed to the end review, 5 writer-brief bindings; F02 = FXA2's D2 dismissed: fails closed). Corrections C1-C4 on FX's spec_t3.py; I06: FX's amendment final. EOL-checked LF_CLEAN on 6; copied to Rev/phase0_landed/FXB (fx_ruling_fxb.json 659596a8e0a7, final_message.md 2f7c95f01043, spec_t3.py 228ea4d5c4c2, corrections.json, amendments_final.json, delta_001.json).
- ORCHESTRATOR-MEASURED: apply_ruling.py FX (patched to resolve an exact_correction written as ids into corrections_in_order; it refuses an unknown id) applied C1-C4 to Rev/phase0_landed/FX/spec_t3.py (517cf5f2b486): corrected spec 228ea4d5c4c2 = expected; staged check_marks 7a00a749c010, _test_marks_tools_rev c36d63901b39, normalizer and suite runner all = expected; residual 0; mirror tests marks3d 32/32, marks test 1077/1077 (879 vectors). FXB's base_spec_amendments_final == FX's amendment.
- INSTALLED (each target's before-digest checked against the recorded value first; _inflight_pin_guard CLEAR on Rev/tools and Rev/tool_specs; _replace_inplace): Rev/tools/_adapt_tools_rev_spec.py 072f5468dfb3 -> 696ccd7aca8f; Rev/tools/check_role_tokens.py 90a6340bc479 -> 6e2108d55c14 (mirror selftest 20 cases rc 0); Rev/tool_specs/spec_t3.py ad4355aa4ab0 -> 228ea4d5c4c2; Rev/tools/check_marks.py e97338710680 -> 7a00a749c010; Rev/tools/_test_marks_tools_rev.py ac61092ac44e -> c36d63901b39. Full re-stage from SP: base 14 tools, T1 2, T3 4, residual 0 each, all 20 equal installed.
- I11 RECEIPT (MEASURED, installed tools, scratch i11_post on T3B's j1 rows): row A flagged by check_marks (false_mark_absence_claim, no verse on its face); B by check_marks + citation_sweep; C by check_marks (+ its pre-existing symmetry gap); D by citation_sweep (span end names no WEB verse). 4 of 4 (before FX: only citation_sweep on B and D). I11 CLOSED. I06 CLOSED (installed at the boss's digest). TB's K1/K2 gate lifts.

Toolkit candidate (post-FX): trial tree trial_T4_post (copy of SP/Rev top files + tools + tool_specs + 38 predecessors + greek_lib; landed T4 gen + selfcheck): generator -> TOOLKIT.md 0eca2acf2834 (369 lines; pre-FX 011fede68cea); selfcheck RED 130/137, same 7 E-65 floor failures, 0 declared unread, 7 exemptions declared. Created Rev/toolkit_candidate/ (create-only, LF): gen_toolkit_rev.py 4aff85aeba31, _toolkit_selfcheck.py a51b1b18f971, TOOLKIT.md 0eca2acf2834, gen_on_sp.json 6a589bb125ae, selfcheck_on_sp.json b124fff16842.
- Builder/recorder blocks 12 installed via retrofit (lane KB; K1/K2 re-cut to the candidate, the rulings and the selfcheck's full read set parsed from the candidate): build_launch.py -> 961a41af9aaf4753, append_launch_row.py -> 35bcdda6a876fb7d; recorder test 4/4; K1 87 pins, K2 93 pins; both MATCH/MATCH, 0 unreal refs.
- K1 (Fable, bytes) launched: agent ab92f1883fb0cbc67 at 2026-12-09T09:38:16Z, brief 1a4bef264485, message db350ae24570. K2 (Fable, code) launched: agent a83e9a33141ecf5b9 at 2026-12-09T09:38:32Z, brief 39f1f05d59dd, message 909eb538d2e2. p0_gate PASS last for each; E-81 before each.

CURSOR: phase = REV_P0_K1_K2_RUNNING. Next: both land -> record, copy to Rev/phase0_landed/K1 and K2, build KB, launch. KB rules -> apply corrections to the candidate gen/selfcheck, regenerate on a fresh trial tree, require GREEN with nothing unread and KB's digests, then install gen_toolkit_rev.py, _toolkit_selfcheck.py and TOOLKIT.md into Rev/tools (create-only). Then W0 (fresh template by generator; pins Rev/tools/TOOLKIT.md, rev_web_departures.v1.json, T1B W1-W7, T3B and FXB writer bindings, WRB's notes), then the Phase 0 close.

## 2026-12-09T09:42:12Z (clock) - W0 rewritten fresh (stale Romans draft replaced) and launched beside K1/K2

This section covers receipts lines 1-63 (63: W0 launch; file sha after line 63 a8b6d415f76585d52b41a2c6af8f066135215845e4ab42d82b30da0ebad578d7).

W0 rewritten fresh (gen_w0.py) and launched in the free slot, in parallel with K1/K2 (speed-first; the installed tools are final for Phase 0; the toolkit it reads is the candidate under review, and W0 re-derives every fact from bytes or source). The scratch draft tpl_W0.md (never installed) was a Romans token swap ('ROMANS WRITER WAVE', 16 chapters, 433/430, Romans' C1-C10, zones 14:24-26/16:25, OW-25). The fresh template carries Revelation's own: 10 parts (W1 20, W2 51, W3 25, W4 39, W5 54, W6 40, W7 49, W8 52, W9 34, W10 40; sum 404, read from strategy_plan_Rev.json); §10's fifteen conventions C1-C15 (arms from the §10 text, ASSUMED labels for readings; the row schema fixed by the port and reported, since §10 says it was UNAVAILABLE to the strategy lane); SB's port obligations (items 2 and 4 of orchestrator_obligations_not_gating_acceptance: §3 attribution lines, §5 series register and §6 unit_type table copied into every writer brief; C1 as corrected with must-pass cases at 3:14 and 11:15 and one-verse cases at 11:14 and 22:21, [fn]-tolerant collation, the onset arm reading the claim); the writer bindings rendered by the builder from the pinned rulings (T1B writer_brief_rules 7, T3B writer_brief_bindings 7, FXB writer_brief_bindings 5) and the part's own entries of rev_web_departures.v1.json (9 verses); receipts to rev_writer_attempt_receipts.jsonl with the recorder/builder attempt-id guard.
- Installed: builder W0 override (drops campaign/grader_models.v1.json and Rev/tools/TOOLKIT.md; pins Rev/toolkit_candidate/TOOLKIT.md placed at Rev/tools in the mirror, the departure list, and the SB, T1B, T3B and FXB rulings) -> build_launch.py a4d59e48d4149aea; recorder CATCHER for W0 updated to the Fable checks + BOSS -> append_launch_row.py d3a56f93edd9a2fd; BRIEF_W0.template.md create-only 2d0185be87d4. Recorder test 4/4; W0 45 pins, MATCH/MATCH, 0 unreal refs, no OW-25 or grader carrier in the brief.
- W0 (Opus) launched: agent a3dd8f69d431d38cc at 2026-12-09T09:41:47Z, brief c527f49f7fc8, message 9f9296ff9c70; E-81 then p0_gate PASS last. In flight: K1, K2, W0 (3 of 3).
- Fable weekly (get_usage about 09:39Z): 39% (all models 38%; reset 2026-12-14T14:00Z).

CURSOR: phase = REV_P0_K1_K2_W0_RUNNING. Next: K1+K2 land -> KB (Fable BOSS; brief template installed; builder entry live). W0 lands -> W0's check lanes (two blind Fable lanes + a Fable BOSS; templates to write by generator, like gen_fx_checks.py) and a re-run of its harness and dry-runs on the real tree after the toolkit's install.

## 2026-12-09T09:44:39Z (clock) - Near-miss: directory targets made the in-flight guard print false CLEARs (no harm; audited); W0 check templates installed

This section covers receipts lines 1-63 (no row added).

NEAR-MISS (guard usage), found before harm: campaign/_inflight_pin_guard.py matches EXACT file paths (check(): pins_for(...).get(rel(target))). I had passed DIRECTORY targets (Rev/phase0_lanes, Rev/tools, Rev/tool_specs, Rev, Rev/phase0_landed), which can never match a pin, so every such run printed CLEAR whatever was pinned. Caught at 09:4x when staging the W0-check retrofit: W0 (in flight) pins Rev/phase0_lanes/build_launch.py; --target Rev/phase0_lanes said CLEAR, --target Rev/phase0_lanes/build_launch.py says PINNED. The retrofit was NOT installed; it waits for W0's landing.
- Sibling audit (receipts lines 28-63, this session's in-place replacements vs the in-flight set and each in-flight brief's pins, by grep of BRIEF_<lane>.md): 08:53Z I13 + T1/T3 installs (in flight WRA2: pins none of them); 08:54Z T4 override of build_launch.py (FX, WRA2: neither pins it); 08:56Z build_launch.py, append_launch_row.py, p0_gate.py (FX, T4, WRA2: none pins them); 09:28Z K1/K2 templates (FXB: no); 09:35-09:38Z FX install + KB retrofit (nothing in flight); 09:41Z W0 override (K1, K2: neither pins build_launch.py or append_launch_row.py). No pinned file was changed under an in-flight lane. Create-only writes into new paths cannot hit a pin. Not audited: events before receipts line 28 (earlier session).
- Controls now: every guard run names each file to be replaced as its own --target (never a directory). After W0 lands (W0 pins the guard itself): patch _inflight_pin_guard.py so a directory target matches every pin under it (fail-closed), with a selftest vector, by _replace_inplace after an exact-file guard run. E-candidate and DAD candidate for the close (a guard that cannot see its input class prints a false CLEAR).
- Prepared, held: W0A1 (Fable, by running: harness, at least 60 own rows against every arm, dry-runs of all ten parts with binding/departure/strategy-copy checks, a real brief, receipt scripts incl. an id-mismatch recorder), W0A2 (Fable, by the strategy text: C1-C15 clause by clause, SB obligations, bindings read not retyped, the port), W0B (Fable BOSS). Templates installed create-only now (exact-file guard CLEAR): BRIEF_W0A1/W0A2/W0B.template.md. Builder/recorder blocks 13 (scratch blk_mesh_builder13.txt, blk_mesh_recorder13.txt; staged as mesh_build_launch.py / mesh_append_launch_row.py) wait for W0's landing.

CURSOR: phase = REV_P0_K1_K2_W0_RUNNING. Next: K1+K2 land -> KB. W0 lands -> install blocks 13 (retrofit re-run on the then-current builder/recorder digests), patch the guard, W0A1+W0A2, then W0B.

## 2026-12-09T09:52:55Z (clock) - K1 landed (not_fit: 2 exact + 1 judgement; all 7 floor failures false hits)

This section covers receipts lines 1-64 (64: K1 landing; file sha after line 64 32d7c81ee3a92f9b9346ea2a764163d42b9ab293cc71d15ae293900a1dcfcc01).

K1 landed (blind Fable review of the generated toolkit, by the bytes; agent ab92f1883fb0cbc67; 48 tool calls): not_fit on 3 DEFECTs: D1 (low, exact) TOOLKIT line 32 credits the offset map's obligation_on_consumers with a rule it does not state; D2 (low, exact) line 198 counts 76 U+2019 apostrophes where 9 close the nine U+2018 quotations (67); D3 (judgement, 3 options) the TOOLKIT.md floor pin never reads E65_EXEMPT, so its two hits (155, 174: write-site line numbers of Revelation tools) cannot be exempted and would recur whenever a tool is amended. Facts 121 confirmed / 2 defect; numbers 288 audited (277 rev_measured, 0 neither, 0 lineage, 11 'label', a class the brief did not define). All seven floor failures reproduced (RED 130/137) and ruled false hits, no breach; 27 exact E65_EXEMPT entries given. Generator rerun reproduces TOOLKIT 0eca2acf2834. EOL-checked LF_CLEAN on 7; copied to Rev/phase0_landed/K1 (toolkit_review_k1.json 912ad83e2451, final_message.md 961e6f1147d3, five deltas).
- Pin gap in my K brief: _validate_strategy_rev.py reads Rev/rev_start_readiness.v1.json, which the K pins lacked; K1's validator run stopped on FileNotFoundError and K1 checked the strategy against the plan directly. The builder is pinned by W0 (in flight), so KB is built without that pin; noted for KB and for the builder fix after W0 lands.

CURSOR: phase = REV_P0_K2_W0_RUNNING. Next: K2 lands -> KB. W0 lands -> blocks 13, guard patch, W0A1/W0A2.

## 2026-12-09T09:58:05Z (clock) - K2 landed (not_fit: 6 exact; GREEN with its 17 edits); KB (Fable BOSS) launched

This section covers receipts lines 1-66 (65: K2 landing; 66: KB launch; file sha after line 66 19520e801cb66ac9316101d385614ef70237624eda212586f1faa3bc4e49ddbe).

K2 landed (blind Fable review of the generated toolkit, by the code; agent a83e9a33141ecf5b9; 52 tool calls): not_fit on 6 DEFECTs, all with exact corrections (17 find/replace edits across gen_toolkit_rev.py and _toolkit_selfcheck.py; lane-measured: applied in a second mirror, the generator writes TOOLKIT 96ccf4a6b9d3 and the selfcheck is GREEN 137/137). D1 the 'no CR byte' check cannot fail; D2 TOOLKIT line 234 contradicts its own write-site row; D3 ruled changes not described (T1B TAIL REF / PROSE REF arms, T3B C5, TB I13 device gate and I09); D4 = K1's D3 (TOOLKIT.md floor hits 155/174 unexemptable); D5 'subprocess sites: 12' miscounts; D6 the prose dual-pair arm is listed RED but returns GREEN (measured). Named targets: code does what each ruling says 8/8; toolkit states it truly 4/8. E-65: all seven false hits (agreeing with K1), 25 E65_EXEMPT entries; a further blind spot (an exemption's context need only appear in the same string constant). T4's three findings confirmed. Open for the BOSS: C5's door (a verse number in another row field still discloses the onset pilcrow); tool facts checked only when the generator runs; a bare prose '12:18' with no absence phrase passes citation_sweep; check_marks with no file argument prints GREEN.
- EOL: _eol_digest_audit --check found CRLF in lane_K2/fx/selfcheck_fixed.json, though K2's message says all files are LF-only. Digests recorded on LF bytes (outputs_digest_basis); copied LF to Rev/phase0_landed/K2 (toolkit_review_k2.json dd16564f26bf, final_message.md ab69385e2700, k2_corrections.json a845aba8bfc9, k2_delta_001.json, fx/TOOLKIT_k2fix.md 96ccf4a6b9d3, fx/selfcheck_fixed.json 1d2bbe005925 LF). A lane self-report contradicted by measurement: for KB's lane-quality view and the close.

KB (Fable BOSS on the toolkit) launched: agent a80bd7dfa270b0e40 at 2026-12-09T09:57:34Z, brief 72bb49cb581d (99 pins), message 7cbbf5db65e4; build MATCH/MATCH, 0 unreal refs, E-81 then p0_gate PASS last. In flight: W0, KB (2 of 3). KB lacks the Rev/rev_start_readiness.v1.json pin (builder pinned by W0; K1 showed the strategy validator needs it).

CURSOR: phase = REV_P0_W0_KB_RUNNING. Next: KB lands -> apply corrections_in_order to the candidate gen/selfcheck (by script, each find counted once), regenerate on a fresh trial tree from SP, require GREEN with nothing unread and KB's three digests, then install gen_toolkit_rev.py, _toolkit_selfcheck.py and TOOLKIT.md into Rev/tools create-only (exact-file guard first). W0 lands -> blocks 13, guard patch, W0A1/W0A2.

## 2026-12-09T09:58:58Z (clock) - KB applier prepared; rehearsal with K2's corrections is GREEN 137/137 on the real inputs

This section covers receipts lines 1-66 (no row added).

Prepared the KB applier (scratch apply_kb.py RULING OUTNAME): refuses unless ACCEPT/ACCEPT_WITH_CORRECTIONS; applies corrections_in_order to Rev/toolkit_candidate's generator and selfcheck (each find counted once at its turn); compares expected_gen_sha256 / expected_selfcheck_sha256; builds a trial tree from SP (Rev top-level files, tools, tool_specs, every predecessor the corrected selfcheck names, greek_lib); regenerates TOOLKIT.md and compares expected_toolkit_sha256; runs the selfcheck in full and requires GREEN with nothing declared unread; writes only under OUTNAME.
- REHEARSAL (MEASURED, not a ruling): K2's 17 corrections (k2_corrections.json apply_in_order) as a mock ruling -> all 17 applied; generator 1d7af355e177 and selfcheck 2953e24fb368 = K2's corrected_sha256; TOOLKIT.md 96ccf4a6b9d3 = K2's fx/TOOLKIT_k2fix.md; selfcheck GREEN 137/137 on the real inputs with 0 declared unread. K2's correction set reproduces on SP; K1's D1/D2 (TOOLKIT line 32 and the apostrophe count) are not in K2's set, so KB's set will differ.

CURSOR: phase = REV_P0_W0_KB_RUNNING (unchanged).

## 2026-12-09T10:07:56Z (clock) - KB accepted the toolkit with 22 corrections (reproduced); toolkit installed GREEN 137/137; strategy validator GREEN on SP

This section covers receipts lines 1-67 (67: KB landing; file sha after line 67 5f4afa737d2a3537c24be86350183239c71ff42c7174548de4f4a832fc2ef534).

KB landed (Fable BOSS on the generated toolkit; agent a80bd7dfa270b0e40; 36 tool calls): ACCEPT_WITH_CORRECTIONS, no fix-up lane (OW-40 round 2 unused). 20 items: 12 UPHELD, 8 DISMISSED; 6 tool faults routed. All 7 E-65 floor failures false hits. 22 corrections in order (K2's 17, K1's D1/D2, KB-1..3). EOL-checked LF_CLEAN on 6; copied to Rev/phase0_landed/KB (toolkit_ruling_kb.json 917cb12f50c7, final_message.md 5010844d1fa8, corrections_in_order.json 09ec8eb205e5, corrected/ x3).
- ORCHESTRATOR-MEASURED (apply_kb.py on a fresh trial tree from SP, 38 predecessors read): all 22 applied, each find once at its turn; generator 74facff1e932, selfcheck 2953e24fb368, TOOLKIT.md 6cfcc144f2f2 = the three expected digests; selfcheck GREEN 137/137, 0 declared unread, 0 failed = expected_selfcheck_result.
- INSTALLED create-only into Rev/tools (exact-file guard CLEAR on each of the three targets): gen_toolkit_rev.py 74facff1e932, _toolkit_selfcheck.py 2953e24fb368, TOOLKIT.md 6cfcc144f2f2. The installed selfcheck run in place in SP: GREEN 137/137, unread [], failed []. Rev/toolkit_candidate stays as the reviewed candidate's record.
- KB's gap closed by the orchestrator: Rev/_validate_strategy_rev.py --md Rev/book_strategy_Rev.md --plan Rev/strategy_plan_Rev.json on SP: GREEN, problems [] (scratch strategy_validator_sp.txt).
- KB bindings kept: regenerate TOOLKIT.md and re-run the selfcheck after any amendment of a scanned tool (nothing else guards the tool facts); gen and selfcheck stand in Rev/tools when the generator runs. Routed tool faults (R3, R5 -> the writer brief; R1, R2, R4, R6 -> the writer wave's gate):
  R1 | writer wave's gate: an E-44 docstring am | its docstring's port note still says citation_sweep is 'absent until it lands, so it is a dead member and RED under D1'; citation_sweep.py is installe
  R2 | writer wave's gate once the real row sch | rule 2 after C5: a verse number in any other string field of the row (chunk_id, title) still discloses an RP pilcrow; and with no file argument it rea
  R3 | writer brief (write SBLGNT's verse as sb | a number written 12:18 in prose with no 'Rev.' is read by no arm of it (only check_marks' absence arm sees that form); the token NU is absent from CRO
  R4 | writer wave's gate: never digest those r | they write their reports with write_text and no newline argument, so on Windows the reports carry CR bytes (E-73).
  R5 | writer brief (name the device in Latin l | the :interior device gate is lexical: an ordinary word (letter, hearing, vision, sealed, victory) meets it, a device named only in Greek does not; the
  R6 | E-44 docstring amendment at the writer w | its docstring still allows a skeleton-level SBLGNT quote that citation_sweep makes RED (T4 F2), and says 'every ref WEB = RP numbering' against pmarks
  W0 was launched before KB, so its writer brief template does not carry R3/R5: they go to W0's checkers and boss (W0B) as named items, or into the writer briefs at the wave.
- Gaps KB named, open: C5 against the real row schema (W0 fixes the schema); the ledger entries the toolkit cites (no lane read them); seven tools reviewed by docstring.

CURSOR: phase = REV_P0_W0_RUNNING (1 of 3). Phase 0 remaining: W0 -> W0A1/W0A2 -> W0B -> install writer tooling; the guard patch (after W0 lands); then the Phase 0 close (carry: 2:27/2:28 and 17:9 division differences; speaker sweep; RP chapter-opening pilcrow check C2-D1; KB's routed faults; E-candidates and DAD candidates).

## 2026-12-09T10:08:54Z (clock) - C2-D1 closed: chapter-opening pilcrows are absent in the published RP csv corpus-wide (measured)

This section covers receipts lines 1-67 (no row added).

C2-D1 follow-up (SB: the cause of 'no chapter's first verse carries an RP verse-start pilcrow' was UNAVAILABLE because the RP source was not pinned to the lanes). Orchestrator measurement, read-only:
- MEASURED: greek_substrate/byzantine_rp_PRIMARY/REV.csv sha256 ed98308c4113... equals the digest STAGING_RECEIPT.v1.json records for source_url byztxt/byzantine-majority-text v3.3.2 csv-unicode/ccat/no-variants/REV.csv (receipt tier MEASURED at staging); greek_substrate/_stage_and_verify.py has no pilcrow or paragraph handling (grep: no hit). So staging did not remove anything; the file is the published file.
- MEASURED: in REV.csv, 65 verse-initial pilcrows and 15 mid-verse ones; no chapter's first verse starts with one; 2:1 and 3:1 carry mid-verse pilcrows only.
- MEASURED across all 29 staged RP csv files: 263 chapters, 0 chapter-first verses with a verse-start pilcrow, against 851 verse-start pilcrows in 7968 verses.
- INFERRED: the published csv never marks a paragraph at a chapter's first verse (a chapter start is left unmarked), so the absence carries no information, as SB's K13 already binds. Cause moves from UNAVAILABLE to 'a convention of the published source file, measured corpus-wide; the reason for the convention INFERRED'. C2-D1 CLOSED for the Phase 0 close list; nothing in SP changed.

Toolkit state: Rev/tools/gen_toolkit_rev.py 74facff1e932, _toolkit_selfcheck.py 2953e24fb368, TOOLKIT.md 6cfcc144f2f2, selfcheck GREEN 137/137 in place. Fable weekly 42%, all models 40% (get_usage at about 10:10Z; reset 2026-12-14T14:00Z).

CURSOR: phase = REV_P0_W0_RUNNING (1 of 3; nothing else is launchable before W0 lands: W0A1/W0A2/W0B check W0's outputs).

## 2026-12-09T10:25:16Z (clock) - W0 landed (ngram7 attribution blocker measured); W0A1 and W0A2 (Fable checkers) launched

This section covers receipts lines 1-70 (68: W0 landing; 69: W0A1 launch; 70: W0A2 launch; file sha after line 70 c8b73f9bb232308aced65f9ffa320af03dbdfa8644adbec468e9b419591e46e6).

W0 landed (Opus writer-tooling port; agent a3dd8f69d431d38cc; 84 tool calls): six writer-lane files plus gen_receipt_scripts.py, all in OUT. Lane-measured: 45 pins matched; harness 143 cases (107 must-fail, 36 must-pass) 0 failed; dry runs W1-W10 clean (34 pins equal, each part's own departures, 19 bindings); 'Rom' injection REFUSED; real W5 build MATCH after re-pointing the mirror's ledger path; receipt scripts append and refuse as required. BLOCKER (measured by W0): strategy section 8 rule 2 puts the section 3 attribution lines verbatim in every row with Greek or WEB English; ngram7.py strips only the two licence strings, so at 10+ rows the attribution grams make it RED (HARD) (38/38 on fixture rows). For W0A1/W0A2 and the W0B ruling; not patched. Deviations and a self-caught digest-from-memory near-miss disclosed in report.json. EOL-checked LF_CLEAN on 9; copied to Rev/phase0_landed/W0 (validator c174f5ab2c7f, harness c8ec41e1d381, BRIEF_W.template.md 755dc011e1eb, build_writer_launch.py 78cf8a8ed891, append_launch_row.py 09eb1a24e32e, append_landing_row.py 67f54df2ed83, gen_receipt_scripts.py 8c1a64505170, final_message.md 6a835bcf09c4, report.json 00a27a815f38).
- Retrofit blocks 13 (lanes W0A1, W0A2, W0B), amended before install (blk_mesh_builder13b.txt): the check lanes pin the INSTALLED Rev/tools/TOOLKIT.md 6cfcc144f2f2 instead of the pre-KB candidate W0 was given (the writer builder pins the installed path); W0B also pins Rev/phase0_landed/KB/toolkit_ruling_kb.json for routed faults R3 and R5 (routed to the writer brief after W0 launched), to rule how BRIEF_W.template.md carries them. Exact-file guard CLEAR on build_launch.py and append_launch_row.py (nothing in flight); _replace_inplace: build_launch.py a4d59e48d414 -> e108a42338ca, append_launch_row.py d3a56f93edd9 -> 1490a365846e; recorder entry test 4/4 GREEN. Builds W0A1/W0A2: MATCH/MATCH, 0 unreal refs, 55 pins each.
- LAUNCHED (E-81, then p0_gate last; prompt copied whole from the SEND block): W0A1 (Fable blind CHECKER, by running) agent a7fbfda66a8e32ccb at 2026-12-09T10:24:21Z, brief 371e5c98eb1b, message df132d474fe9; W0A2 (Fable blind CHECKER, by the strategy text) agent a5f9e112e2e7 at 2026-12-09T10:24:39Z, brief de38cbda0e98, message f623fb4ef108. (W0A1's gate was re-run once after a read-only pin check, so the gate stayed the last command.)
- Guard patch deferred again: the exact-file guard shows campaign/_inflight_pin_guard.py PINNED by W0A1 and W0A2; patch after W0B lands. Control meanwhile: exact file targets only.

CURSOR: phase = REV_P0_W0A_RUNNING (2 of 3). Next: both land -> W0B (Fable BOSS: rules on the checkers, the ngram7 blocker and R3/R5). Then apply W0B's corrections, re-run harness and dry-runs on the real tree, install the six files into Rev/writer_lanes create-only; guard patch; Phase 0 close.

## 2026-12-09T10:38:04Z (clock) - W0A2 landed (not_fit: 11 defects, D1 blocks a correct 22:17 row)

This section covers receipts lines 1-71 (71: W0A2 landing; file sha after line 71 3c7bda3dfe378eb3bf26ca4521a0ab705439e905969da273140068dbd412268a).

W0A2 landed (blind Fable checker of W0 by the strategy text; agent a5f9e112e2e733d6d; 39 tool calls): not_fit, 11 defects (1 high, 5 medium, 5 low), 8 exact corrections (each find once; corrected files compile; not run) and 3 judgements. 55 pins matched. Section 10: 42 clauses, 35 met, 6 not met, 1 not verifiable. Headline: D1 (high) the C3 closed-list speaker 'the Spirit and the bride' trips the C13 English arm at WEB 22:17, so a correct W10 row cannot be GREEN (replica-measured; needs a 22:17 must-pass fixture). Others: D2 C6 endpoint sign verses cannot fail (Romans-inherited); D3 pilcrow denials outside binding 1's forms read as claims; D7 nine double-pilcrow verses; D8a/b section 9 adjoining parent vs one verse; D4 F02 split/negation (judgement); D5 C5 slice also in RP's 13:1 remainder; D6 C11 lexicon misses Numbers (2:14) and 'Jude 9'; D9 E-67 write sites (judgement); D10 22:6 'asserted at start-up' not in code (judgement). EOL LF_CLEAN on 3; copied to Rev/phase0_landed/W0A2 (w0_check_w0a2.json 6010082607e1, final_message.md 35a8cd1b83ca, delta_01.json 6c5a984fbbc9).
- Orchestrator note for W0B and the close: W0's writer builder imports from Rev/phase0_lanes/build_launch.py, which every retrofit changes (W0A2 read e108a423, W0 was pinned to a4d59e48). A coupling between the writer builder and the Phase 0 builder; W0B sees it in W0A2's report.

CURSOR: phase = REV_P0_W0A1_RUNNING (1 of 3). Next: W0A1 lands -> W0B.

## 2026-12-09T10:43:49Z (clock) - W0A1 landed (not_fit: 7 exact + 3 judgement; ngram7 blocker confirmed); W0B (Fable BOSS) launched

This section covers receipts lines 1-73 (72: W0A1 landing; 73: W0B launch; file sha after line 73 cae79167f8910675f14741c03336810b064bb301c586694c414cbb9db755349f).

W0A1 landed (blind Fable checker of W0 by running; agent a7fbfda66a8e32ccb; 37 tool calls): not_fit on 10 DEFECTs (7 exact one-line corrections, all in _validate_writer_part_rev.py; 3 for the BOSS). W0's report re-ran as reported (harness 143/0 failed; own 786 rows: 128 must-fail failed on their arm, 82 must-pass passed; dry runs W1-W10 clean; real W6 brief MATCH; refusals held; receipt scripts append and refuse). Exact: D1a/D1b C5 onset slice also in RP's 13:1 remainder (Greek and English; agrees with W0A2 D5); D2 C6 endpoint sign verse (agrees with W0A2 D2); D3 C3 'Signal:' run swallows an unrelated RP quotation; D4 F02 reads 'extent not measured' as denial (relates to W0A2 D4); D5 case-sensitive 'Inside'/'Mid-verse'; D6 four-word single-quoted WEB run escapes the attribution rule. BOSS: D2b, D7 (C12 'rival'), D8 the ngram7 blocker confirmed independently (11 of 29 offending grams are attribution grams, 14/14 rows). EOL LF_CLEAN on 4; copied to Rev/phase0_landed/W0A1 (w0_check_w0a1.json df33f638f067, final_message.md a485c09c1fdd, corrections.json b8f9079eec98, delta_w0a1_001.json b97fb58283c9).
- Two blind checkers, decorrelated by method (running vs strategy text), agree on C5, C6 endpoint and F02 classes; each found defects the other did not (W0A2: 22:17 speaker, nine double-pilcrow verses, adjoining parent, lexicon; W0A1: Signal run, case sensitivity, four-word WEB run).

W0B (Fable BOSS on W0) launched: agent a2c9ba3e66a0e8434 at 2026-12-09T10:43:26Z, brief 8bc65ab1a889 (62 pins), message cc32a3decaa0; build MATCH/MATCH, 0 unreal refs, E-81 (in flight none), p0_gate PASS last, prompt copied whole from the SEND block.

CURSOR: phase = REV_P0_W0B_RUNNING (1 of 3). Next: W0B lands -> apply its corrections to W0's landed files in scratch (each find counted), re-run the harness and W1-W10 dry runs on the real tree, require its expected digests; resolve the ngram7 blocker as ruled; install into Rev/writer_lanes create-only (exact-file guard); guard patch; Phase 0 close.

## 2026-12-09T10:47:29Z (clock) - W0B applier rehearsed (143/0; W1-W10 clean); guard fix prepared (selftest 32/32; folder targets now PINNED on real SP)

This section covers receipts lines 1-73 (no row added).

Prepared while W0B runs (scratch only; nothing in SP changed):
- apply_w0b.py RULING OUTNAME: refuses unless ACCEPT/ACCEPT_WITH_CORRECTIONS; applies corrections_in_order to W0's landed deliverables (a correction naming any other file is taken from SP by its SP-relative path and reported as an SP change needing its own install); builds a trial tree OUTNAME/M8_fable/sp_durable (copies of SP/Rev, SP/campaign, SP/Rom read-only, the ledger, greek_lib) with the corrected files in Rev/writer_lanes; runs the harness and the W1-W10 dry run; compares expected digests. REHEARSAL with no corrections (MEASURED): digests = W0's seven; harness 'CASES 143 FAILED 0 GREEN'; dry run W1-W10 each 0 unfilled placeholders, no other book, 0 missing pins, 34 pins.
- Guard fix (gen_guard_patch.py, count-asserted edits of campaign/_inflight_pin_guard.py e38183f6cde0): a folder --target is PINNED when an in-flight execution pins any file under it (verdict lists pinned_files; target_kind folder); docstring WHY 2026-12-09; three selftest vectors (folder with a pinned file -> PINNED; folder without -> CLEAR; folder names only executions still in flight). Patched copy a8bba5353b28: selftest GREEN 32/32 (installed: GREEN 29). On real SP with W0B in flight: Rev/phase0_lanes PINNED (5 files), Rev/tools PINNED (15 files), Rev/freeze CLEAR. Install after W0B lands (W0B pins the guard file), via _replace_inplace with an exact-file guard run first; it is a campaign-shared tool, so the change goes to the close list and the end-of-campaign Fable review.

CURSOR: phase = REV_P0_W0B_RUNNING (1 of 3; unchanged).

## 2026-12-09T11:12:45Z (clock) - W0B accepted the writer tooling with 33 corrections (reproduced, installed, harness 157/0 on SP); guard fix and ngram7 cure installed; NC (Fable confirm) launched

This section covers receipts lines 1-75 (74: W0B landing; 75: NC launch; file sha after line 75 a1f7c5e16d46d638124e385d80b6537c06359cad973c3dba232d585828293475).

W0B landed (Fable BOSS on W0; agent a2c9ba3e66a0e8434; 42 tool calls): ACCEPT_WITH_CORRECTIONS, no fix-up lane (OW-40 round 2 unused). 23 items: 19 UPHELD, 2 DISMISSED to Fable's end review (C12 rival predicate; FXB-F02 predicate redesign); KB's R3/R5 carried into the template. 33 corrections (validator 17, harness 1 with 14 new cases, template 9, builder 1, receipt scripts 1+1, generator 3). Launch gate: the ngram7 cure (W0A1-D8 UPHELD), confirmed by one blind Fable lane, before any writer brief. EOL LF_CLEAN on 11; copied to Rev/phase0_landed/W0B (w0_ruling_w0b.json f3bfe786af07, final_message.md b18ba7fccfd5, corrections.json fa56ce5689ea, measured.json 2078b0866b26, corrected/ x7).
- ORCHESTRATOR-MEASURED (apply_w0b.py, trial tree copied from SP): all 33 applied, each find once; the seven digests = expected_sha256 (validator dc3b3004ccb0, harness ca6321fa4b27, template 4a8afaf8730a, builder 942cecbfb46f, launch recorder 7ff046c7f9dd, landing recorder b08f0e93c0ca, generator af80d312e146); harness CASES 157 FAILED 0 GREEN; dry run W1-W10 each 0 unfilled, no other book, 0 missing, 34 pins. Rendered digests differ from W0B's mirror renders (INFERRED cause: the briefs embed the absolute SP and OUT paths, which differ between the trees; not measured); the real builds are checked by brief_pin_check and launch_message_check at each launch.
- INSTALLED Rev/writer_lanes/ (new folder, create-only; guard on the folder path CLEAR, in flight none; the first guard run on file targets inside the not-yet-existing folder REFUSED and stopped the chain, nothing written): the seven files at W0B's digests. Harness in place on SP: CASES 157 FAILED 0 GREEN (twice: after install and after the ngram7 change).
- INSTALLED the guard fix: campaign/_inflight_pin_guard.py e38183f6cde0 -> a8bba5353b28 (_replace_inplace; selftest in place GREEN 32/32).
- NGRAM7 CURE (orchestrator guarded edit per W0B's spec; OW-40 accounting: no REJECT_FIXUP was issued and no fix-up lane runs, so it is read as spending no fix-up round, with ONE blind Fable confirm lane as OW-40's pattern for an orchestrator fix; the owner may read OW-40 otherwise): gen_ngram7_cure.py appended three entries to SUBS['ngram7.py'] (docstring narrowing in words; attribution_strings() reads attribution.greek/.english from rev_device_inventory.json at run time and fails closed; the pattern breaks at the attribution lines before the licence strings). apply_base_amend.py: spec 696ccd7aca8f -> 793d81a0da94, residual 0, staged ngram7 c5f78a9b5ab8 = target, 13 other base tools equal installed. Fixtures (ng7_fixtures.py, trial copy of SP/Rev): 14 rows sharing only the two lines (inline, and as fields) RED 13 -> GREEN 0; 10 rows sharing one authored 7-gram RED both (cured 3 grams); salted Greek line RED 2; lower-cased English line RED 5; 9 rows below the gate GREEN both; inventory without attribution -> exit 1 'ngram7: attribution.greek or attribution.english missing'. ALL_OK. The two lines occur once each in book_strategy_Rev.md. INSTALLED (_replace_inplace, exact-file guard CLEAR): Rev/tools/_adapt_tools_rev_spec.py 696ccd7aca8f -> 793d81a0da94; re-stage on SP from the installed spec: base 14 (13 equal installed, ngram7 = c5f78a9b5ab8), T1 2/2, T3 4/4, residual 0 each; Rev/tools/ngram7.py 481e080d95f6 -> c5f78a9b5ab8.
- TOOLKIT (KB binding: regenerate after any scanned-tool amendment): regenerated unchanged (6cfcc144f2f2) because the ngram7 row's 'licence strings' wording is typed; so the generator was amended (gen_tk_ng7.py: a need() that reads the break from ngram7's bytes, and the row names the two attribution lines). Trial: TOOLKIT 177b4326a404, exactly two lines changed (ngram7 row; the generator's own write-site line 999 -> 1005), selfcheck GREEN 137/137, 0 unread. INSTALLED: gen_toolkit_rev.py 74facff1e932 -> 99560fd5f062, TOOLKIT.md 6cfcc144f2f2 -> 177b4326a404; in place: regenerate = 177b4326a404, selfcheck GREEN 137/137.
- Pre-fix bytes copied create-only (LF, digest-checked) to Rev/phase0_fix_inputs/ for the confirm lane: _adapt_tools_rev_spec.pre_cure.py 696ccd7aca8f, ngram7.pre_cure.py 481e080d95f6, gen_toolkit_rev.pre_cure.py 74facff1e932, TOOLKIT.pre_cure.md 6cfcc144f2f2, _inflight_pin_guard.pre_fix.py e38183f6cde0.
- NC (the one blind Fable CONFIRM lane on both orchestrator fixes; gen_nc.py; blocks 14: build_launch.py e108a42338ca -> 2bccfb3849ad, append_launch_row.py 1490a365846e -> 9e8c442ca4ba, recorder test 4/4; template BRIEF_NC.template.md create-only): brief c144caa7bb74 (58 pins), MATCH/MATCH, 0 unreal refs, E-81 (none in flight), p0_gate PASS last; launched agent af0c4fb96e9b346e0 at 2026-12-09T11:12:10Z, message 3083050b5eb7.

CURSOR: phase = REV_P0_NC_RUNNING (1 of 3). W0B's launch gates: (1) ngram7 cure installed (done) and confirmed by NC (running); (2) the seven files installed at expected digests with the harness 157/0 on the real inputs (done); (3) Rev/toolkit_candidate/_toolkit_selfcheck.py kept until the last writer brief is built (kept); (4) the writer OUT root SCR in build_writer_launch.py confirmed by the orchestrator (to do). Then the Phase 0 close.

## 2026-12-09T11:17:53Z (clock) - Writer OUT root confirmed (W0B gate 4); Phase 0 close verification GREEN in the real tree

This section covers receipts lines 1-75 (no row added; NC in flight).

W0B launch gate (4) CONFIRMED by the orchestrator: build_writer_launch.py SCR and the two writer recorders' SCR are the same path, this session's scratchpad rev_w (beside rev_p0, the Phase 0 lanes' root); outputs are copied into SP on landing, so a cleared scratchpad loses no landed work. A later session that runs the wave keeps this path (the recorder refuses a different OUT root), so a session change does not need a code change.

Phase 0 close verification, run early in the real tree with TMP/TEMP/TMPDIR in scratch (reading only; NC pins some of these files):
- _test_tools_rev.py: 531 checks, 0 failed. _test_marks_tools_rev.py: 1077/1077, 879 vectors. check_marks.py --marks3d-selftest: 32/32. rev_lib selftest: rc 0, GREEN.
- Writer harness in place: CASES 157 FAILED 0 GREEN. Toolkit selfcheck in place: GREEN 137/137, 0 unread. Guard selftest: GREEN 32/32.
- SP/Rev file list identical before and after the runs: 436 files, list digest 204cdf75ffc8.
- campaign/_eol_digest_audit.py --tree: LF_CLEAN, 0 CRLF files.
- Scoped workspace validator (validate_workspace_policy.ps1 -ScopeWorktreeId logos-t423-m8-fable): status pass, 0 blocking, rc 0, mutation_performed false.
- Ledger and learning-log appends wait for NC's landing: every brief pins the ledger by digest, NC included.

CURSOR: phase = REV_P0_NC_RUNNING (1 of 3). NC lands -> record; if CONFIRMED: ledger E entries (guarded append, dry first), learning-log entry, the Phase 0 CLOSED section; then the writer wave (W1-W10) under OW-42.

## 2026-12-09T11:21:59Z (clock) - NC landed (NOT_CONFIRMED: 2 exact corrections); both applied, reproduced and installed; W0B launch gates met

This section covers receipts lines 1-76 (76: NC landing; file sha after line 76 4ac12cc263f26bc5b937dacde7669ddc6dc4cced96af6a51f7976ca7627c8a59). In flight: none.

NC landed (the one blind Fable CONFIRM lane on two orchestrator fixes; agent af0c4fb96e9b346e0; 29 tool calls): overall NOT_CONFIRMED on 2 DEFECTs, each with an exact correction it checked on bytes; neither in ngram7.py or the base spec. Confirmed parts: re-stage residual 0, 14/14 base tools equal installed, ngram7 byte-equal; every diff hunk belongs to its fix; W0B's text met phrase by phrase incl. matching order; 24 fixtures (289 rows) wanted = got on cured and pre-cure; the cure removes only grams holding a token of a line; seven fail-closed cases exit 1 with no status; section 3 lines = inventory byte for byte. NC-D1 (guard, substantive): a folder target OUTSIDE SP (M8, M8/substrate/tools, ../substrate) still read CLEAR with a pinned file under it (the '../' exclusion dropped every pin). NC-D2 (generator, minor): the need() did not read three properties the row states (exact, case-sensitive, fail closed). EOL LF_CLEAN; copied to Rev/phase0_landed/NC (fix_confirm_nc.json 757b58822a54, final_message.md 67aef7705074, delta_01/02, guard_vectors.py, guard_result.json, fixtures.py, fixtures_result.json).
- APPLIED both exact corrections (scratch nc_fix), plus one orchestrator selftest vector for NC-D1's class (a folder outside SP holding a pinned file is PINNED; NC had added none). Guard b22b8b71caad: selftest GREEN 33/33; NC's own guard_vectors.py re-run against it (copy in scratch nc_rerun, FIXED = this version, PRE = pre-fix): vectors 33, wrong 0; its generator probe: new need() True on cured, False on pre-cure. Generator 6ff9738c9d6e: trial regenerate = 177b4326a404 (TOOLKIT unchanged, as NC inferred; now MEASURED), trial selfcheck GREEN 137/137.
- INSTALLED (_replace_inplace; exact-file guard CLEAR, none in flight): campaign/_inflight_pin_guard.py a8bba5353b28 -> b22b8b71caad (in place selftest GREEN 33/33); Rev/tools/gen_toolkit_rev.py 99560fd5f062 -> 6ff9738c9d6e (in place regenerate = TOOLKIT.md 177b4326a404 byte-identical; selfcheck GREEN 137/137, 0 unread).
- OW-40 reading (orchestrator's): the confirm lane ran once; its exact corrections are applied and its measurements reproduced, so both fixes stand as confirmed with corrections; no second confirm lane (OW-40 allows one). For Fable's end review (NC): a whitespace-only attribution value passes the fail-closed test; the fail-closed exit code 1 equals RED (only the missing status line distinguishes them); the ngram7 docstring attributes 'verbatim on every row' to section 8 rule 2, whose words are 'travel with any quotation' (wording tier, OW-40).

W0B launch gates now all met: (1) ngram7 cure installed and confirmed (with NC's corrections); (2) the writer tooling installed at expected digests, harness 157/0 on SP; (3) Rev/toolkit_candidate/_toolkit_selfcheck.py kept; (4) writer OUT root confirmed.

CURSOR: phase = REV_P0_CLOSING (nothing in flight). Next, in order: (a) ledger E-91 (guard: folder targets gave false CLEARs, incl. NC-D1's outside-SP class; near-miss, audited) and E-92 (Revelation Phase 0 port/derivation slips caught by gates: the OW-36 list swap 06:27Z, the TA2 fabricated digest, the T3A1 id incident, the C1 carry-over, the E-73 slip, the K-template overwrite before look; details in this file's sections) by campaign/_guarded_md_append.py, dry run first, expect-before pinned; (b) learning log entry by campaign/_append_learning_log.py; (c) the REVELATION PHASE 0 CLOSED section (verification as in the 11:17:53Z section, installed state, rulings for Fable's end review, not verified, owed: incl. the owner's answer on a Phase 0 checkpoint commit and on the Fable-80% question); (d) the writer wave W1-W10 under OW-42 (Opus writers, Fable checks), built by Rev/writer_lanes/build_writer_launch.py.

## 2026-12-09T11:23:28Z (clock) - REVELATION PHASE 0 CLOSED (ledger E-91/E-92, learning log L-0133)

This section covers receipts lines 1-76 (no row added). In flight: none.

**REVELATION PHASE 0 CLOSED.**
- Verification (MEASURED, real tree, TMP in scratch; section 11:17:53Z, re-run where a file changed since): T1 test 531/0; T3 test 1077/1077 (879 vectors); check_marks --marks3d-selftest 32/32; rev_lib selftest GREEN; writer harness 157/0; toolkit selfcheck GREEN 137/137 with 0 unread (after the last generator install); guard selftest GREEN 33/33; SP/Rev file list unchanged by the runs (436 files, 204cdf75ffc8); _eol_digest_audit --tree LF_CLEAN; scoped workspace validator pass, 0 blocking.
- Installed state (Rev/tools): TOOLKIT.md 177b4326a404, gen_toolkit_rev.py 6ff9738c9d6e, _toolkit_selfcheck.py 2953e24fb368, ngram7.py c5f78a9b5ab8, _adapt_tools_rev_spec.py 793d81a0da94; post-FX tools as in the 09:39:06Z section. Rev/writer_lanes: validator dc3b3004ccb0, harness ca6321fa4b27, BRIEF_W.template.md 4a8afaf8730a, build_writer_launch.py 942cecbfb46f, append_launch_row.py 7ff046c7f9dd, append_landing_row.py b08f0e93c0ca, gen_receipt_scripts.py af80d312e146. campaign/_inflight_pin_guard.py b22b8b71caad. Rev/phase0_lanes: build_launch.py 2bccfb3849ad, append_launch_row.py 9e8c442ca4ba.
- Records: ledger E-91 and E-92 by _guarded_md_append.py (dry first, expect-before pinned, exact-file guard CLEAR): 249fe5a1c8fb -> 3450402bc5dc (E-91 at line 4014, E-92 at 4041; the OW-36 and OW-42 ranges unchanged). Learning log L-0133 by _append_learning_log.py (dry first): d0f27b9bb48c -> 28b987b3fe74; its hours figure 5.46 is session start 05:55:01Z to date -u 11:22:53Z.
- Rulings made by the orchestrator, for Fable's end review (OW-28): the OW-40 reading that the ngram7 cure spends no fix-up round; NC's corrections applied without a second confirm lane; W0B gate 4 (writer OUT root); the selftest vector added beyond NC-D1's correction.
- For Fable's end review from lanes: W0B's two dismissals (C12 rival predicate; FXB-F02 redesign); NC's three (whitespace-only attribution value; fail-closed exit code 1 = RED; the ngram7 docstring's wording of section 8 rule 2); KB's open gaps (C5 vs the real row schema; ledger entries the toolkit cites; seven tools by docstring); T1B W2 with no validator arm.
- Carried to the writer wave's gate: KB's routed R1, R2, R4, R6; WRB's notes (verse-division differences at 2:27/2:28 and 17:9 outside the offset zones; no speaker-change sweep run, strategy rule 10); KB binding: regenerate TOOLKIT.md and re-run the selfcheck after any amendment of a scanned tool; keep Rev/toolkit_candidate/_toolkit_selfcheck.py until the last writer brief is built. C2-D1 CLOSED (10:08:54Z).
- NOT VERIFIED: the suite on real writer rows (none exist yet); the validator's --book-index mode and the builder's --execution 2 path; whether the published SBLGNT agrees with the staged one.
- OWED: DAD candidates for E-91 and E-92 (with E-69..E-90's ingest, by the DAD routing rule); the owner's answers on (a) a Phase 0 checkpoint commit (the standing authority covers book closes only), (b) Fable past 80% of the weekly limit (47% at 11:1xZ), (c) the (a)/(b)/(c) prevention question; the --check-resume carrier fix at the next carrier write.

CURSOR: phase = REV_PHASE0_CLOSED. Next: the writer wave W1-W10 under OW-42 (Opus writers by Rev/writer_lanes/build_writer_launch.py, receipts Rev/rev_writer_attempt_receipts.jsonl by the writer recorders; each part checked by two blind Fable lanes and ruled by a Fable boss; at most 3 lanes in flight; OW-40 round 2 still unused). First: compact (context about 90%), then read Rev/writer_lanes/BRIEF_W.template.md's launch and landing sections and the writer recorders' usage, and design the per-part check lanes before the first writer launch.

## 2026-12-09T12:05:42Z (clock) - Owner answers (a)(b)(c) on prevention recorded; implementing

This section covers receipts lines 1-76 (no row added). In flight: none.

OWNER ANSWERS (relayed by the orchestrator session local_f077ec81, quoting Lowell's choices verbatim) to the three-part prevention question:
(a) "M8 rule only (Recommended)". Standing M8 rule: launch prompts and every digest are copied from tool output and never composed or completed by hand. No global prevention skill.
(b) "Yes, tighten (Recommended)". Tighten the shared campaign/_launch_message_check.py so it requires the exact OW-36 six-name list; E-89 discipline (scratch-copy check first, then a guarded replace with a pre copy); an adversarial test (a damaged list refused, the exact list accepted); re-run the check on every brief now in flight or pending.
(c) "Yes, add rule (Recommended)". A book-name swap never runs over quoted authority text.
Orchestrator's instruction with them: record the three answers together as ONE OW entry under the next free number by the scanner; log the near-miss as the error-ledger entry with its controls; then carry on with Revelation.

CURSOR: phase = REV_PHASE0_CLOSED; doing now, in order: (1) scan every OW-NN mention (ledger, carriers) for the next free number; (2) tighten _launch_message_check.py in a scratch copy, adversarial test, then _replace_inplace (pre copy kept); re-run it on every Rev launch message and on the pending ones; (3) one OW entry (a)(b)(c) + one E entry (the OW-36 list near-miss with its controls) by _guarded_md_append.py, dry first; (4) the writer wave.

## 2026-12-09T12:08:50Z (clock) - OW-43 (owner answers a/b/c) implemented; E-93; shared launch check tightened

This section covers receipts lines 1-76 (no row added). In flight: none.

Owner answers (a)(b)(c) IMPLEMENTED and RECORDED (MEASURED):
- Next free OW number by scan of every OW-NN mention (M8 tree .md/.json/.jsonl/.py, memory, shared notes): highest real OW-42 (OW-99 is a test vector in campaign/_test_close_book_gates.py) -> OW-43. E-93 was free.
- (b) campaign/_launch_message_check.py dad4b7520078 -> e0cfb4402b61 (scratch copy by gen_lmc.py first; exact-file guard CLEAR; _replace_inplace, .pre_dad4b7520078 kept): OW36 strings gain "OW-36 six-book list, verbatim" = "1 Corinthians, John, Romans, Revelation, Hebrews and Matthew"; selftest 33 -> 37 PASS (damaged list refused, book dropped refused, exact accepted, 1Cor without the list refused). In place, a real Rev message (W0B) with the damaged list: REFUSED naming the list. Old vs new on every stored launch message (Rev 38, Rom 6, 1Cor 12): no new gap. Pending writer MESSAGE template carries the list once; no new gap. Only landed briefs pin the old digest (Rev K2/KB/W0/W0A1/W0A2/W0B, Rom K2/W0, John K2, 1Cor K2); nothing in flight.
- Ledger: OW-43 (line 4076) and E-93 (line 4106) by _guarded_md_append.py (dry first, guard CLEAR): 3450402bc5dc -> 868a0d60a065 (4130 lines).
- (a) and (c) are standing M8 rules from now: prompts and digests copied from tool output only; no book-name swap over quoted authority text.

CURSOR: phase = REV_PHASE0_CLOSED; next: the writer wave W1-W10 under OW-42 (see the 11:23:28Z section).

## 2026-12-09T12:10:28Z (clock) - Writer wave opens: W1-W3 built; launching W1

This section covers receipts lines 0 of Rev/rev_writer_attempt_receipts.jsonl (absent: the writer wave's first row comes next; Phase 0 receipts stay at 76 lines). In flight: none.

WRITER WAVE OPENS (OW-42: Opus writers; each part checked by two blind Fable lanes and ruled by a Fable boss, designed while the writers run). Built create-only by Rev/writer_lanes/build_writer_launch.py (brief_pin_check MATCH, launch_message_check MATCH under the OW-43 tightened check, 34 pins each): W1 Rev.1.1-1.20 brief 2b6f5ffceeb4 message d7b0cd12b866; W2 Rev.2.1-3.22 brief aec98e148c61 message 3ac0fb177edb; W3 Rev.4.1-5.14 brief fce2d47fd2a6 message 823154190eac. OUT and OUT\work created at scratchpad rev_w\lane_W1..W3 (W0B gate 4). The ledger is pinned by every writer brief: no ledger append while a writer is in flight.

CURSOR: phase = REV_WRITERS_LAUNCHING; launch W1, then W2, W3 (one section before each launch, E-81 on the writer receipts).

## 2026-12-09T12:10:58Z (clock) - W1 launched; launching W2

This section covers receipts lines 1-1 of Rev/rev_writer_attempt_receipts.jsonl (1: W1 launch, agent a7e57e7393b533cb9, gate time 2026-12-09T12:10:29Z; file sha cd08fb08f167). In flight: W1.

CURSOR: phase = REV_WRITERS_LAUNCHING; launching W2 (Rev.2.1-3.22).

## 2026-12-09T12:11:25Z (clock) - W2 launched; launching W3

This section covers receipts lines 1-2 of Rev/rev_writer_attempt_receipts.jsonl (2: W2 launch, agent a04eff5abf3d97a65, gate time 2026-12-09T12:11:00Z; file sha 025a8d53b552). In flight: W1, W2.

CURSOR: phase = REV_WRITERS_LAUNCHING; launching W3 (Rev.4.1-5.14); then 3 in flight (the cap).

## 2026-12-09T12:11:45Z (clock) - W3 launched; W1-W3 running

This section covers receipts lines 1-3 of Rev/rev_writer_attempt_receipts.jsonl (3: W3 launch, agent ab0ffa0e06cc2930f, gate time 2026-12-09T12:11:26Z; file sha adad780afd3e). In flight: W1, W2, W3 (the cap of 3).

While they run: design the per-part Fable check lanes (two blind Fable checkers + a Fable boss per part, OW-42/OW-19), from the Phase 0 K1/K2/KB pattern and the writer validator; nothing is launched until a writer lands and a slot frees.

CURSOR: phase = REV_WRITERS_RUNNING (W1-W3). On each landing: EOL --check, writer landing row (Rev/writer_lanes/append_landing_row.py), copy to Rev/writer_landed/<part>/ create-only, run _validate_writer_part_rev.py on the rows; then launch the next writer (W4...) and the part's check lanes within the 3-lane cap.

## 2026-12-09T12:13:23Z (clock) - Review round design (working plan for the Fable boss); writers running

This section covers receipts lines 1-3 of Rev/rev_writer_attempt_receipts.jsonl (no row added). In flight: W1, W2, W3 (Opus writers).

REVIEW ROUND DESIGN (the orchestrator's working plan; every item below is for the Fable boss R0B to accept or correct, and none is a ruling):
1. Review unit = the writer part. Strategy §10 'Why 10': every C-graded parent seam but 8:5/8:6 lies inside one part, so "one writer and one reviewer hold both sides" (EXTRACTED). 8:5/8:6 (W4|W5) needs both parts in one lane's extract.
2. Lenses per strategy §11 (EXTRACTED): L1 literary-form (devices and scenes first) and L2 original-language (RP and its SBLGNT differences first), both Fable, blind to each other, on every part. L3 CROSS_BOOK (the Ezekiel and Daniel corpora first) is conditional, reads all 10 parts after they land, and is not told which rows L1/L2 disputed; under §8 rule 8 its findings move no seam by themselves.
3. Per part, a Fable BOSS (John's controlling-agent role) adjudicates L1+L2: exact row corrections with expected digests (KB/W0B pattern, orchestrator applier with digest checks) or a fix-up order.
4. OW-40: one writer fix-up round remains (round 1 = FX, the orchestrator's reading; the owner may read it otherwise). A later byte error = orchestrator fix + ONE blind Fable confirm lane; tier/wording findings go to the Fable end review.
5. Tooling: lane R0 (Opus build) ports John's review machinery (John/review: PRIMARY_BRIEF.template.md, build_primary_launch.py, append_review_launch_row.py, append_review_landing_row.py, install_review_output.py, CONTROLLING_BRIEF_E1.md + build_ctl_launch.py, append_ctl_launch_row.py, append_fx1_launch_row.py, John/fixup FIXUP1 briefs; cwo_sweep_john.py and boss/boss_john.py to be weighed) onto Rev/review with receipts Rev/review/rev_review_attempt_receipts.jsonl, under the §11 lens design; written fresh, no book-name swap over authority text (OW-43 c). Checked by R0A1 (Fable, by running) and R0A2 (Fable, by the text), ruled by R0B (Fable boss), as with W0. These lanes are added to Rev/phase0_lanes/build_launch.py by the retrofit (blocks 15+) and recorded in the Phase 0 receipts file, where the lane machinery lives.
6. Slots (cap 3): when W1 lands, its slot goes to R0 (the review tooling is on the critical path for every landed part), then W4.. as slots free; R0A1 and R0A2 in parallel; R0B; then L1/L2 per landed part.
7. Fable load estimate (INFERRED, not measured): 3 tooling lanes + 30 per-part lanes (L1, L2, boss) + L3 + merged close lanes, about 40 Fable lanes; Fable weekly was 47% at 11:1xZ; the owner's 80% answer is pending.

CURSOR: phase = REV_WRITERS_RUNNING. Next: on the first writer landing -> record it (EOL --check, writer landing row, copy to Rev/writer_landed/<part>/, run _validate_writer_part_rev.py on its rows), then write BRIEF_R0.template.md by a generator (whole text) and launch R0 in that slot.

## 2026-12-09T12:15:48Z (clock) - Lane R0 (review tooling) defined and installed; awaiting first writer landing

This section covers receipts lines 1-3 of Rev/rev_writer_attempt_receipts.jsonl (no row added). In flight: W1, W2, W3.

Lane R0 defined and installed (MEASURED): gen_r0.py (whole texts) wrote tpl_R0.md (9979 bytes) and blocks 15; retrofit_add_lanes.py (old mesh_* moved to scratch old_mesh14/) -> exact-file guard CLEAR on build_launch.py, append_launch_row.py and BRIEF_R0.template.md (the writers pin none of them; the Rev/writer_lanes folder reads PINNED, as it should) -> _replace_inplace: Rev/phase0_lanes/build_launch.py 2bccfb3849ad -> 3cabbf081ee4, append_launch_row.py 9e8c442ca4ba -> 36dfcdf292d9; BRIEF_R0.template.md installed create-only. _test_append_launch_row_entries.py 4/4 GREEN; the writer builder still renders (W4 dry run: 0 unfilled, 0 missing pins). R0 = Opus build of the per-part review tooling to strategy §10/§11 (review unit = part; L1 literary form + L2 original language, blind, Fable; L3 CROSS_BOOK conditional; per-part Fable BOSS PB; FIXUP one round; RC confirm lane; applier with expected digests); John/review is the model of FORM only. R0 is recorded in the Phase 0 receipts file (where the lane machinery lives). R0 is built at launch time (its brief pins the ledger).

CURSOR: phase = REV_WRITERS_RUNNING. First writer landing -> record it (EOL --check, writer landing row, create-only copy to Rev/writer_landed/<part>/, validator on its rows) -> build and launch R0 in the freed slot (Phase 0 receipts: section first, E-81 = 76) -> next landings launch W4.. as slots free.

## 2026-12-09T12:35:30Z (clock) - Owner answer: pair Fable + Opus per check (OW-42 amendment, OW-44 pending a quiet ledger point)

This section covers receipts lines 1-3 of Rev/rev_writer_attempt_receipts.jsonl (no row added). In flight: W1, W2, W3.

OWNER ANSWER on Fable usage (relayed by the orchestrator session local_f077ec81; Lowell's choice verbatim): "Pair Fable + Opus (Recommended)". The option as he saw it: "Each writing part gets one Fable and one Opus blind reviewer, and Fable still makes every final call. That's about 25 Fable jobs instead of 65 (estimate, roughly 72% at the end), and Fable launches stop at 80%."
Meaning, as relayed: every check from here gets two blind lanes, ONE Fable and ONE Opus (decorrelated, so OW-19 is met); a Fable BOSS lane rules on each reconciliation and each accept or reject; launch no Fable lane whose projected cost would take Fable weekly past 80%; if that point comes before the close, stop Fable launches and message the orchestrator; Opus build and writer work continues. Record it as an amendment to OW-42 under the next free OW number (by scan: OW-44; OW-43 is the (a)(b)(c) entry). Measure usage at each landing where readable, or say so.
The (a)(b)(c) answers were re-sent in the same message; they are already recorded (OW-43, E-93; 12:05:42Z and 12:08:50Z sections) and are NOT recorded twice.
Usage, MEASURED by get_usage at about 12:16Z: Fable weekly 47%, all models 44%, resets 2026-12-14T14:00Z (the orchestrator measured 47% / 43% at about 12:10Z).

HOLD: the ledger is pinned by every in-flight writer brief, so OW-44 is appended at the first point with nothing in flight: the slot freed by the first writer landing waits until W1-W3 have all landed; then OW-44 by _guarded_md_append (dry first), then R0's template and builder entry are amended for OW-44 (lens pairing: L1 on Opus, L2 on Fable, one LENS_MODEL constant the BOSS may move; L3 and FIXUP on Opus; PB and the OW-40 RC confirm lane on Fable; R0's own checkers become one Fable + one Opus, R0B Fable), then R0 and W4, W5 launch.

CURSOR: phase = REV_WRITERS_RUNNING (W1-W3); next as above.

## 2026-12-09T12:37:43Z (clock) - W1 and W2 landed and verified; W3 running; OW-44 waits for a quiet ledger

This section covers receipts lines 1-5 of Rev/rev_writer_attempt_receipts.jsonl (4: W1 landing, 5: W2 landing; file sha 65e9fb1b9cfd). In flight: W3.

W1 landed (agent a7e57e7393b533cb9; 64 tool calls): 7 rows, Rev.1.1-1.20, sha 5ca16193a90a. W2 landed (agent a04eff5abf3d97a65; 94 tool calls): 8 rows, Rev.2.1-3.22, sha e0df9368edd0. Orchestrator-verified on scratch copies (rev_wv/W1, W2; TMP in scratch): _validate_writer_part_rev.py GREEN, 0 problems (W1 2 warnings, W2 13); run_validator_suite.py hard_status GREEN; EOL LF_CLEAN; digests equal the lanes' reports. Rows copied create-only (LF) to Rev/writer_landed/W1/W1_rows.jsonl and W2/W2_rows.jsonl by gen_writer_landing.py, which computes every digest (OW-43 a); landing rows by Rev/writer_lanes/append_landing_row.py (expect-before pinned).
- W2 E-19 DEVIATION (the lane's own, disclosed): one Grep with a directory path (SP\Rev\phase0_landed) and glob *_ruling_*.json surfaced lines of KB's ruling, a file not in its brief; it used nothing from them (its work\INCIDENT_E19.md). Recorded in its landing row; a candidate for the close's ledger entries (E-19 recurrence in a writer lane under a brief that forbids it).
- Open items for the check lanes are in each landing row's outcome (W1: 1:7/1:8 granularity and speaker, unit types, W1-001 high vs a B seam, inferred seams, variant content UNAVAILABLE; W2: the 1:20/2:1 onset, the P07 split, P10 one row, interior pilcrows from the note, register flags from cited file names).
- OW-44 amendment of R0 rehearsed (gen_r0_ow44.py on the installed files, dummy line numbers): all anchors found once; it will run for real with OW-44's ledger lines once the entry is appended.

CURSOR: phase = REV_WRITERS_RUNNING (W3 only). Two slots are held empty on purpose until W3 lands (the ledger append needs nothing in flight). Then: OW-44 append (dry first) -> gen_r0_ow44.py with the real lines -> install (guard, _replace_inplace) -> test 4/4 -> launch R0, W4, W5.

## 2026-12-09T12:39:02Z (clock) - Owner follow-up: double-Fable review on the hardest parts; ranking and projection

This section covers receipts lines 1-5 of Rev/rev_writer_attempt_receipts.jsonl (no row added). In flight: W3.

OWNER FOLLOW-UP (relayed by the orchestrator session local_f077ec81; Lowell verbatim): "just want to make sure fable sees this too for the harder parts and check of this". As relayed: keep the baseline (one Fable + one Opus blind lane per check, Fable boss on every reconciliation and accept/reject); the hardest parts by evidence get TWO blind Fable lanes and a Fable boss; project cost at about 1 point per Fable lane against 80% and drop the lowest-ranked upgrades first; never drop the Fable boss or the one Fable reviewer; record it inside the OW-44 amendment (done in the draft, points 5-8; not a separate entry); report Fable % and the double-Fable parts each round. Parent measured Fable 48%, all models 45% at 12:35Z.
- Orchestrator's reading (for the parent to correct): an upgraded part keeps its Opus L1 (decorrelation, no Fable cost) and ADDS lane L1F, the literary-form lens on Fable, so it has two blind Fable lanes (L1F, L2) plus the Opus lane and the Fable boss. Added to the R0 amendment (gen_r0_ow44.py; rehearsed: all anchors once).

HARDEST PARTS, RANKED BY EVIDENCE (EXTRACTED from book_strategy_Rev.md: the hardness entry's boundary risks (lines ~252-258) and the C-graded parent seams of §10 'Why 10'; counts are the orchestrator's tally):
1. W6 (11:15-13:18): septet seventh member 11:15-19 in a transition parent; interludes at 11:15 and 12:1; the vision cycle at 12:18/13:1 (low expected for the 13:1 row); C seams 11:19/12:1 and 12:17/13:1; hymns 11:17-18 and 12:10-12.
2. W4 (6:1-8:5): septet seventh member 8:1 (three recorded rivals in P15); interlude 7:1; C seam 7:17/8:1; the cross-part C seam 8:5/8:6; hymn 7:10-12; medium_low or low expected in P15.
3. W10 (21:9-22:21): the epilogue's shifting speakers (§8 rule 7); C seams 22:5/22:6 and 22:9/22:10; low expected at 22:6-7 and 22:18-19.
4. W9 (19:11-21:8): a chronological reading forced at chapters 19-20; the recapitulation question; C seam 19:21/20:1; seven kai eidon verses.
5. W5 (8:6-11:14): interludes 10:1 and 11:14; C seam 8:12/8:13 (graded C, the 8:13 question); the cross-part seam 8:5/8:6.
6. W7 (14:1-16:21): interlude seam 14:20/15:1; C seams 14:20/15:1 and 15:8/16:1; hymns 15:3-4 and 16:5-7.
Lower: W8, W3, W1, W2 (W2 the most regular, under one formula law). Any part where L1 and L2 disagree at the boss also enters the list, ranked by the disagreement's seam grade.

FABLE PROJECTION (INFERRED; about 1 point per Fable lane, the parent's measured rate): baseline from here = 10 L2 + 10 PB + R0A1 + R0B + about 3 merged-close Fable lanes + about 2 confirm lanes = about 27 points -> about 75-76% from 48%. Headroom to 80% = about 4 points: planned upgrades (L1F) W6, W4, W10, W9 in that order; W5 and W7 only if a re-measure shows room; disagreement-triggered upgrades compete by rank, lowest dropped first. Re-measured at every landing with get_usage.

CURSOR: phase = REV_WRITERS_RUNNING (W3). Unchanged plan: W3 lands -> OW-44 append (with the follow-up points) -> R0 amendment for real -> launch R0, W4, W5.

## 2026-12-09T12:44:03Z (clock) - W3 landed; OW-44 appended; R0 amended (OW-44) and E-19 hardened; launching R0

This section covers receipts lines 1-76 (Phase 0 receipts; R0's launch row comes next; the writer receipts are at 6 lines: W1-W3 launched and landed). In flight: none.

W3 landed (agent ab0ffa0e06cc2930f; 122 tool calls): 4 rows, Rev.4.1-5.14, sha 026d5f8865e2; orchestrator-verified on a scratch copy (validator GREEN 0 problems 1 warning; suite hard GREEN; EOL LF_CLEAN); landed copy Rev/writer_landed/W3/; writer receipts line 6. E-19 DEVIATION (lane-disclosed): a Grep with path SP\Rev (a directory) and a glob filter naming two pinned files; one Grep on a wrong path; nothing written.
QUIET POINT used (nothing in flight, guard CLEAR on the ledger):
- Ledger OW-44 (with the follow-up as points 5-8) by _guarded_md_append.py, dry first: 868a0d60a065 -> ef2eb25d18b9; OW-44 at lines 4132-4163.
- R0 amended for OW-44 (gen_r0_ow44.py, real lines 4132-4163) and E-19 hardened (gen_e19_harden.py, after W2 and W3 each searched a directory under a brief that forbids it): installed by _replace_inplace after an exact-file guard CLEAR: BRIEF_R0.template.md 7a83e6d9adf9 -> 39f1c6c29025; append_launch_row.py 36dfcdf292d9 -> 0328381332da; build_launch.py 3cabbf081ee4 -> 4a2595cdef1a (OW-44 pin lines + MESSAGE's E-19 sentence: a Grep, Glob or Read call whose path is a directory is a recursive search even with a filter naming pinned files); Rev/writer_lanes/BRIEF_W.template.md 4a8afaf8730a -> 3ec3e24856f1 (the same sentence in EXACT-PATH LAW). Tests: _test_append_launch_row_entries 4/4 GREEN; writer dry run ALL 10/10 with 0 unfilled; writer harness 157/0. The launch check's E-19 strings are unchanged substrings, so it still MATCHes. These are orchestrator control changes to instructions (no row, tool or byte), recorded for Fable's end review (OW-40 wording tier) and as an E candidate at the close (E-19 recurrence in writer lanes, 2 of 3).
- R0 built (execution 1): brief 1ed214a0ca14, message 42d9196d3d27; brief_pin_check MATCH, launch_message_check MATCH.

CURSOR: phase = REV_WRITERS_AND_R0; launching R0 (Opus), then W4 and W5 (Opus; briefs from the hardened template).

## 2026-12-09T12:44:44Z (clock) - R0 launched; W4 and W5 built; launching W4

This section covers receipts lines 1-6 of Rev/rev_writer_attempt_receipts.jsonl (W1-W3 launched and landed). In flight: R0 (Phase 0 receipts line 77, agent a99ce5e46f6b82ffb, gate time 2026-12-09T12:44:09Z).

W4 (Rev.6.1-8.5) and W5 (Rev.8.6-11.14) built from the hardened template (3ec3e24856f1): W4 brief 5fc6ef481af2 message 276b2827e19b; W5 brief 762e29394c4a message fd28b5695d8f; both checks MATCH; the E-19 sentence present in brief and message. OUT and OUT\work created.

CURSOR: launching W4, then W5 (3 in flight with R0).

## 2026-12-09T12:45:05Z (clock) - W4 launched; launching W5

This section covers receipts lines 1-7 of Rev/rev_writer_attempt_receipts.jsonl (7: W4 launch, agent aada8fbf3d25c15fc, gate time 2026-12-09T12:44:46Z). In flight: R0, W4.

CURSOR: launching W5 (Rev.8.6-11.14); then 3 in flight.

## 2026-12-09T12:45:26Z (clock) - W5 launched; R0, W4, W5 running

This section covers receipts lines 1-8 of Rev/rev_writer_attempt_receipts.jsonl (8: W5 launch, agent a1458bd35000aa519, gate time 2026-12-09T12:45:06Z). In flight: R0 (Opus, review tooling), W4, W5 (Opus writers) - the cap of 3.

CURSOR: phase = REV_WRITERS_AND_R0. On each landing: record (writers: gen_writer_landing.py + append_landing_row; R0: landing JSON + phase0 append_landing_row + copy to Rev/phase0_landed/R0/); then the next launch in the freed slot: R0 landed -> R0A1 (Fable, by running) and R0A2 (Opus, by the text) under OW-44, then R0B (Fable boss); writers W6.. as slots free. Usage measured at each landing (get_usage).

## 2026-12-09T13:16:45Z (clock) - W4 landed and verified; launching W6

This section covers receipts lines 1-9 of Rev/rev_writer_attempt_receipts.jsonl (9: W4 landing). In flight: R0, W5.

W4 landed (agent aada8fbf3d25c15fc; 79 tool calls): 11 rows, Rev.6.1-8.5, sha 00a16dc98635; orchestrator-verified on a scratch copy (validator GREEN 0 problems 0 warnings; suite hard GREEN; EOL LF_CLEAN); landed copy Rev/writer_landed/W4/. E-19 clean (lane-reported): the first writer built from the hardened template. W6 (Rev.11.15-13.18) built: brief d0ea0de4ec59, message 3d559e0f333c; both checks MATCH.

CURSOR: launching W6 in W4's slot.

## 2026-12-09T13:17:04Z (clock) - W6 launched; R0, W5, W6 running

This section covers receipts lines 1-10 of Rev/rev_writer_attempt_receipts.jsonl (10: W6 launch, agent a37e014e8ef394845, gate time 2026-12-09T13:16:47Z). In flight: R0, W5, W6.

CURSOR: phase = REV_WRITERS_AND_R0 (R0, W5, W6 running); next landings as in the 12:45:26Z section.

## 2026-12-09T14:25:02Z (clock) - R0, W5, W6 interrupted (auth expiry; process exit); resuming in place

This section covers receipts lines 1-10 of Rev/rev_writer_attempt_receipts.jsonl (no row added). In flight (interrupted, not landed): R0 (Phase 0 receipts line 77), W5, W6.

INTERRUPTIONS (MEASURED from the task notifications; no landing): W6 (agent a37e014e8ef394845) failed early: "API Error: 401 OAuth access token has expired" (request req_011ChrHhJuVanYmDg4PZkRPS, model claude-opus-5-5); its OUT has work\continuity_01.json and 6 work files. R0 (a99ce5e46f6b82ffb) and W5 (a1458bd35000aa519) were stopped when the previous Claude Code process exited, with no completion record; R0's OUT holds mirror\, review\ and work\cursor.json; W5's OUT holds 13 work files incl. continuity_01-03.md. Clock 2026-12-09T14:24:37Z (date -u).
The user said "Try again" (in this session's chat). Per playbook v6 (resume an interrupted lane in place after a stop; do not relaunch; L-0124, L-0127), each lane is resumed in place by SendMessage to its agent id: same attempt and execution (#e1), no new launch row; each resumes from its own OUT working files and re-verifies its brief digest against its original launch message. Their landing rows will record the interruption and the resume.

CURSOR: phase = REV_WRITERS_AND_R0 (R0, W5, W6 resuming).

## 2026-12-09T14:28:00Z (clock) - R0 landed (review tooling); next its Fable+Opus check pair

This section covers receipts lines 1-78 (Phase 0 receipts; 78: R0 landing). Writer receipts at 10 lines (W5, W6 resumed in place, still running). In flight: W5, W6.

R0 LANDED (agent a99ce5e46f6b82ffb; resumed once in place after the process exit): review tooling built in lane_R0\review (build_review_launch.py with lanes L1, L1F, L2, L3, PB, PB2, FIXUP, RC; six templates; the two review recorders; apply_part_ruling.py; install_review_output.py; harness _test_review_tooling_rev.py, 14/14 arms on runs 3-4, lane-reported). EOL LF_CLEAN on 14 files; copied create-only to Rev/phase0_landed/R0/ (final_message.md 12ee8089328e, report.json c2ae3b4b2e0c, review/*); landing row line 78. Lane findings and decisions for Fable are in the row's outcome (8:5/8:6 cited to section 10 wrongly; accept step untested in the mirror; the efficiency-module pin conflict; the mirror folder name; validate-then-commit; outage-stopped FIXUP; one L3; round-1 tier/wording routing).

CURSOR: phase = REV_R0_CHECKS. Next, in order: (1) write fresh (generator, whole texts) BRIEF_R0A1.template.md (Fable checker BY RUNNING: re-run the harness on a mirror, try to break each arm, test the accept step with the real writer validator on landed rows W1-W4 copies, dry-render every lane for W1-W4) and BRIEF_R0A2.template.md (Opus checker BY THE TEXT: every template and builder against strategy §8/§10/§11, OW-44, OW-40, OW-43, E-19; blindness; schema exactness), and blocks 16 (LANES R0A1 model fable FABLE_CHECK_LINE; R0A2 model opus OPUS_CHECK_LINE; pins = R0's landed outputs + R0's own pins + Rev/writer_landed/W1..W4 rows); retrofit, guard, _replace_inplace, test 4/4; (2) launch R0A1 and R0A2 (blind to each other) within the cap (W5, W6 running: only ONE slot free now; launch R0A1 first, R0A2 when a writer lands); (3) R0B (Fable boss) after both land; (4) writers W7.. in freed slots. Fable usage at 14:25Z: 48% weekly (all models 47%).

## 2026-12-09T14:29:23Z (clock) - R0 check pair installed; launching R0A1 (Fable, by running)

This section covers receipts lines 1-78 (Phase 0 receipts; R0A1's launch row comes next). In flight: W5, W6 (writer receipts).

R0's check pair defined and installed (gen_r0a.py, whole texts): BRIEF_R0A1.template.md (Fable, by running: re-run R0's harness on a mirror, break each arm, dry-render every lane for W1-W4, test the applier's accept step with the real validator on copies of the landed rows, run the launch check on every rendered message) and BRIEF_R0A2.template.md (Opus, by the text: templates vs strategy §8/§10/§11; builder and recorders vs OW-44, its follow-up, OW-40, OW-43, E-19; schema exactness PB -> applier; R0's findings; Revelation facts cited to lines), blind to each other, both under OW-44; blocks 16 via retrofit (old mesh_* to old_mesh15/); exact-file guard CLEAR; _replace_inplace: build_launch.py 4a2595cdef1a -> 262e446fc66b, append_launch_row.py 0328381332da -> a3bad65aaeef; templates create-only; _test_append_launch_row_entries 4/4 GREEN. R0A1 built: brief 222ca2b6a317, message f87e2ca62b20, both checks MATCH. Fable projection: 48% at 14:25Z + 1 -> about 49%, under 80%.

CURSOR: launching R0A1 (Fable) in the one free slot; R0A2 (Opus) when W5 or W6 lands; then R0B (Fable boss); writers W7.. after.

## 2026-12-09T14:29:43Z (clock) - R0A1 launched (Fable); W5, W6, R0A1 running

This section covers receipts lines 1-79 (Phase 0 receipts; 79: R0A1 launch, agent a11f8333b950d7ba9, model fable, gate time 2026-12-09T14:29:24Z). In flight: W5, W6 (writers, resumed), R0A1 - the cap of 3.

CURSOR: phase = REV_R0_CHECKS. Next landing: if a writer, record it (gen_writer_landing.py) and launch R0A2 (Opus; build_launch.py --lane R0A2) in its slot; then W7.. ; when R0A1 and R0A2 have both landed, write and launch R0B (Fable boss over both). Double-Fable parts so far: none.

## 2026-12-09T14:33:44Z (clock) - W5 landed and verified; launching R0A2 (Opus, by the text)

This section covers receipts lines 1-79 (Phase 0 receipts; R0A2's launch row comes next). Writer receipts at 11 lines (11: W5 landing). In flight: W6, R0A1.

W5 landed (agent a1458bd35000aa519, resumed once): 13 rows, Rev.8.6-11.14, sha f560e0294099; the full brief digest confirmed by the orchestrator (disk = launch row 762e29394c4a..., the lane's own resume check saw only a prefix and suffix); scratch-copy verification validator GREEN 0 problems 2 warnings, suite hard GREEN, EOL LF_CLEAN; landed copy Rev/writer_landed/W5/. Lane disclosure: a private script once held typed Greek search keys (never in a row; replaced before any MEASURED claim) - a candidate note for the close. R0A2 built: brief c2a3c64a67e1, message 9aed2db30838, both checks MATCH.

CURSOR: launching R0A2 (Opus, by the text) in W5's slot.

## 2026-12-09T14:34:12Z (clock) - R0A2 launched (Opus); W6, R0A1, R0A2 running; resume point

This section covers receipts lines 1-80 (Phase 0 receipts; 80: R0A2 launch, agent a3860e5b08ce1acc3, model opus, gate time 2026-12-09T14:33:46Z). Writer receipts at 11 lines. In flight: W6 (writer, resumed), R0A1 (Fable), R0A2 (Opus) - the cap of 3.

RESUME POINT (carriers current; nothing landed and unrecorded): writers W1-W5 landed and verified (Rev/writer_landed/W1..W5); W6 running; W7-W10 not yet built. R0 landed (review tooling in Rev/phase0_landed/R0/review, NOT installed: install only after R0B rules). R0A1 and R0A2 running blind. Fable weekly 48% at 14:25Z (R0A1 is the first Fable lane since).

CURSOR: phase = REV_R0_CHECKS. Next, in order:
1. On the W6 landing: record it (gen_writer_landing.py with the lane's deliverable sha; append_landing_row.py), then build W7 (build_writer_launch.py --part W7) and launch it (section, scan, E-81 on the writer receipts, gate last, SEND block copied whole, append_launch_row.py with the gate time).
2. On the R0A1 and R0A2 landings: EOL --check, landing JSON (outcome summarised from the lane's own JSON), phase0 append_landing_row.py, create-only copy to Rev/phase0_landed/<lane>/.
3. When both have landed: write BRIEF_R0B.template.md (Fable BOSS: rule on both checkers' defects, give exact corrections with expected digests, and rule on R0's four decisions: outage-stopped FIXUP, one L3, round-1 tier/wording routing, validate-then-commit), block 17, retrofit, install, launch R0B. Then apply its ruling to R0's files (an applier in the KB/W0B pattern), re-run R0's harness on the corrected files, and install the review tooling at SP/Rev/review/ (create-only).
4. Then the per-part review: for each landed part, L1 (Opus) + L2 (Fable), with L1F (Fable) added for W6, W4, W10, W9 as the 80% projection allows; then PB (Fable) per part.

## 2026-12-09T14:49:24Z (clock) - R0A1 landed (fit, 6 minor); Fable 49%; launching W7

This section covers receipts lines 1-11 of Rev/rev_writer_attempt_receipts.jsonl (W7's launch row comes next). Phase 0 receipts at 81 lines (81: R0A1 landing). In flight: W6 (writer, resumed), R0A2 (Opus check of R0).

R0A1 LANDED (agent a11f8333b950d7ba9, Fable): verdict fit, 6 minor DEFECTs, 0 blocking, each with an exact correction measured on a patched copy (D1 harness pins the pre-retrofit build_launch.py digest; D2 CRLF neighbour rows put a CR into a W4 brief with both checks MATCH; D3 E-65 name list too short; D4 case-sensitive blindness scan; D5 applier TypeError on null new, fails closed; D6 span corrections can move a seam through the accept step - a design ruling for the boss). The applier's accept step is now tested on real W1 rows (ACCEPT byte-exact; ACCEPT_WITH_CORRECTIONS = independent digest; validator-rejected correction leaves nothing; FIXUP refused). For the boss: the 80% cap is not a tool gate; RC keyed per part not per byte fix; R0's four questions; three brief/tool disagreements. EOL LF_CLEAN 14 files; landed create-only at Rev/phase0_landed/R0A1/ (final_message.md bbe3e2ad8d19, check_r0a1.json 56aac8e1df96, delta_*.json); landing row Phase 0 line 81.
USAGE (MEASURED, get_usage at this landing): Fable weekly 49% (48% before R0A1: one Fable lane measured at about 1 point, matching the projection); all models 48%. Under 80%.

W7 built: brief 53017ea14aac, message 5de5cec42c04, both checks MATCH.
CURSOR: launching W7 (Opus) in R0A1's slot. R0B (Fable boss) after R0A2 lands. Double-Fable parts so far: none.

## 2026-12-09T14:52:18Z (clock) - R0A2 landed (fit, 5 minor); launching R0B (Fable boss)

This section covers receipts lines 1-82 (Phase 0 receipts; 82: R0A2 landing; R0B's launch row comes next). Writer receipts at 12 lines (12: W7 launch, agent ade8be0dbe74957d1, gate time 2026-12-09T14:49:26Z). In flight: W6, W7 (writers).

R0A2 LANDED (agent a3860e5b08ce1acc3, Opus): verdict fit, 5 minor DEFECTs, 0 blocking, each with an exact correction on a byte copy (D1/D2 'carried above' vs rendered below in L1/L2; D3 L3 forbids directories whose files the builder would pin, latent; D4 Opus lens briefs copy section 11's 'check lanes are Fable lanes' with no OW-44 note; D5 PB runs the applier in place though told to run tools on copies, fails closed). Agrees with R0's F1-F8 from the bytes; states both sides of R0's four decisions; eight byte-cited concerns for Fable (no boss reads L3/RC; one RC per part; stall when the applier refuses; stale neighbour rows in PB2/FIXUP; no print-for-copy gate for review prompts; model/lens confound; L3 on Opus; span format). EOL LF_CLEAN 5 files; landed at Rev/phase0_landed/R0A2/ (check_r0a2.json 5368ce5c43b5, final_message.md 2e172c7b30eb, work/*); landing row line 82.

R0B (Fable BOSS on R0) defined by gen_r0b.py (whole text): rule every item of both checkers and their disagreements by evidence; one merged correction order on R0's landed bytes with expected LF digests, tested on copies, harness after, renders for W1, W4, W5; rule R0's four decisions and every concern; judge both lanes; owner questions named, never ruled. Pins 59: both checkers' landed outputs, the three briefs, R0's landed outputs and pins, W1-W5 rows, the validator, the ledger with OW-40 3772-3799 added. Block 17 via retrofit (old mesh to old_mesh16/); guard CLEAR; build_launch.py 262e446fc66b -> b3a54ea9abdf, append_launch_row.py a3bad65aaeef -> 1b5ba5a72439; template create-only; 4/4 GREEN. R0B built: brief ce41056647ee, message 932d74ca9618, both MATCH. Fable projection: 49% (14:49Z) + about 1-2 for a boss -> about 51%, under 80%.

CURSOR: launching R0B (Fable) in the free slot. After it: apply its ruling to copies of R0's files, verify every expected digest and the harness, install the review tooling create-only at SP/Rev/review/, then the per-part review.

## 2026-12-09T14:52:53Z (clock) - R0B first build refused by the gate (clock times read as refs); rebuilt

This section covers receipts lines 1-82 (Phase 0 receipts; no row added). In flight: W6, W7.

R0B's first build was REFUSED by the E-62 gate before any launch: its brief named two clock times (14:25 and 14:49) that the gate reads as references to no Revelation verse. The gate worked as designed; nothing was sent. Fix: the two lines reworded without clock times (template b8b4b7fa6ff1 -> f0ea3ee0efff via _replace_inplace, guard CLEAR); the unlaunched brief and message set aside as BRIEF_R0B.md.unlaunched_ce41056647ee and launch_message_R0B.txt.unlaunched_932d74ca9618; rebuilt: brief b0483e1476e2, message c22b990807ca, both MATCH, scan 0 unreal refs. Lesson for the close (candidate, not a ledger entry): write no clock time in a brief; times belong in receipts and CYCLE_STATE.

CURSOR: launching R0B (Fable boss).

## 2026-12-09T14:53:13Z (clock) - R0B launched (Fable boss); W6, W7, R0B running

This section covers receipts lines 1-83 (Phase 0 receipts; 83: R0B launch, agent ab827ce0527d9ad83, model fable, gate time 2026-12-09T14:52:54Z). Writer receipts at 12 lines. In flight: W6, W7 (writers), R0B (Fable boss) - the cap of 3.

CURSOR: phase = REV_R0_RULING. Next landing: a writer -> record it, launch the next writer (W8, then W9, W10) in its slot; R0B -> land it, apply its corrections in order to copies of R0's landed files in scratch, verify every expected_sha256_after and the harness, record its orchestrator procedures here, then install the review tooling create-only at SP/Rev/review/ and start the per-part review (L1 Opus + L2 Fable per landed part; L1F for W6, W4, W10, W9 as the projection allows; PB Fable). Double-Fable parts so far: none.

## 2026-12-09T15:10:16Z (clock) - R0B landed and review tooling installed; W6 landed; owner's original-language and persistence order

This section covers receipts lines 1-84 (Phase 0 receipts; 84: R0B landing). Writer receipts at 13 lines (13: W6 landing). In flight: W7.

R0B LANDED (agent ab827ce0527d9ad83, Fable boss): ACCEPT_WITH_CORRECTIONS, 20 corrections K01-K20 on 7 files; decisions (a) outage-stopped FIXUP resumes in place, not spent; (b) L3 in two halves A/B, never ALL; (c) round-1 boss may correct a re-measured tier finding, wording to end review; (d) validate-then-commit upheld. 12 orchestrator procedures in ruling_r0b.json (before the first review launch: a print-for-copy SEND gate for review messages, and a usage reading before each Fable launch). Owner question raised by the boss: re-version the strategy for section 11's Fable sentence (amended by OW-44) and section 8 rule 1's span notation? Landed at Rev/phase0_landed/R0B/ (13 files, LF_CLEAN; ruling 8d01f1bf65aa; corrected copies equal its expected digests); landing row 84.
APPLIED and INSTALLED: apply_r0b.py (scratch) applied the 20 corrections in order to R0's landed files; all 7 expected_sha256_after equal; R0's corrected harness all_ok, 113 runs, 24 refusing (14/14 arms); lens lanes L1/L2/L1F render for W1, W4, W5 with brief pin check and launch check MATCH; later lanes refuse cleanly for want of upstream inputs. Installed create-only at SP/Rev/review/ (12 files), each verified equal to its source (7 = R0B's expected digests, 5 = R0's landed bytes). PROCESS SLIP (orchestrator, disclosed): the pre-install digest check failed on a path-format error inside a python -c string and the install still ran, because the commands were not chained to stop on failure; the result was verified correct afterwards (12/12). Control from here: install steps are chained with && after their checks.

W6 LANDED (agent a37e014e8ef394845, resumed once after a 401): 7 rows, Rev.11.15-13.18, sha f2944f2b2be1; brief digest = launch row; scratch verification validator GREEN 0 problems 12 warnings, suite hard GREEN, EOL LF_CLEAN; landed at Rev/writer_landed/W6/; landing row 13. Lane-disclosed E-19 breach: one exact-path existence check on its own OUT file (candidate note for the close).

OWNER ORDER (Lowell, in this chat; verbatim in Rev/owner_inputs/owner_words_2026-12-09.md): add an original-language layer for Greek and Hebrew - grammar, the full range of a word's meaning, how it was used then, and how it is used in the Bible (Scripture interprets Scripture), faithfully; find the files and measure that they are safe (each download still needs the owner's yes with filename, source and size); and keep all of it - the method, how it improved during the run, each iteration and why, and the lessons - persistent and easy to find for later attempts and the end-of-Bible check. Then: "use some fable" to check whether that would be executed, especially the lessons. Research so far (gh api metadata only, nothing downloaded): byztxt/byzantine-majority-text tag v3.3.2 (the RP source already staged; public domain) has csv-unicode/strongs/with-parsing/REV.csv 234,616 bytes (blob 15ed...? see the research note) and ccat/no-variants/REV.csv 116,498 bytes; morphgnt/sblgnt has 87-Re-morphgnt.txt 616,102 bytes; the repository's governed raw already holds OSHB morphhb (Hebrew lemma + morphology, CC BY 4.0), UGNT (CC0) and CNTR SR (CC BY 4.0).
PLAN: check lanes LP1 (Fable) and LP2 (Opus), blind, on whether the records plus the orchestrator's draft plan (Rev/owner_inputs/orchestrator_plan_draft_2026-12-09.md) would execute the owner's message 6, especially the lessons; then a Fable boss. The per-part review waits for nothing here except slots: L1 lanes may start; L2 (the original-language lens) waits for the lexical layer so it can use it.

CURSOR: phase = REV_REVIEW_SETUP + OWNER_LEXICAL_ORDER. Launching LP1 and LP2; W8 next free slot.

## 2026-12-09T15:10:29Z (clock) - Erratum: the parsed REV.csv blob digest

This section covers receipts lines 1-84 (no row added).

ERRATUM to the section above (orchestrator): its research line wrote 'blob 15ed...? see the research note' for the Byzantine parsed REV.csv. That value was wrong: 15ed38450abe... is ACT.csv's blob. From the gh api output (copied, not typed): csv-unicode/strongs/with-parsing/REV.csv size 234616 blob bd9d4b1e02add50450963b8e4c527e1e41dccb47; csv-unicode/ccat/no-variants/REV.csv size 116498 blob 3965a1feea7a78ac7bd55c1ba9425b96bb87369e; both at byztxt/byzantine-majority-text ref v3.3.2. A research note with every candidate file will carry these values; none is downloaded.

## 2026-12-09T15:11:50Z (clock) - LP1/LP2 (persistence check pair) installed; launching

This section covers receipts lines 1-84 (Phase 0 receipts; LP1's launch row comes next). Writer receipts at 13 lines. In flight: W7.

LP1/LP2 installed (gen_lp.py, whole texts): blind pair on the owner's persistence order; pins 20 (owner words, draft plan, CYCLE_STATE snapshot a7628a810947, five memory snapshots, playbook v6 and v1, learning log, metrics, method record v9 and v1, method-change proposals, proposer brief, transparency readme, resume prompt, the learning-log appender, ledger ranges OW-14, OW-17, OW-18, OW-42-44). Retrofit block 18: build_launch.py b3a54ea9abdf -> 4d0f47aaeb33, append_launch_row.py 1b5ba5a72439 -> 985e470d08a5; guard CLEAR; 4/4 GREEN. LP1 brief e9a881123abe message 1db5f00c9f70; LP2 brief e5f135bf82cc message 97f5dd296b8b; all MATCH; scans 0 unreal refs. NOTE: LP1/LP2 pin the learning log, the method record and the ledger, so L-0134 and OW-45 wait until they land (the order itself is already durable in this log and in Rev/owner_inputs/).
USAGE (MEASURED, get_usage before this Fable launch): Fable weekly 51%, all models 50%. Projection with LP1 + a boss: about 54%, under 80%.

CURSOR: launching LP1 (Fable) then LP2 (Opus). W8 next.

## 2026-12-09T15:12:28Z (clock) - LP1 and LP2 launched; W7, LP1, LP2 running

This section covers receipts lines 1-86 (Phase 0 receipts; 85: LP1 launch, agent afe0d9c39f84656ed, fable, gate 2026-12-09T15:11:50Z; 86: LP2 launch, agent af7ba3430eb70bb3a, opus, gate 2026-12-09T15:12:08Z). Writer receipts at 13 lines. In flight: W7, LP1, LP2 - the cap of 3.

CURSOR: phase = REV_REVIEW_SETUP + OWNER_LEXICAL_ORDER. While they run: research (gh api metadata only) for the lexical files, into a research note; nothing downloaded without the owner's per-file yes. Next landings: W7 -> record; launch W8. LP1+LP2 both landed -> Fable boss LPB on them; then L-0134 and OW-45 (both wait on the LP pins).

## 2026-12-09T15:15:47Z (clock) - Owner decisions: lexical downloads A-E approved; strategy re-version at close; local checkpoint commit now

This section covers receipts lines 1-86 (no row added). In flight: W7, LP1, LP2.

OWNER DECISIONS (Lowell, in this chat, by the question tool; answers verbatim):
1. Greek file sets: "A: Byzantine parsing (Recommended),B: SBLGNT parsing (Recommended),C: Greek lexicons (Recommended),D: Period usage, LSJ (Recommended)".
2. Hebrew: "Yes, download E (Recommended)".
3. Strategy re-version (the R0B owner question): "At Revelation's close (Recommended)" - keep the briefs' notes now; re-version the strategy once at the close.
4. Checkpoint: "Commit locally now (Recommended)" - a local checkpoint commit now; no push, no PR until the book closes; excluding transcripts, shell outputs, scratch and the Greek data.
The per-file yes (OW-31) is given for every file listed in Rev/owner_inputs/lexical_candidates.v1.json (sha d990398b245d; 64 files in sets A-E, 63,846,991 bytes; each with repo, pinned commit, path, size and git blob sha1, generated from gh api metadata). Not offered: tagged LXX (non-commercial licenses), Moulton-Milligan (no open structured copy found).

PLAN: download each file by its git blob sha1 through the GitHub blobs API (content-addressed) into a new empty folder per set under M8/lexical_substrate/ (not greek_substrate, whose verifier fails closed on unexpected files); verify blob sha1 and size; UTF-8 text or XML only, XML parsed with no external entities; readers run with python -I from a scripts folder outside it; compare the RP and SBLGNT parsed Revelation words with the staged Rev_rp.txt and Rev_sbl.txt; write a staging receipt. Then the checkpoint commit (validator first).

## 2026-12-09T15:20:47Z (clock) - LP1 landed (NOT YET); lexical files downloaded and verified; full resume point

This section covers receipts lines 1-87 (Phase 0 receipts; 87: LP1 landing). Writer receipts at 13 lines (W1-W6 landed; W7 running). In flight: W7 (writer, agent ade8be0dbe74957d1), LP2 (Opus persistence check, agent af7ba3430eb70bb3a).

LP1 LANDED (Fable, agent afe0d9c39f84656ed): verdict NOT YET; landed at Rev/phase0_landed/LP1/ (check_lp1.json 4f99b3d40745, final_message.md a65fdffff697); row 87. Key: no front door (proposes a generated M8_fable/START_HERE.md with a --check at the close gate and at resume generation); method v9 cites no L or E ids; learning-log capture lags (1 row for Revelation vs 33 landings); four section-D lessons unrecorded; DAD behind (cursor E-68/OW-30 vs E-93/OW-44, reported); OW-45 'at a quiet point' is WRONG_TIME - write its exact bytes to a file now.
LEXICAL DOWNLOAD DONE: M8/lexical_substrate/ (A-E), 63 files (not 64 - the earlier count in this log was wrong: 27+27+3+2+4), 63,846,991 bytes; every file's git blob sha1 and size equal lexical_candidates.v1.json; all UTF-8, no NUL, 7 with BOM, 2 with CR (raw upstream bytes kept); 3 XML files parse, no DOCTYPE or ENTITY declarations; receipt M8/lexical_substrate/STAGING_RECEIPT.v1.json (raw-byte digests). Never commit lexical_substrate (as greek_substrate).
VALIDATOR: validate_workspace_policy.ps1 -ScopeWorktreeId logos-t423-m8-fable -> status pass, 0 blocking, 4 warnings (other lanes' historical counts).

RESUME POINT (carriers current; nothing landed and unrecorded):
1. CHECKPOINT COMMIT (owner: "Commit locally now (Recommended)"; local only, no push). The tree EOL audit (_eol_digest_audit.py --tree) was started; read its result, fix nothing silently. Stage ONLY: sp_durable/Rev/** EXCEPT Rev/owner_inputs/memory_snapshot/ (private assistant memory: never commit); ERROR_PATTERN_LEDGER.v1.md; orchestration_learning_log.v1.jsonl; sp_durable/campaign/_inflight_pin_guard.py, _launch_message_check.py, eol_digest_corrections.v1.jsonl (and their .pre_ backups if the repo's precedent commits .pre_ files - check git ls-files first). EXCLUDE: Rom/**, book_strategy/Rom.md, CURRENT_STATE.v1.json and RESUME_PROMPT_CURRENT.md (changed by another lane), transcripts, shell_outputs, orchestrator_scratch, greek_substrate, lexical_substrate. Message ends with the Co-Authored-By line. Then re-run the scoped validator.
2. NOW (LP1 remedy, no ledger write): write Rev/owner_inputs/OW45_draft.md (the exact OW-45 text: owner words verbatim by reference to owner_words_2026-12-09.md, the four decisions above, scope, the per-file download rule, faithfulness rule, persistence rule) and Rev/owner_inputs/pending_lessons_2026-12-09.jsonl (L-0134..: the owner's order; the clock-times gate refusal; the install-ran-after-failed-check slip; the whole-file pin defect; resume-in-place x3; typed-Greek-in-private-script; E-19 existence-check breach in W6). Append them to the learning log and the ledger when the LP pins release (after LPB lands).
3. On LP2's landing: land it; build LPB (Fable boss over LP1+LP2; pins both + LP_PINS) via the gen/retrofit pattern; usage reading first.
4. W8: launch now under the same writer method as W1-W7 (uniform writer method across all ten parts); the lexical layer enters every part through the review's L2 lens. WHY: consistency of the writer method across parts, and the owner's grammar order applied uniformly in review.
5. LEXICAL LAYER BUILD (method change ordered by the owner): an Opus build lane X1 for a Revelation lexical tool (lemma + parsing for every RP and SBLGNT word of Revelation aligned to Rev_rp.txt/Rev_sbl.txt; whole-NT concordance by lemma over set A; lexicon lookups C/D/E, each output tiered MEASURED/REPORTED), then X1A1 (Fable) + X1A2 (Opus) blind checks and X1B (Fable boss); then add its outputs to the L2 template's pins (via the review builder) before any L2 launch. L1 (Opus) lanes may launch before that.
6. Fable weekly 51% at 15:11Z.
