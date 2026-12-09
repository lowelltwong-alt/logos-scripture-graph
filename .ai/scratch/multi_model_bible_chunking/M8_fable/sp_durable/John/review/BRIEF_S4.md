# S4: FRESH DISTINCT-CHECKER REVIEW of the John FIXUP-3 applied rows (M8_fable, hard-book track)

You are the DISTINCT CHECKER S4 for John. The work is candidate-only, NON-AUTHORIZING research. This brief is binding.
Attempt `john_fixup3_wave_review_s4_a1`, execution `john_fixup3_wave_review_s4_a1#e1`. You run on claude-opus-5-5 (OW-25).

## CURSOR FIRST (ruling S3-06; this is your first step)

Write OUT\work\cursor_brief.json before any other step. Here OUT is `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_s4`, so the file is
`C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_s4\work\cursor_brief.json`; the `work` folder already exists. Write it with the Write tool, before you read,
hash or run anything else, as one JSON object: `{"attempt_id":"john_fixup3_wave_review_s4_a1","step":"cursor_first","done":[],
"next_cursor":"verify the brief digest, then read TOOLKIT.md"}`. Rewrite it after every bounded unit of work with the
units done and the exact next cursor.

**FORBIDDEN existence-check forms, one by one:** ls, dir, Get-ChildItem, find, any shell wildcard, the Glob tool,
Test-Path, test -e, os.path.exists or isfile, and wc, tail or head used as an existence probe. You use none of them,
on any path. **The Grep tool may be used only on one exact named file and never on a directory.** Your deliverable
records, in `e19_calls`, every such call you made (the list should be empty) and whether the Grep tool ever received a
directory or a glob or type filter.

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_s4

## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_s4` already exists, and so does `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_s4\work`. Write your
deliverable directly to `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_s4\john_fixup3_wave_review_S4.json`. **Never run any existence check, listing, glob or recursive search
against it or any other directory.** A shell wildcard is a glob.

**EXACT-PATH LAW:** every path you may read is named in this brief. Open each by that exact path. No directory
listing, no glob, no recursive search, no looking around. **A content search with a glob or file-type filter is a glob,
even when every file it can reach is pinned:** two earlier spot reviews on this book disclosed exactly that (S2-10, and
S3-06 records the recurrence). Search a named file by its exact path, or read it. State in your final message that you
ran no listing and no glob. **Never open any session or agent transcript, `.output` file or compaction summary path,
including your own, even if your context names one; if your context is compacted, rebuild from your OUT working files
only, starting with `work\cursor_brief.json`.**

## GOVERNANCE

- SP is `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable`. It is read-only for you. Write nothing under SP, not even a debug file.
- Every file you write goes under `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_s4`: the deliverable at the exact path above, and your own scripts, private
  copies and tool reports under `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_s4\work\`. Nothing anywhere else.
- Never run git, never write a receipt, never touch any registry.
- **FORBIDDEN:** any path under `.ai\scratch\multi_model_bible_chunking\` belonging to `M1_cursor`,
  `M2_claude_sonnet5`, `M3_claude_frontier`, `M4_codex_gpt55`, `M5_gemini_thinking`, `M6_fable5`, `M7_sol` or
  `comparison\`; every other book's directory under SP; the Greek apparatus and the Swete reference directories under
  `greek_substrate\`; the writers' and the fix-up authors' OUT directories, their final messages (`final_*.json`) and
  every receipt file other than the extract pinned below; the S1, S2 and S3 review deliverables, their briefs and their
  prose; the controlling queues and the controlling briefs. You judge the rows from the bytes, the strategy, the
  rulings and your own runs. A record of what someone did is a claim to test.
- **Running Python:** always set `PYTHONDONTWRITEBYTECODE=1`, `PYTHONUTF8=1` and `PYTHONIOENCODING=utf-8`, and set
  `TEMP`, `TMP` and `TMPDIR` to `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_s4\work\tmp` (create it first; selftests and the fixtures make temporary files),
  then run `python -B`. The suite and the fixtures start child processes; without the variables a child could write
  bytecode under SP, which is a write under SP.
- **The tools you may RUN** are exactly these, each on PRIVATE COPIES of rows under `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_s4\work\` and with every
  output path under `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_s4\work\`:
  `SP\John\tools\check_tiling.py` (`ROWS.jsonl --range John.1.1-John.21.25`), `SP\John\tools\ngram7.py`
  (`ROWS.jsonl --gate 10`), `SP\John\tools\run_validator_suite.py` (it writes `<copy>.validator_report.json` beside its
  input, so it must only ever see a copy in your `work\`), `SP\John\writer_lanes\_validate_writer_part_john.py`
  (`ROWS.jsonl --part Wn --book-index COMBINED.jsonl`; it writes nothing), `SP\John\tools\check_register.py`
  (`ROWS.jsonl`, or the selftest flag the code defines; it prints JSON), `SP\John\review\cwo_sweep_john.py` and its
  pre-TF-7 copy `SP\John\review\cwo_sweep_john.py.pre_5754bf2e528b` (`ROWS.jsonl`, or the selftest flag the code
  defines; each prints JSON to standard output: redirect it to a file under your `work\`), and
  `SP\John\fixup\fx3\fixtures_fx3.py` (`SCRATCH_DIR`, a new directory under your `work\`). From your own scripts you
  may IMPORT `SP\John\tools\john_lib.py` (its `collate_greek`, `skeleton` and run pattern) and
  `SP\John\fixup\fx3\fx3_licence.py` (its licence map, span helpers and `field_digest`; importing reads the round-3
  rulings, the TF-7 coverage report v2 and the FIXUP-2 applied rows, all pinned). `SP\John\fixup\fx3\land_fixup3.py`,
  `make_baseline3.py` and `build_fixup3.py` are READ ONLY: run as scripts they write under SP. Every other pinned tool
  is READ ONLY: `normalize_greek_in_json.py --write` and other tools under `SP\John\tools\` write files when run.

## Your role

Nine writer parts (W1-W9, each on claude-opus-5-5, blind to one another) tiled the 879 WEB verses of John. Three spot
reviews and three controlling executions followed, with three fix-up waves. The third controlling execution ruled on
the third review's findings (12 rulings: S3-01, S3-02, S3-03, S3-04, S3-05, S3-06, S3-07, S3-08, S3-09, S3-10, S3-11, GATE-E3; 7 unresolved-uncertainty items; 2
new corpus-wide orders, CWO-JOHN-07 and CWO-JOHN-08; every round-1 and round-2 ruling stands). Two tool fixes were
installed by receipt (TF-7, the -07 and -08 arms of the CWO sweep with selftest vectors; TF-8, the FIXUP-3 toolset
with whole-field digests), and FIXUP-3 landed on W2, W4, W5, W6, W7 and W8. W8 ran twice: its first execution landed
with a problem (a triage rise on W8-001) and was not applied; its second execution was applied and carried seven
fields unchanged from the first. W1, W3 and W9 were not in FIXUP-3. The orchestrator applied it into
`SP\John\fixup\draft_rows_fixup3_applied.jsonl` (153 rows). You authored none of the rows, the strategy, the
tools, any fix-up, any ruling or any earlier review. Your readiness verdict decides whether the two blind row-review
lanes and the ORIGINAL_LANGUAGE_OR_VERSIONAL lens may launch on these rows. This is a spot review, not a lens: it does
not count toward the strategy's §11 lens record.

## THE GATE YOU TEST (verbatim from `gate.s2_conditions` of the round-3 rulings)

- **0.** Meaning here: the conditions for S4, the next fresh check.
- **1.** Every FIXUP-3 change lies inside an exact span ordered in this ruling, and every byte outside those spans is unchanged, proven by the TF-8 field digests.
- **2.** S4 reads in full every row that FIXUP-3 changed.
- **3.** CWO-JOHN-01 through CWO-JOHN-08 give 0 true hits through the installed tool, and cor_ gives 0. Every remaining hit is classed by hand as not_defect with its reason.
- **4.** HARD members unchanged and passing: suite hard_status GREEN, role_tokens GREEN, tiling 879/879 over 153 rows, ngram7 GREEN at gate 10, Greek bytes and run order unchanged against John_rp.txt and John_sbl.txt.
- **5.** The manifest records validator runs for all nine parts W1-W9.
- **6.** The TF-7 selftest passes on the installed tool.
- **7.** The digests of the applied rows and source rows match the manifest.
- **8.** No confidence is raised, no span or unit_type is changed, and frontier routing is kept.
- **9.** The skeleton witness checks in W6-007, W6-009, W6-013, W6-021 and W7-016 are done against the witness bytes.
- **10.** S4 records readiness in ACCEPT form: fit, or fit_with_changes.

The last condition binds you directly: the readiness value is `fit` (the rows are fit as they stand) or
`fit_with_changes` (with every required change named by row). For the others the orchestrator's records say MET; you
test each one from the bytes and your own runs. A record is a claim, not a finding. The gate's `primaries_may_launch`
is false; flipping it is the orchestrator's receipt act after your deliverable lands, not yours.

## LINE ENDINGS (ledger E-73; read this before you compare any digest)

The repository normalizes text to LF. Some digests recorded in this campaign were taken on CRLF bytes of files that
are now LF on disk; their content is otherwise the same. `SP\campaign\eol_digest_corrections.v1.jsonl` has one row per
affected pair: `path`, `recorded_sha256`, `canonical_lf_sha256`, `recorded_in`, `recorded_in_row`. The extract's
`orchestrator_measured` block classifies every (path, digest) pair it carries; the orchestrator MEASURED 65 pairs: 64 match, 1 outside_sp.
A pair classed `outside_sp` names a file in the orchestrator's scratch area, which you may not open: record it as
not testable by you, not as drift.

When a recorded digest does not equal the sha256 of the bytes you read:
- compute the CRLF form yourself (normalize to LF, then replace each LF with CR LF) and hash it; if that equals the
  recorded digest, it is the E-73 class and NOT drift;
- if the path is a tool and a later receipt row in the extract records the digest now on disk, it is superseded and
  NOT drift;
- otherwise it IS drift: report it as a finding with both digests.
The digests in the PINNED INPUTS table below are all of the bytes now on disk; a mismatch there is a hard stop.

## PINNED INPUTS

Verify nothing you read has changed: these are the sha256 digests of the files as this brief was built.

| input | sha256 |
|---|---|
| `SP\John\fixup\draft_rows_fixup3_applied.jsonl` | `c4a7e7dbb757c039a6a1a8317d236d650968f4d2d1925cdbcf04b324c0e80cf4` |
| `SP\John\fixup\draft_rows_fixup3_applied.manifest.json` | `36118de82bf0d14eaca6dfe618ed92b6778418786bde5ff78cc264a526a27e36` |
| `SP\John\fixup\draft_rows_fixup2_applied.jsonl` | `9a4dcd728f3dfdeedd78ec6db45608e89e89a19b0e048ea8ade4f534cdae23a4` |
| `SP\John\fixup\draft_rows_fixup2_applied.manifest.json` | `29087fdca8ab041b341bc587caeb7c488c444fa3df41c517c1b3241e600d280f` |
| `SP\John\review\john_controlling_agent_rulings_r3_e1.v1.json` | `2fe08a21fb0002e6b34f359f287bf248df8113827e19f6219a74e9b2275c6fe2` |
| `SP\John\review\john_controlling_agent_rulings_r2_e1.v1.json` | `ef4c081f8c4220fcd21c38ca2f0b3356814cd30852389fcacecae04a790ad0ee` |
| `SP\John\review\john_controlling_agent_rulings_r1_e1.v1.json` | `bd6f7e27d12bb4d7560831cc39c9bad1a7511b4721b5588381f7a80e69506998` |
| `SP\John\review\tool_fixes\s4_receipt_extract.v1.json` | `29542035c1f456d9735d9fa27b41374f64ab3396ebcc2e4dae49789c01cd0f07` |
| `SP\John\review\cwo_john_tf7_sweep_report.v2.json` | `a02e1bca97e02e547932a06253b1d8b3541b55169fedf249a0d7d913ae7013d3` |
| `SP\John\review\tool_fixes\cwo_sweep_tf7_selftest.result.json` | `b3b701681e14c268951e4ad8e63ffcaea2d7aa3ff4758665bf42201c0d4f11ed` |
| `SP\John\fixup\fx3\triage_baseline_fixup2_applied.v1.json` | `57aeb20f5fbb600cf213e13852f3fb41a9252bd241926e8bc3c1609bc81e5ddf` |
| `SP\John\review\cwo_sweep_john.py` | `9dc65f189010b508a3986e11ccc7015dc21e93d62a83ab50f7642151c823780e` |
| `SP\John\review\cwo_sweep_john.py.pre_5754bf2e528b` | `5754bf2e528b5d27841b53f23c73270b56a9b539e20afcab5bff5a5a94d9e98d` |
| `SP\John\fixup\fx3\fx3_licence.py` | `e5b86fb51e1fb595af6bec1d142775675d75b95612ca8860daf828d93c6d7899` |
| `SP\John\fixup\fx3\land_fixup3.py` | `9c9d56b461f6d2ba094a8c627ea1936b89060a77a598931a4760976c57650ac4` |
| `SP\John\fixup\fx3\fixtures_fx3.py` | `99de42a27a907ce1fcd9ec47979552895036ddedcbafb53ea9840e2f12e71762` |
| `SP\John\fixup\fx3\fixtures_fx3.result.json` | `afcfbd5b40701104556a3d75b0ebd35291cb674b7fec1d6fe4dc8552b1a115ae` |
| `SP\John\fixup\fx3\make_baseline3.py` | `87229c8de572fcb19c820bfa0c9c8ef12dbff1db73bc7be0a5cce5344d62fe1a` |
| `SP\John\fixup\fx3\build_fixup3.py` | `0d5f13361d481910bd239d7eaeeb0867faaa1d541188c2e58b870d0b3fcf7914` |
| `SP\John\fixup\FIXUP3_BRIEF_W2.md` | `9d18f92ae4fbb18c7aa5894612c0e5deb9c7991202e029f0c3d729b6bdb70cdd` |
| `SP\John\fixup\landed3\W2_e1\fixup3_W2_rows.jsonl` | `ba874e76cea41e6b7e7650af0ca7a921010bb9c8fe63548c65548c38b243e34a` |
| `SP\John\fixup\landed3\W2_e1\fixup3_W2_changes.json` | `f8ffc83927258a27606a66af7faddca76e180536add0802d47edb0095d2860cb` |
| `SP\John\fixup\landed3\W2_e1\fixup3_W2_field_digests.lander.json` | `6d344018c77351a299e106e93846ae587b1babdadfe6468fcb8dc92aaf119eff` |
| `SP\John\fixup\FIXUP3_BRIEF_W4.md` | `102ce15237d3f1d54d9b77d3c9c49225634909c240af3232331ff24c7f4e3298` |
| `SP\John\fixup\landed3\W4_e1\fixup3_W4_rows.jsonl` | `c42b3ccee781a1adcdadd4fe6a4b508166853cc4918cb796a7a9d980aa114075` |
| `SP\John\fixup\landed3\W4_e1\fixup3_W4_changes.json` | `7565807f48a5af79edd1fa860aa08930fdc9b03c67639a458b2c1be3f1b3b5e4` |
| `SP\John\fixup\landed3\W4_e1\fixup3_W4_field_digests.lander.json` | `ad34f4c5a9b4052734cf3f447bb3b493396bfa41e2502120b80c70174e095408` |
| `SP\John\fixup\FIXUP3_BRIEF_W5.md` | `c08562d4defbc90a9c0ed874672dfdd5a98786fa59a52e216cd833a7958987d8` |
| `SP\John\fixup\landed3\W5_e1\fixup3_W5_rows.jsonl` | `7aa53ecd289c936ab144a3df42cfeb9118061d43cc0d07236f21e21a4a9ef3cd` |
| `SP\John\fixup\landed3\W5_e1\fixup3_W5_changes.json` | `4188903113a52d23d5fdf48bd1cc6a514a0ba086ff7d85f7f801c0b9db93aa95` |
| `SP\John\fixup\landed3\W5_e1\fixup3_W5_field_digests.lander.json` | `2afc214ed7d9f3e4a63046fadd790b2db0a026abb1dc03e3923400fb9b5b7c5e` |
| `SP\John\fixup\FIXUP3_BRIEF_W6.md` | `fbe63f0bb47e198ef9481f3bac75e8873a8012b180e8de77ab2a333be3e2a093` |
| `SP\John\fixup\landed3\W6_e1\fixup3_W6_rows.jsonl` | `0d05e1946c33a8f58dc4324d5e55337b3ea1a705b15463f3cbc9fbe187dc4bd1` |
| `SP\John\fixup\landed3\W6_e1\fixup3_W6_changes.json` | `2e51a400ca8138dce83192542674965129b26e2838c76367883c6a14a2af1df3` |
| `SP\John\fixup\landed3\W6_e1\fixup3_W6_field_digests.lander.json` | `96b3543da4eee0212914d63ffeace2c78d437811d6ea89fa3005410381838b28` |
| `SP\John\fixup\FIXUP3_BRIEF_W7.md` | `bc21af47bb7e435e2d798f925baeec7597e0465daccc7a9a3a456b10c381cb1c` |
| `SP\John\fixup\landed3\W7_e1\fixup3_W7_rows.jsonl` | `6ab9ffd788af8ead950125e14f54173122e470fed182431eac2b93bbceaf8259` |
| `SP\John\fixup\landed3\W7_e1\fixup3_W7_changes.json` | `4f7e49b3851b796517b197acc05a155a96b651002f181dd136536fe8f4e021ba` |
| `SP\John\fixup\landed3\W7_e1\fixup3_W7_field_digests.lander.json` | `9ae069b85129a1285671a195564210ea2ca6fbacf70592c7892d381ad6991ac7` |
| `SP\John\fixup\FIXUP3_BRIEF_W8.md` | `7fffe77add67d7346db5f1477be420404c2f8ea76b4d6e72c2d417ef4d2908d5` |
| `SP\John\fixup\landed3\W8_e1\fixup3_W8_rows.jsonl` | `5aab30332d306ce443a375a604ac1e2f18254cb65180f9587c5eb8f3d016474b` |
| `SP\John\fixup\landed3\W8_e1\fixup3_W8_changes.json` | `12fe4f51118f8c194dbd72e1156bc6f08f38af55f6b3bc0605452c11ddde617b` |
| `SP\John\fixup\landed3\W8_e1\fixup3_W8_field_digests.lander.json` | `33dc9bfe82ab22763aa479e8c9ff160cd456099e26dfe0f4c25671618939d63a` |
| `SP\John\fixup\FIXUP3_BRIEF_W8_e2.md` | `cf7343ec65dc7a4c3fc8ebf50638c8f76414bceff2e5ef40226da3fecb3c0ac6` |
| `SP\John\fixup\landed3\W8_e2\fixup3_W8_rows.jsonl` | `22b4e8f9eb4134679c13360917a4aff9978b43573a76a278bf0387005249c24e` |
| `SP\John\fixup\landed3\W8_e2\fixup3_W8_changes.json` | `b100ff0390350aca06c627428d01e2052a5f759bd4d86f41ed4c79c87fbcc7e9` |
| `SP\John\fixup\landed3\W8_e2\fixup3_W8_field_digests.lander.json` | `3497337dd11737003457433864074df2fc4c5b9847e61dc1804c8f4b5eb1c0d6` |
| `SP\campaign\eol_digest_corrections.v1.jsonl` | `fedee6a4359805cb92ec864e5b3c657967815e6a75d086b346fa0d600dc6f92f` |
| `SP\John\tools\TOOLKIT.md` | `0c4a72bf0f0e9c1b76c3910e53c412a4f4a81be4019490c7bbc053e0f0160f49` |
| `SP\John\book_strategy_John.md` | `c56b8e60982ba7b2ce90cbdb6e9627ad09a3b0afd7411b88e62a8b8eabef5dbf` |
| `SP\John\strategy_plan_John.json` | `84be6f41d6169b9b8658c7defa020dfbd1a574afe6102d7b5ad46db5ccd3667d` |
| `SP\John\John_rp.txt` | `8e426d949d31c8a6a3d036ee3e18393aa5b9890d64ab5f73b95ae350a30965b1` |
| `SP\John\John_sbl.txt` | `b6ee7075a4634b09ac06de69ae753f97f8d68c2da37d84f184e5396144c30194` |
| `SP\John\John_web_clean.txt` | `d05ef3d3f5081ab96f1a2f0f107f87ba5d7386776b8e142c7f6b207064043501` |
| `SP\John\verse_inventory.json` | `369c5528f506dde65a81efde46c5a9c518cb4e16f3d67b7c980c91c250876261` |
| `SP\John\web_greek_verse_check.json` | `5222ded2cf72654fb1c90ca85ca32294ef218a7ffa16a2a7903303657460881e` |
| `SP\John\web_greek_offset_map.json` | `d30732d2cb9c124b29d5cfe16efc7bde5f1f7b6080b67f199ff1133853d8552f` |
| `SP\John\pmarks_John.json` | `4ad334ef40c71e4c9b16d4aa1ff8444539d941bc9f0266f52b07755217c098eb` |
| `SP\John\john_device_inventory.json` | `e87fa3e45efe73937d7fd6774a7c27a45ae827b61d2fa2a7ca4e2957c3ecfb4e` |
| `SP\John\tools\john_lib.py` | `56fe64e65cd6e612aac3eb6252b5587dfe0d2137a20628ee6f2fe05800c58e96` |
| `SP\..\greek_substrate\tools\greek_lib.py` | `a0bab9868a824784af2c521ff584bb5079738ed16e5cb72b4f300614b0911dfd` |
| `SP\John\tools\check_tiling.py` | `6c1252d0451ef01eecb6a147c157785eb716292603bc678483347cc51c0aa54a` |
| `SP\John\tools\run_validator_suite.py` | `1d2376fee9e77a21ad1bb4198ec31b612cf9ccc6e07e9dc0fd0e535a8da99c92` |
| `SP\John\tools\citation_sweep.py` | `dec3ab33e8efeab154794dcd33ec9c2da8f59b0410a488b871969ff62b9eb81b` |
| `SP\John\tools\normalize_greek_in_json.py` | `15338500b24f5c81b7d0d3ed362bdb7ef4e63c9381105845b2f0d7b01ddd55f7` |
| `SP\John\tools\check_web_quotes.py` | `ca9ca8a306a7c389c99ce2a1216bf69c503dcfd44165d4eb59920c87a0b987e8` |
| `SP\John\tools\check_refs_mirror.py` | `be69573ab1044cafaa3c3ae54403b709ca8aac6cf993396710de1ba6d244377c` |
| `SP\John\tools\check_marks.py` | `843f121c00d8480fda146defeb55c0c49af5f8e09c126b0aaf19bb4b239f3a40` |
| `SP\John\tools\check_universals.py` | `ad1499b17f2b6d92037c0be6f647869831c1a145472dae2bca307175af26bd9e` |
| `SP\John\tools\ngram7.py` | `25b318f44ca8bf68468f565187b71e5f9bf97ef14308beb602c9b6f90327c1e5` |
| `SP\John\tools\cap_sweep.py` | `30d4391087b59f2ad4c2fc9648260a66d4f1f3bf7aa3c16c02928edf376522b3` |
| `SP\John\tools\check_register.py` | `00710ceef45c22cbb0e8d84ce02ffef34fbae70643bbdab868ddac2d57c4dd88` |
| `SP\John\tools\check_role_tokens.py` | `9a769f9c545e3b421bbe7f8bbebc3d4425df80f10f54cc98cecb63f85df228e6` |
| `SP\John\tools\check_placeholders.py` | `864b624ff0a937863a6be8d634fd7e3e80b3a949d214b09e1cf20722969e0ebe` |
| `SP\John\writer_lanes\_validate_writer_part_john.py` | `e8bcea89485e39627b39bb04e9f176d3133aad6db95040ddad1467803c9a4a1f` |
| `SP\campaign\grader_models.v1.json` | `cf88544383c707c6e2d87c75829740d696ede0e537403284da0ee84cc239526d` |
| `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md` | `4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66` |
| `SP\..\ERROR_PATTERN_LEDGER.v1.md` | `0d7ee455cdec489568f717e56c9873c5bff12e13d642a14260fb3d361c560577` |

How you may use each input:

- `SP\John\fixup\draft_rows_fixup3_applied.jsonl`: READ; copy to work\ before running anything on it. THE ROWS UNDER REVIEW: the FIXUP-3 applied rows.
- `SP\John\fixup\draft_rows_fixup3_applied.manifest.json`: READ. The FIXUP-3 apply manifest: source rows, the execution each part was applied from, each part's changes, the diff by part, the validator runs for all nine parts, the maintainer notice and the checks on the orchestrator's scratch copy; a claim.
- `SP\John\fixup\draft_rows_fixup2_applied.jsonl`: READ; copy to work\ before running anything on it. The rows before FIXUP-3 (the FIXUP-2 applied rows).
- `SP\John\fixup\draft_rows_fixup2_applied.manifest.json`: READ. The FIXUP-2 apply manifest; a claim.
- `SP\John\review\john_controlling_agent_rulings_r3_e1.v1.json`: READ whole. The round-3 rulings: every ruling, the unresolved uncertainty, the corpus-wide orders CWO-JOHN-07/-08, the items routed to fable_end_review and the gate.
- `SP\John\review\john_controlling_agent_rulings_r2_e1.v1.json`: READ (rulings, corpus_wide_orders, gate). The round-2 rulings, which stand.
- `SP\John\review\john_controlling_agent_rulings_r1_e1.v1.json`: READ (rulings, corpus_wide_orders, gate). The round-1 rulings, which stand.
- `SP\John\review\tool_fixes\s4_receipt_extract.v1.json`: READ. Whitelisted fields of review receipts rows 66-84 (TF-7, the TF-7 coverage report, TF-8, the gate flip, the FIXUP-3 launches with each licence map inlined, the FIXUP-3 completions and the post-FIXUP-3 coverage report) and the orchestrator's digest classes; a claim to test.
- `SP\John\review\cwo_john_tf7_sweep_report.v2.json`: READ. The TF-7 coverage report on the FIXUP-2 applied rows with every hit's disposition; a claim to test.
- `SP\John\review\tool_fixes\cwo_sweep_tf7_selftest.result.json`: READ. The TF-7 selftest result recorded at install; a claim to test.
- `SP\John\fixup\fx3\triage_baseline_fixup2_applied.v1.json`: READ. The frozen triage baseline and classified sweep hits the FIXUP-3 lander compares with (padded ids); a claim.
- `SP\John\review\cwo_sweep_john.py`: RUN on a private copy; redirect its standard output to a file under OUT\work. The CWO sweep as TF-7 installed it (01-08 and cor).
- `SP\John\review\cwo_sweep_john.py.pre_5754bf2e528b`: RUN on a private copy; redirect its standard output to a file under OUT\work. The CWO sweep before TF-7.
- `SP\John\fixup\fx3\fx3_licence.py`: IMPORT from your own scripts only. The FIXUP-3 licence map, the span helpers and field_digest, which the lander's diff gate reads.
- `SP\John\fixup\fx3\land_fixup3.py`: READ ONLY (run as a script it writes under SP). The FIXUP-3 lander as TF-8 installed it.
- `SP\John\fixup\fx3\fixtures_fx3.py`: RUN with SCRATCH_DIR a new directory under OUT\work. The FIXUP-3 licence and lander fixtures as TF-8 installed them.
- `SP\John\fixup\fx3\fixtures_fx3.result.json`: READ. The fixtures result recorded at install; a claim to test.
- `SP\John\fixup\fx3\make_baseline3.py`: READ ONLY (run as a script it writes under SP). The builder of the FIXUP-3 triage baseline.
- `SP\John\fixup\fx3\build_fixup3.py`: READ ONLY (run as a script it writes under SP). The builder of the FIXUP-3 briefs and licence maps.
- `SP\John\fixup\FIXUP3_BRIEF_W2.md`: READ. The orchestrator's FIXUP-3 brief for part W2, execution 1.
- `SP\John\fixup\landed3\W2_e1\fixup3_W2_rows.jsonl`: READ. Part W2's landed FIXUP-3 rows, execution 1.
- `SP\John\fixup\landed3\W2_e1\fixup3_W2_changes.json`: READ. Part W2's change record, execution 1 (author's report; a claim to test).
- `SP\John\fixup\landed3\W2_e1\fixup3_W2_field_digests.lander.json`: READ. Part W2's whole-field digest table written by the lander, execution 1; a claim to test.
- `SP\John\fixup\FIXUP3_BRIEF_W4.md`: READ. The orchestrator's FIXUP-3 brief for part W4, execution 1.
- `SP\John\fixup\landed3\W4_e1\fixup3_W4_rows.jsonl`: READ. Part W4's landed FIXUP-3 rows, execution 1.
- `SP\John\fixup\landed3\W4_e1\fixup3_W4_changes.json`: READ. Part W4's change record, execution 1 (author's report; a claim to test).
- `SP\John\fixup\landed3\W4_e1\fixup3_W4_field_digests.lander.json`: READ. Part W4's whole-field digest table written by the lander, execution 1; a claim to test.
- `SP\John\fixup\FIXUP3_BRIEF_W5.md`: READ. The orchestrator's FIXUP-3 brief for part W5, execution 1.
- `SP\John\fixup\landed3\W5_e1\fixup3_W5_rows.jsonl`: READ. Part W5's landed FIXUP-3 rows, execution 1.
- `SP\John\fixup\landed3\W5_e1\fixup3_W5_changes.json`: READ. Part W5's change record, execution 1 (author's report; a claim to test).
- `SP\John\fixup\landed3\W5_e1\fixup3_W5_field_digests.lander.json`: READ. Part W5's whole-field digest table written by the lander, execution 1; a claim to test.
- `SP\John\fixup\FIXUP3_BRIEF_W6.md`: READ. The orchestrator's FIXUP-3 brief for part W6, execution 1.
- `SP\John\fixup\landed3\W6_e1\fixup3_W6_rows.jsonl`: READ. Part W6's landed FIXUP-3 rows, execution 1.
- `SP\John\fixup\landed3\W6_e1\fixup3_W6_changes.json`: READ. Part W6's change record, execution 1 (author's report; a claim to test).
- `SP\John\fixup\landed3\W6_e1\fixup3_W6_field_digests.lander.json`: READ. Part W6's whole-field digest table written by the lander, execution 1; a claim to test.
- `SP\John\fixup\FIXUP3_BRIEF_W7.md`: READ. The orchestrator's FIXUP-3 brief for part W7, execution 1.
- `SP\John\fixup\landed3\W7_e1\fixup3_W7_rows.jsonl`: READ. Part W7's landed FIXUP-3 rows, execution 1.
- `SP\John\fixup\landed3\W7_e1\fixup3_W7_changes.json`: READ. Part W7's change record, execution 1 (author's report; a claim to test).
- `SP\John\fixup\landed3\W7_e1\fixup3_W7_field_digests.lander.json`: READ. Part W7's whole-field digest table written by the lander, execution 1; a claim to test.
- `SP\John\fixup\FIXUP3_BRIEF_W8.md`: READ. The orchestrator's FIXUP-3 brief for part W8, execution 1.
- `SP\John\fixup\landed3\W8_e1\fixup3_W8_rows.jsonl`: READ. Part W8's landed FIXUP-3 rows, execution 1.
- `SP\John\fixup\landed3\W8_e1\fixup3_W8_changes.json`: READ. Part W8's change record, execution 1 (author's report; a claim to test).
- `SP\John\fixup\landed3\W8_e1\fixup3_W8_field_digests.lander.json`: READ. Part W8's whole-field digest table written by the lander, execution 1; a claim to test.
- `SP\John\fixup\FIXUP3_BRIEF_W8_e2.md`: READ. The orchestrator's FIXUP-3 brief for part W8, execution 2.
- `SP\John\fixup\landed3\W8_e2\fixup3_W8_rows.jsonl`: READ. Part W8's landed FIXUP-3 rows, execution 2.
- `SP\John\fixup\landed3\W8_e2\fixup3_W8_changes.json`: READ. Part W8's change record, execution 2 (author's report; a claim to test).
- `SP\John\fixup\landed3\W8_e2\fixup3_W8_field_digests.lander.json`: READ. Part W8's whole-field digest table written by the lander, execution 2; a claim to test.
- `SP\campaign\eol_digest_corrections.v1.jsonl`: READ. The E-73 line-ending digest corrections.
- `SP\John\tools\TOOLKIT.md`: READ whole, first. The book facts, the hazards and the tools' contracts.
- `SP\John\book_strategy_John.md`: READ whole. The BINDING book strategy.
- `SP\John\strategy_plan_John.json`: READ. The strategy's machine plan: parents, parts, scrutiny targets, the calendar no-onset list.
- `SP\John\John_rp.txt`: READ; splice every Greek string from it. The primary witness: Robinson-Pierpont Byzantine Textform (Unlicense), one verse per line.
- `SP\John\John_sbl.txt`: READ; splice a disclosed SBLGNT reading from it, signs kept. The secondary witness: SBLGNT (CC BY 4.0) with its critical signs, one verse per line; it has no 5:4.
- `SP\John\John_web_clean.txt`: READ. The WEB text, cleaned, one verse per line.
- `SP\John\verse_inventory.json`: READ. The verse counts per chapter, WEB face.
- `SP\John\web_greek_verse_check.json`: READ. The WEB/RP/SBLGNT verse-count check per chapter.
- `SP\John\web_greek_offset_map.json`: READ. The WEB/Greek crosswalk (offset zero; SBLGNT lacks 5:4).
- `SP\John\pmarks_John.json`: READ. The RP pilcrows, the WEB paragraph starts, the SBLGNT variant sites, the RP/SBLGNT difference list and the RP PA.csv note.
- `SP\John\john_device_inventory.json`: READ. The EXTRACTED devices: formulae, onsets, signs, totals.
- `SP\John\tools\john_lib.py`: READ; you may import it (python -B with PYTHONDONTWRITEBYTECODE=1); never run its --selftest. The John library: verse order, witnesses, marks, the Greek-run pattern.
- `SP\..\greek_substrate\tools\greek_lib.py`: READ ONLY - NEVER RUN; john_lib imports it at load time. The Greek substrate library: nfc, skeleton, strip_accents, the Greek-run pattern.
- `SP\John\tools\check_tiling.py`: RUN on a private copy in OUT\work only. The tiling check.
- `SP\John\tools\run_validator_suite.py`: RUN on a private copy in OUT\work only (it writes its report beside it). The validator suite.
- `SP\John\tools\citation_sweep.py`: READ ONLY - NEVER RUN (the suite runs it). A validator suite member.
- `SP\John\tools\normalize_greek_in_json.py`: READ ONLY - NEVER RUN (the suite runs it). A validator suite member.
- `SP\John\tools\check_web_quotes.py`: READ ONLY - NEVER RUN (the suite runs it). A validator suite member.
- `SP\John\tools\check_refs_mirror.py`: READ ONLY - NEVER RUN (the suite runs it). A validator suite member.
- `SP\John\tools\check_marks.py`: READ ONLY - NEVER RUN (the suite runs it). A validator suite member.
- `SP\John\tools\check_universals.py`: RUN on a private copy in OUT\work only (it prints JSON; its selftest may write temp files under TEMP). The universals checker.
- `SP\John\tools\ngram7.py`: RUN on a private copy in OUT\work only (it writes nothing). The 7-gram check.
- `SP\John\tools\cap_sweep.py`: READ ONLY - NEVER RUN (the suite runs it). A validator suite member.
- `SP\John\tools\check_register.py`: RUN on a private copy in OUT\work only (it prints JSON; its selftest may write temp files under TEMP). The register checker as installed.
- `SP\John\tools\check_role_tokens.py`: READ ONLY - NEVER RUN (the suite runs it). A validator suite member.
- `SP\John\tools\check_placeholders.py`: READ ONLY - NEVER RUN (the suite runs it). A validator suite member.
- `SP\John\writer_lanes\_validate_writer_part_john.py`: RUN on a private copy in OUT\work only (it writes nothing). The writer-part validator: schema, tiling, seams, the §10 conventions, spliced Greek and attribution.
- `SP\campaign\grader_models.v1.json`: READ. The grader carrier: the OW-25 fallback model and its statement.
- `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md`: READ whole. The continuation contract the efficiency block names.
- `SP\..\ERROR_PATTERN_LEDGER.v1.md`: READ lines 3412-3434 only. The M8 ledger: OW-36, the owner's grant for this book.

**Read first:** `SP\John\tools\TOOLKIT.md` and `SP\John\book_strategy_John.md` whole, then the round-3 rulings file
whole, then the round-2 and round-1 rulings files (`rulings`, `corpus_wide_orders` and `gate` only; they stand). The
strategy is BINDING; you judge the rows against it. Where the toolkit and a tool's code differ, the code is the
contract.

## THE ROWS YOU READ IN FULL (55 rows; conditions 2 and 9)

The orchestrator computed these lists from the bytes (MEASURED); confirm each list yourself before you rely on it.

- **Rows FIXUP-3 changed (53 rows, 64 fields; your own diff in question 2 decides):** W2-001, W2-002, W2-003, W2-008, W2-009, W2-010, W2-012, W2-013, W2-016, W2-019, W4-001, W4-002, W4-003, W4-005, W4-007, W4-012, W4-013, W4-014, W4-015, W4-016, W4-017, W4-019, W5-010, W6-001, W6-002, W6-003, W6-005, W6-008, W6-011, W6-012, W6-013, W6-014, W6-015, W6-018, W6-020, W6-021, W6-022, W7-001, W7-002, W7-005, W7-011, W7-012, W7-013, W7-015, W7-016, W7-017, W7-022, W7-023, W8-001, W8-015, W8-016, W8-017, W8-018
- **The skeleton witness rows (condition 9; from GATE-E3's order to S4):** W6-007, W6-009, W6-013, W6-021, W7-016. Of these, W6-007, W6-009 are
  not in the changed list and are read in full for condition 9 only.

Read the rows in batches of about ten per tool call through a script of your own that prints each row's fields in a
fixed order, and save one bounded unit per batch under `work\` (the row ids read, the verdicts, the findings, the next
cursor) so a compaction cannot lose a batch.

**How the suite names rows.** The suite's triage and universals flags address a row by its index in the rows file it
was given, as a path such as `[123].device_notes`, not by `decision_id`. Map each `[N]` through row N (zero-based) of
the exact copy the suite read. A search by `decision_id` alone finds nothing in those flags and is not a check (ledger
E-83).

## Questions: answer every one, from the bytes and from your own runs

1. **TOOL-FIX RECEIPTS AND THE TF-7 SELFTEST (condition 6).** The receipts are rows 66 (TF-7, `cwo_sweep_john.py`),
   67 (the TF-7 coverage report v2), 68 (TF-8, the FIXUP-3 toolset under `SP\John\fixup\fx3\`) and 69 (the gate flip
   that let FIXUP-3 launch) of the review receipts, copied in `SP\John\review\tool_fixes\s4_receipt_extract.v1.json`.
   For each: does the receipt name the ruling that ordered it; does each tool's `after_sha256` (or `sha256`) equal the
   tool on disk and `before_sha256` its pre copy; does each evidence digest match in LF or CRLF form; does the evidence
   support the receipt's `outcome` and `tests`?
   - TF-7: run the installed sweep's selftest and report its result (condition 6), and compare it with
     `SP\John\review\tool_fixes\cwo_sweep_tf7_selftest.result.json`. Confirm from the code that the -07 arm and the
     four -08 arms (e, f, g, h) are the round-3 `corpus_wide_orders` predicates verbatim, with the field sets and
     exclusions the rulings give. Run the pre-TF-7 copy and the installed sweep on a private copy of the FIXUP-2
     applied rows and confirm the CWO-JOHN-01 to -06 and cor output is identical. PLANT on a private slice at least one
     positive for -07 and for each of the -08 arms, and one negative for each exclusion the predicate names (a tier
     word, a tag that closes the clause), and report what the installed sweep and the pre copy each return.
   - TF-8: read `fx3_licence.py` and `land_fixup3.py`; run `fixtures_fx3.py` with a new scratch directory under
     `work\` and report each fixture group's result against `fixtures_fx3.result.json`. Confirm that `field_digest(v)`
     is the sha256 of `json.dumps(v, ensure_ascii=False)` in UTF-8 and that the lander writes the whole-field digest
     table S3-11 ordered.
   - Timing: were rows 66-69 recorded before the first FIXUP-3 launch row (70)?
2. **FIXUP-3 SPANS AND THE TF-8 FIELD DIGESTS (conditions 1 and 8).** Diff a private copy of
   `SP\John\fixup\draft_rows_fixup2_applied.jsonl` against the FIXUP-3 applied rows, field by field, by `decision_id`.
   List every changed (row, field). Each must appear in the `allowed_change_map` of its part's applied execution,
   inlined in the extract's FIXUP-3 launch rows (for W8, the second execution's), and agree with the licence in
   `fx3_licence.py`; the change must lie inside the ordered exact span and do what the cited ruling or corpus-wide
   order ordered, and no more (read the part's pinned FIXUP-3 brief for the exact instruction). For every changed
   field, compute `field_digest` of the FIXUP-2 value and of the FIXUP-3 value yourself and compare both with the
   part's `fixup3_<part>_changes.json` and `fixup3_<part>_field_digests.lander.json`. Every other field of every row
   must be byte-identical, and every W1, W3 and W9 row byte-identical. No `confidence` value may be higher; spans,
   `parent_collection` and `unit_type` must be identical on every row; no frontier question may be dropped from a row,
   and no row may leave the fable_end_review list. Confirm that each part's applied landed rows file equals the applied
   rows on that part's rows (the manifest names the execution each part was applied from); that nothing of W8's first
   execution survives where it differs from the second; and, for the seven fields W8's second execution carried from
   its first, read each and say whether it is the first execution's bytes and inside the licence. Compare your list
   with each part's changes file, the completion rows' `lander_checks` and the manifest's `diff_by_part`.
3. **SUITE, VALIDATORS, TILING, NGRAM7, GREEK, MANIFEST (conditions 4, 5 and 7).** On a private copy of the applied
   rows: `run_validator_suite.py` (report `hard_status`, each member's status, `role_tokens`, the triage flags, dead
   members and `summary.worklists.refs_mirror`); split the copy into the nine part slices by `decision_id` prefix and
   run `_validate_writer_part_john.py <slice> --part Wn --book-index <your copy>` for all nine; `check_tiling.py <copy>
   --range John.1.1-John.21.25` (879/879 over 153 rows); `ngram7.py <copy> --gate 10`; and your own check that
   every maximal Greek run in the rows is byte-identical, and in the same order within each field, to the FIXUP-2
   applied rows, and that each run is a byte substring of `SP\John\John_rp.txt` or, for a disclosed SBLGNT reading, of
   `SP\John\John_sbl.txt` at the verse it cites. Compare the triage flags with
   `SP\John\fixup\fx3\triage_baseline_fixup2_applied.v1.json` (map each `[N]` as above; its keys use padded ids such as
   `W4-010` and the suite and the register use unpadded ones such as `W4-10`: normalise before you compare, and name
   any flag that rose). Confirm the manifest records one validator run for each of the nine parts, and that the
   applied-rows and source-rows digests the manifest records match the bytes (condition 7). Report every 7-gram shared
   by 7 or more rows as an early warning, classified as tool-induced boilerplate, a register defect or a needed
   disclosure.
4. **CORPUS-WIDE ORDERS (condition 3).** Run the installed sweep on a private copy of the applied rows, and write your
   own scan from each round-3 order's stated predicate (-07 and -08 e, f, g, h) and from the round-2 orders' (04, 05
   a-d, 06, cor); compare both with the coverage records in rows 67 and 84 of the extract. Every one of CWO-JOHN-01 to
   -08 must give 0 true hits and cor 0 hits in any field. Read every remaining hit by hand and give your own class
   (`not_defect` with its reason, or `defect` with the span); the records carry an orchestrator disposition for each
   (INFERRED), which you may contest. Re-judge the two kept hits whose context moved in FIXUP-3: CWO-JOHN-04
   ('following unit') on W4-012 `boundary_rationale`, and CWO-JOHN-07 on W4-013 `boundary_rationale` (the John 8:12
   RP/SBLGNT sentence).
5. **RULED FINDINGS.** For every round-3 ruling id (S3-01, S3-02, S3-03, S3-04, S3-05, S3-06, S3-07, S3-08, S3-09, S3-10, S3-11, GATE-E3), one status: `cured` (the rows, the installed tools
   or the records now show the cure), `not_cured`, `deferred_as_ruled` (S3-08 and S3-10 route to fable_end_review with
   S2-09; confirm the route is recorded) or `not_applicable`, with the evidence. For S3-06, report whether you made any
   call in the forbidden list above (S2-10 stays not_cured until a brief carrying that list has been run and its
   reviewer reports no such call). For each unresolved-uncertainty item, say in one line whether the applied rows bear
   on it. Then check that no FIXUP-3 change undid an earlier cure: for every (row, field) FIXUP-3 changed, say whether
   the round-1 and round-2 orders on that field still hold.
6. **CARRIED ITEMS.** The fix-up authors, the lander and the orchestrator reported the following. They are reports,
   not adjudicated: claims to test, not findings. For each, say what the bytes show, whether it needs a change, and the
   route (`no_change`, `fixup:W<n>`, `orchestrator_cwo`, `tool_fix`, `controlling_agent`, `fable_end_review`):
   a. ORCH-JOHN-CTLSIG-1: the orchestrator counted 65 `observed_substrate_signals` elements in 40 rows that cite
      John's own inventory `*_control` keys. S3-05 ruled such a key ALLOWED as a signal name. Find them, give your own
      count, and judge each against S3-05's definition.
   b. D-1, W8-018 `boundary_rationale`: one arm-f hit (an upper-case word) that the controller counted but left out of
      W8's row list; the orchestrator read it (INFERRED) as licensed to FIXUP-3 W8 under S3-03. Say whether the hit is
      gone, whether the change stayed inside the licence, and whether anything remains.
   c. W7: the tier split in its changed fields, and the empty tier lists the author reported for W7-002 and W7-005
      `device_notes`. Judge each tier and whether a statement or a question was lost.
   d. W4: the CWO-JOHN-07 splits into a MEASURED clause and an INFERRED clause. Judge each tier against the clause's
      own evidence.
   e. W6: the W6-012 `boundary_rationale` INFERRED reason (S3-04); the plain-English glosses that replaced upper-case
      snake keys; the shape of the baseline keys the author reported. Judge register and tier.
   f. W2: the plain-English formula name placed beside an EXTRACTED tag in W2-002 and W2-009, and one tag per claim
      clause under S3-07. Judge each tag's tier and whether any claim sentence is still untagged.
   g. W8: the tier tags newly added in W8-001 and W8-015; W8-001 `device_notes` now names three replies without a
      quantifier. Judge tier and register, and say whether any universal claim word remains.
   h. The CTL-03 maintainer notice in the manifest and row 84: confirm no `cor_` token is left in any field.
7. **FULL READS (condition 2).** Read in full every row FIXUP-3 changed. For each: every maximal Greek run (the run
   pattern in `john_lib.py`) in the fields FIXUP-3 changed is a byte substring of the RP line, or for a disclosed
   SBLGNT reading of the SBLGNT line, at the verse the row cites; every inline token (`web:`, `rp:`, `sbl:`) names a
   real verse; the §8 register holds (no homiletics, no adjudicated divided reading, no positional or cross-part
   reference, no edition mark, chapter, verse, paragraph or punctuation deciding a seam, no tool or plan vocabulary in
   reader prose); counts and universal claims carry a provenance tier, and each tier fits its clause's evidence.
8. **SKELETON WITNESS CHECKS (condition 9).** In W6-007, W6-009, W6-013, W6-021 and W7-016, find every claim about
   how RP and SBLGNT compare at the skeleton (for example that quoted runs "agree with SBLGNT at the skeleton", that
   verses "agree at the skeleton", or that a verse has "no wording difference at the skeleton"). For each claim, take
   the RP line and the SBLGNT line of each verse it names from `SP\John\John_rp.txt` and `SP\John\John_sbl.txt`, run
   `john_lib.collate_greek` on each quoted run against the SBLGNT line (and compare `skeleton()` of the two whole
   lines where the claim is about the verse), and record the claim, its tier tag, what you ran and the result. A
   claim the bytes do not support is a MEASURED misstatement: severity `major` or higher, routed to the row's part.
9. **DIGESTS (condition 7).** For every (path, sha256) pair in the extract's rows and in the FIXUP-3 manifest:
   classify match, CRLF form (E-73), superseded tool, outside_sp, or drift. Compare with the extract's
   `orchestrator_measured` block and say where you differ.
10. **READINESS (condition 10).** `fit`, or `fit_with_changes` with every change listed by row, each with its route.
   There is no third value. If a gate condition is not met, that is `fit_with_changes` with the change that would meet
   it, at severity `blocker`.

## Deliverable: `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_s4\john_fixup3_wave_review_S4.json`

```
{"attempt_id":"john_fixup3_wave_review_s4_a1","execution_id":"<the execution id named at the top of this brief>",
 "readiness":"fit|fit_with_changes",
 "changes_required":[{"id":"S4-01","rows":["..."],"what":"...","route":"fixup:W<n>|orchestrator_cwo|tool_fix|controlling_agent|fable_end_review"}],
 "rows_file_reviewed":{"path":"SP\\John\\fixup\\draft_rows_fixup3_applied.jsonl","sha256":"<digest you read>"},
 "artifacts_reviewed":[{"path":"SP\\...","artifact_sha256_at_review":"<digest>"}],
 "e19_calls":{"cursor_first_written":true,"forbidden_forms_used":[],"grep_on_directory_or_filter":false,"note":"..."},
 "conditions":[{"id":"1","text":"<verbatim>","status":"met|not_met","evidence":"...","runs":["<tool + args -> result>"]}],
 "tool_fix_receipts":[{"id":"TF-7","ruling":"...","receipt_row":66,"tools":"match|superseded|drift","evidence_digests":"match|crlf_form|drift","selftest":"...","plants":[{"planted":"...","installed":"...","pre_copy":"..."}],"installed_before_fixup":"...","verdict":"accept|defect","findings":["..."]}],
 "fixup3_spans":{"rows_changed":0,"fields_changed":0,"outside_licence":[],"beyond_order":[],"field_digests_agree":true,"untouched_fields_identical":true,"unchanged_parts_identical":true,"confidence_raised":[],"frontier_routing_kept":true,"landed_equals_applied":true,"w8_first_execution_absent":true,"w8_carried_fields":[{"row":"...","field":"...","judgement":"..."}],"agrees_with_change_records":true,"verdict":"accept|defect","findings":["..."]},
 "suite":{"hard_status":"...","members":{},"role_tokens":"...","triage_flags":0,"triage_vs_baseline":"...","dead_members":[],"part_validators":{"W1":"..."},"manifest_validator_runs":"...","tiling":"...","ngram7":"...","greek":"...","manifest_digests":"...","agrees_with_records":true,"ngram_early_warnings":[]},
 "cwo":{"CWO-JOHN-01":{"hits":0,"true_hits":0,"my_classes":[{"row":"...","field":"...","match":"...","class":"not_defect|defect","reason":"..."}]},"CWO-JOHN-02":{},"CWO-JOHN-03":{},"CWO-JOHN-04":{},"CWO-JOHN-05":{"a":0,"b":0,"c":0,"d":0,"cor_any_field":0},"CWO-JOHN-06":{},"CWO-JOHN-07":{},"CWO-JOHN-08":{"e":0,"f":0,"g":0,"h":0},"context_moved":[{"row":"...","order":"...","judgement":"..."}],"own_scan_agrees":true,"differences":[],"verdict":"accept|defect"},
 "ruled_findings":[{"id":"...","status":"cured|not_cured|deferred_as_ruled|not_applicable","evidence":"..."}],
 "unresolved_uncertainty_bearing":[{"item":"...","bears":"yes|no","note":"..."}],
 "carried_items":[{"item":"a","rows":["..."],"bytes_show":"...","change_needed":true,"route":"..."}],
 "full_reads":{"lists_agree":true,"rows":[{"row":"...","read_in_full":true,"bytes":"accept|defect","tokens":"accept|defect","register":"accept|defect","tiers":"accept|defect","findings":["..."]}]},
 "skeleton_checks":{"rows":[{"row":"...","field":"...","claim":"...","tier":"...","verses":["..."],"run":"<what you ran>","result":"supported|not_supported","note":"..."}],"all_supported":true},
 "digests":{"pairs":0,"match":0,"crlf_form":0,"superseded":0,"outside_sp":0,"drift":[],"differs_from_orchestrator":[]},
 "new_findings":[{"id":"S4-01","severity":"blocker|major|minor|note","row_or_artifact":"...","claim":"...","evidence":"...","suggested_fix":"...","route":"fixup:W<n>|orchestrator_cwo|tool_fix|controlling_agent|fable_end_review"}],
 "unresolved_uncertainty":[{"what":"...","why_it_matters":"..."}]}
```

## Budget

Do the deterministic parts (question 1's runs, 2, 3, 4, 7's byte checks, 8's collations and 9) with a few scripts of
your own in `work\`, written with the Write tool, so their output is a summary and not a dump. The full reads are about
55 rows of about 2.6 KB each: read them in batches, never the whole file at once. Keep to roughly 150 tool
calls. Report exactly what you ran and what it returned; a claimed tool run that did not happen is the worst thing you
can put in a record.

## YOUR FINAL MESSAGE (evidence-and-decision record)

Return JSON only:

```
{"attempt_id":"john_fixup3_wave_review_s4_a1","execution_id":"<the execution id named at the top of this brief>",
 "sources":["<exact paths you read>"],
 "outcome":{"changed":[{"what":"<your deliverable>","why":"..."}]},
 "verification":[{"claim":"...","how":"<tool + argument>","result":"confirmed|refuted"}],
 "unresolved_uncertainty":[{"what":"...","why_it_matters":"..."}],
 "deviations":["<any tool-internal data file you opened, any failed write, anything outside this brief>"],
 "e19_selfreport":"wrote the cursor first; ran no listing, no glob, no recursive search and none of the forbidden forms; read only the exact paths named; opened no transcript",
 "readiness":"...","new_finding_count":0,"deliverable_sha256":"<sha256 of the deliverable bytes>",
 "limit":"accountable work summary; not chain of thought and not independent proof"}
```
