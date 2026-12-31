# DT: THE MISSING STORIES, AND THE RECORD IN THE CAMPAIGN'S FORM (M8_fable, Romans close kit)

You are lane DT of the Romans close. The work is candidate-only, NON-AUTHORIZING research. This brief is
binding. Attempt `rom_decision_trail_author_a1`, execution `rom_decision_trail_author_a1#e1`. You run on claude-opus-5-5 (OW-25).

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_close\rom_close_DT

Your OUT is the only place you write. After each unit of the work below, write what is finished and the cursor (the next
unit) to `C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_close\rom_close_DT\work\progress.json` (LF). If you are continued after an interruption, open that exact path and go on
from its cursor, and say so in your final message.

## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_close\rom_close_DT` already exists, and so does its `work\` subdirectory. Write
your deliverables directly into it at the names given below. **Never run any existence check, listing, glob or recursive
search against it or any other directory.** A shell wildcard is a glob, and so is a directory scan inside a script.

**EXACT-PATH LAW:** every path you may read is named in this brief, or in a pinned manifest this brief tells you to read
paths from. Open each by that exact path. State in your final message that you ran no listing and no glob. **Never open
any session or agent transcript, `.output` file or compaction summary path, including your own, even if your context
names one; if your context is compacted, rebuild from your OUT working files only.**

## GOVERNANCE

- SP is `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable`. It is read-only for you. Write nothing under SP, not even a debug file.
- Never run git, never write a receipt, never touch any registry.
- **FORBIDDEN:** every path not named in this brief, including other models' directories, the Greek apparatus and Swete
  directories, and all final-message files. Nothing from another book passes as evidence for Romans (E-65): where
  this brief pins another book's file, it is a template of FORM only.
- **Running Python:** set `PYTHONDONTWRITEBYTECODE=1`, `PYTHONUTF8=1`, `PYTHONIOENCODING=utf-8`, and `TEMP`, `TMP`,
  `TMPDIR` to `C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_close\rom_close_DT\work\tmp` (create it first), then run `python -B`.
  Write scripts to files in OUT. Do not pass code through a shell here-document or `python -c`. Every file you write is
  UTF-8 with LF line endings (write bytes, or open with newline="\n").
- **Tiers (OW-18):** every claim names its true tier and never a stronger one: MEASURED if a script of yours produced it,
  EXTRACTED if you read it in a pinned file at a place you name, TRANSCRIBED if you copied it, REPORTED if a lane said it,
  otherwise INFERRED. No hand tallies. Every lane of this book ran on one provider's model family (claude-opus-5-5 and
  claude-fable-5-2), so agreement between lanes is one voice (OW-19).
- Record the sha256 of each pinned input as you read it. A mismatch is a hard stop: report it and stop.

## The work

**Your role.** You write the part of the record of hard decisions that is still missing, and put the whole record into the form
that every book of the campaign uses. The book is closed and no passage changes. The owner made the record mandatory on
2026-12-14: the reasons must be "real and easy to find", "not thin check the box answers". A fresh reader who wrote nothing
will grade every entry against the files. An earlier reader of this book's record found four false entries of 28, each because a
sentence named the wrong person, or gave a best case that no file holds. Write nothing that you have not opened.

**What is there.** `Rom/deliverables/disputes/disputes_data.v1.jsonl` holds 28 full entries (45 hard passages) with stories that a
fresh reader has checked and corrected, and 37 short entries. The final rows, the two reviewers' findings, the rulings and the change logs
hold the rest. The form is `STANDARD_DRAFT.v1.md`; the exact tests are in `check_minimum_trail.py` (READ it: T3 to T7 and T9).

**Step 1. The list.** By script, with its rule in the generator: every passage that the check counts as hard (confidence low or medium_low; a
reviewer or ruling spoke of moving the boundary; the boundary moved; sent up). The check found 60. Add, each with its own reason in
`listed_because`: a passage whose boundary one voice called close or both readings good; a passage with a question about its
boundary that a ruling sent to the end review; a passage whose boundary rests on a word of step 3. Report the count.

**Step 2. The stories that are missing.** 15 of the 60 have only a short entry: W1-004, W1-008, W2-003, W2-007, W3-006, W3-012, W3-013, W4-001,
W4-008, W5-002, W5-004, W5-005, W5-009, W6-004 and W6-006 (final row ids). Begin with W1-008 (2:1-2:11), whose boundary moved. Write one for each, and for
any passage that step 1 adds and no full entry covers. Form: plain words for a reader who knows no Greek and has never seen this project; what was
at stake by verse, the case for each side, who decided and on what ground, what stays open. 4 to 8 sentences if the boundary was in
question, 1 to 8 if only the wording was. No row ids, lane names or tier words in a story. Translate any Greek word you need. If no one
questioned the boundary, say so, and tell the rival that the writer weighed and why it lost. Do not make a dispute where there was none.

**Step 3. Words that the two editions parse differently.** `Rom/decision_trail/parse_pairs_input.v1.json` lists 24, by script. For each, judge
`boundary_rests_on_it`: `YES: why` or `NO: why`, from the row that holds it and the row on its other side (open both; nine
stand in a first or last verse). The reason names the sign on which the boundary does rest. Keep every field of the pair.

**Step 4. The files.** One generator, data in, files out, no clock and no network:
- `disputes_authored.v1.json`: what you wrote by hand (stories, judgements of step 3, any ground you had to state), each with the files and places it rests on.
- `gen_disputes_rom.py`: reads the installed files by the paths they have under `SP\Rom` and the authored file beside it, writes the two files below; `--check` compares. It takes `--sp` and `--out`.
- `disputes.json`: `"schema": "m8_disputes.v1"`, `"book": "Rom"`, `"chunking_version": 1`, `rows_sha256`, `records` (the digests it read), `still_open` (the open questions in plain words), `entries` in the form of the standard, in the order of the letter.
- `greek_disagreements.v1.json`: `schema`, `book`, `rows_sha256`, `pairs`, `left_out` and a sentence on what was not compared.

**Rules for the entries.** One entry for each hard passage, with its `spans`. Where one story covers several passages, each entry
carries it, and its `ruling.reason` says what was decided for that passage: the check refuses a reason that two entries share. `positions`: at least two
voices, each with its model as ordered (writers and lens L1 claude-opus-5-5, lens L2 and the rulings claude-fable-5-2; say
"as ordered"). Where no reviewer questioned the boundary, the second position is the reviewer who read the row and raised nothing on
it: say exactly that. `evidence` is a path under `sp_durable` that holds the statement. `escalation`: who sent what up, or why it was not
sent. `would_change_it`: what the deciders said, or "UNAVAILABLE". Never write a likely reason where the files are silent. Where a
decision stood without a ruling on the boundary, `ruling.by` is the voice that did decide (the writer, kept by the part ruling), in those words.
`story_by` and `story_date` say who wrote it: the earlier lane for the checked stories, you for yours, 2026-12-14. Nothing may point into a temporary folder.

**Test before you report.** By your own script: every rule of T3 to T7 and T9 that can be tested on a copy; every span, verse and quotation
against the witness files; every `who` and `view` of your 15 against the file named. Plant five faults in a copy and show that your test
catches them. Re-read each of your stories against its sources once more at the end, sentence by sentence, and say in
`build_notes.json` what you corrected then.

**Deliverables, in OUT:** the four files above, `test_disputes_rom.py`, and `build_notes.json` (`attempt_id`, `execution_id`, `model`, `inputs_verified`,
`counts`, `stories_written` with the files each rests on, `corrected_on_rereading`, `tests_run`, `limits`).

Your `verdict` is `delivered` or `delivered_with_gaps`.

## PINNED INPUTS

| input | sha256 |
|---|---|
| `SP\Rom\deliverables\disputes\disputes_data.v1.jsonl` | `6bdb33c0be517377af905d0496692b7385799cde4861fbffb4a7b9c048bcfad0` |
| `SP\Rom\deliverables\disputes\ROMANS_DISPUTES.v1.md` | `9fe3ead72ed9a1d1a6a1c3c7284902881ae03ed1d3fabe89ba85efd3f501b138` |
| `SP\Rom\close\landed\DRC_e1\disputes_reading.v1.json` | `d99593fd14814ce837e0ba7d2d6b31013ca6df5a728c30320dadd28e8c5aa826` |
| `SP\Rom\decision_trail\parse_pairs_input.v1.json` | `030c3e18a9b4aad95771d49aae887d34eac2d9535464ab2a258550f7b7361f0c` |
| `SP\Rom\decision_trail\gen_parse_pairs_rom.py` | `3b6e76779d5af64b2c20441f659d0699eb7bf32944b7499f3013e76c0d950730` |
| `SP\campaign\decision_index\STANDARD_DRAFT.v1.md` | `e2e82119cd44542d480b01268a947506ee01566b4a9ddbe0ed47d2aee97545a4` |
| `SP\campaign\decision_index\check_minimum_trail.py` | `3c9a4e797140bc0934a13f99a56950f26b964267149b4e57b551448b6e68ca0c` |
| `SP\Rom\fable_end_review\routed_items.v3.jsonl` | `4894662c10bc6cc0127eb387155fd7c4647279ff0f3ce82ee5d0cd9df0fd73db` |
| `SP\Rom\review\boundary_trail_index.v1.json` | `bfcdaa78ab421ae0ecfaf6fe1cb06373dd632a1b6edfa0032ffe181d5902ffb6` |
| `SP\Rom\rows_v1_final.jsonl` | `e575a241384aa43929b02bc1a2b6e8d8d530e679f5f046bf562cf697c45fce07` |
| `SP\Rom\close\row_id_crosswalk.v1.json` | `4893cc212190f89d910a383a843949116cb9fe2108c52846e8a3e0287bfabe8b` |
| `SP\Rom\review\reviewed_book_composition.v1.json` | `d956a203952e7db725b87cac203ed66cfa973fbc267e9368d306756cc1b3b4e9` |
| `SP\Rom\book_strategy_Rom.md` | `abd1e8f4d10ae0c2a83b20f390ced7e290a97316e869dc959cd91d5b423baba4` |
| `SP\Rom\strategy_plan_Rom.json` | `0b0a9b6c25a4b0d8f0e4861e9af90e564c29167ce30dba7737a14a1bd39f372f` |
| `SP\Rom\Rom_rp.txt` | `4013bb8f1b08fe296c60d8d7ef19bc2d7404231bb78e72c505f321dd5f48e203` |
| `SP\Rom\Rom_sbl.txt` | `9c179cfd84670f12f1067da89a22404816e9651997039f9bfa4f34425bc316e6` |
| `SP\Rom\Rom_web_clean.txt` | `addf345a043ff73612494f85924ab8f74c572295f76f62aa84c923f9e20b2b50` |
| `SP\..\lexical_substrate\derived\Rom\review_products\rom_parsing.v1.jsonl` | `f2319b23dd72fadc15af492c38021f7ed9ec169532072cb2a91e0980af5464a6` |
| `SP\Rom\writer\W1_rows.jsonl` | `35dd84fd1238c6f9c71e7cd9d0c5c414a3d204be8e0215e144b4dab25f023f5f` |
| `SP\Rom\review\landed\lens_L1_W1.json` | `c5a81613f69f238e4d447fa229eec32af24f30808259d69c320d6923492f7151` |
| `SP\Rom\review\landed\lens_L2_W1.json` | `d5e50debe8d9062483cddff428ea7f37a6ee293466b8d8f4806fb72e6336ba41` |
| `SP\Rom\review\landed\ruling_PB_W1.json` | `0309d3cc624e3549d166a6347226b6a56e88ed6b5132717d144af2d0676889ad` |
| `SP\Rom\writer\W2_rows.jsonl` | `4ef3c55caf79a707981ec7540e4917773c7cdbfa69dfc4da9e83fbbe7b200d5c` |
| `SP\Rom\review\landed\lens_L1_W2.json` | `f1805207f6bb5ce994c5163bb223839f5de3a856013e5e9d165e6bf762df0d8d` |
| `SP\Rom\review\landed\lens_L2_W2.json` | `8d77407f79ddbacf8bd0bdafa83e909e6a9b1b6477b929889bfdfa7ef04f7c32` |
| `SP\Rom\review\landed\ruling_PB_W2.json` | `5f8b3277e4d9e32df7a25cd55c3944d27540f058e02dc57646c9902c5f1dd872` |
| `SP\Rom\writer\W3_rows.jsonl` | `9d05290fcd6032eeb0add8978e37e1172965ea83549c2103f66d7e23d988d92f` |
| `SP\Rom\review\landed\lens_L1_W3.json` | `c731c28882964ead638624bbb062bc868c6296e740654d472dd8d5773e37b424` |
| `SP\Rom\review\landed\lens_L2_W3.json` | `cb6a7e893b1f0838f825467267c63e31cf0efac5cbafab8132585e6457bf6ade` |
| `SP\Rom\review\landed\ruling_PB_W3.json` | `ae39c6cd2795e3dc603dc4e78d372e389034a2d37e882c0f320186bf2fe9cbc6` |
| `SP\Rom\writer\W4_rows.jsonl` | `3f8a602b2238d64a9726d0c7d1aa4ecad827644a343e97d97c73b567b009a2fb` |
| `SP\Rom\review\landed\lens_L1_W4.json` | `08aa7afc9298e9164073f03660e6bae0f6a266f5f772283f21705170f8e38c77` |
| `SP\Rom\review\landed\lens_L2_W4.json` | `ee702c4e146015a0afd901270fbf7b1840957ddeb2c3076663f7378b88c59e9f` |
| `SP\Rom\review\landed\ruling_PB_W4.json` | `13eacbdd8dc3ff4e6ed4ac32e1e37428b5ed95546371962e898c2e22a48f7250` |
| `SP\Rom\writer\W5_rows.jsonl` | `feb7693ba8f293c40557ec23d5ccf800b8d2a9fdbc14229541ed09ba208bbb0a` |
| `SP\Rom\review\landed\lens_L1_W5.json` | `3793bfd8f055a525081f419f4b5321c5008bc40020d3f47db8eebde8772ff517` |
| `SP\Rom\review\landed\lens_L2_W5.json` | `481e94de8f8234e48acfdc6e2c9ab99a2acb0caef81d9b140209a1871c93b43c` |
| `SP\Rom\review\landed\ruling_PB_W5.json` | `3fe8f4dc20aca676910705a294abd944e4d0c782807af8de999b6f8fc6f3a72c` |
| `SP\Rom\writer\W6_rows.jsonl` | `401912f5f78ecd9e4710dfa5e3fe7885a41a7acb200f13cdad488f26e74536d9` |
| `SP\Rom\review\landed\lens_L1_W6.json` | `28c070df9d42d01b144a56000216995ba07de02e9ac4247ea9765ca93308b3a9` |
| `SP\Rom\review\landed\lens_L2_W6.json` | `3565de49cd9d7aa629c106afa026326772177b0f086417ed44f7fe5128b2e2c6` |
| `SP\Rom\review\landed\ruling_PB_W6.json` | `eda5232b59d0d9a72d779f7ed149789090246cb86c633071a30c17bd0cc99d24` |
| `SP\Rom\writer\W7_rows.jsonl` | `cce5ce5150bb7699e98664b3a299e11e7f797dd1bba0107324b34f77c6c5ef22` |
| `SP\Rom\review\landed\lens_L1_W7.json` | `26352ea9ec19cc2ccd0d3cfd916aa51f3a79e85c552bce3ce57118c139f0b40d` |
| `SP\Rom\review\landed\lens_L2_W7.json` | `caee13e93fa9e4094ef9bd2f8df4ea2a58811947512fae671721e7179eafe53d` |
| `SP\Rom\review\landed\ruling_PB_W7.json` | `6e9ff0230caf7025c0db61d440595da4ff77c1ce4010f94d1fc1b314d224af5d` |
| `SP\Rom\writer\W8_rows.jsonl` | `adaf6773babdccc1c4b82bb4fd5df4c470adb4ce73549317e97642b5a539dfb3` |
| `SP\Rom\review\landed\lens_L1_W8.json` | `c3bc27dbb462b28f658325bacd810257afec4c3646af4beabfd207814cc11e10` |
| `SP\Rom\review\landed\lens_L2_W8.json` | `6f60890e99e18addf681484e2e00dfe219f58521a1f4f5451a615228935a29f6` |
| `SP\Rom\review\landed\ruling_PB_W8.json` | `e8380c0a9e32bf9bad3c980cf8d212791f9a6b44dec672ce014d8142501fe376` |
| `SP\Rom\writer\W9_rows.jsonl` | `cdd2d496c32e1530bfeafb5a8d02b7be31ca83685020060c7022cd8686c9b4ef` |
| `SP\Rom\review\landed\lens_L1_W9.json` | `5035fa1ddbe3a9cc6d96ef648515fcfd32687564d6e37341ecd8c8fbed1e7cb5` |
| `SP\Rom\review\landed\lens_L2_W9.json` | `127b726fa6099b0715fa3d0942cb8a80259148de884af592e02f66d2a7f7217e` |
| `SP\Rom\review\landed\ruling_PB_W9.json` | `ff7d571de7ba5aa0551f6004c8304b2821aa6d62228fc8dc53f336394b600cd2` |
| `SP\Rom\review\landed\ruling_PB2_W1.json` | `37f0611fa139da89ecbea8586f302dff2ceaa8a5da69dd7ea7dc4617a0fac003` |
| `SP\Rom\review\landed\fixup_W1_changes.json` | `fd43b5669e47368b57040ffa5cfb13a4589557998d127609dc0ea9636ac3dce3` |
| `SP\Rom\review\landed\ruling_PB2_W3.json` | `c9367d29c2dcf120225dd8fe57ed089080f8109aceb80fac9656015913d526b7` |
| `SP\Rom\review\landed\fixup_W3_changes.json` | `9b897447db260af73d6160e6e5327d5c521907720b523a6fc062584798eed744` |
| `SP\Rom\review\landed\ruling_PB2_W9.json` | `fbdce521335e70cf7469a204c90abb57e5dac54e9ff993cc758611212719c498` |
| `SP\Rom\review\landed\fixup_W9_changes.json` | `a476b35f10ec32ba08ede12c651578f51f2f14fa664fa5db02f7d9ab2b629687` |
| `SP\Rom\review\landed\ruling_TB_BOOK.json` | `f204142fba4e8d6fa5291af4c15b1725e16431b7154a694c61fada679724e979` |
| `SP\Rom\review\landed\ruling_TB_BOOK_N3_amendment.json` | `2622a16f75b135355c61f9b48d216fabf638bcf0206bebbab43f9626f0396fe4` |
| `SP\Rom\review\landed\ruling_TB_BOOK_NG2_amendment.json` | `f9819acbdedfcadfd730bdaade2ea0d3ca7841a2c3a2a9595d689e4c48588351` |
| `SP\Rom\review\landed\ruling_BB_BOOK.json` | `11da512765594b4c5b582ae3571cb206637aa6885bcd953a49b938636ff5bd75` |
| `SP\Rom\review\landed\ruling_BB_BOOK_BQ6_amendment.json` | `116294aa9a6583eced41ef34d5fa712c5ddb26439dc32469219b8c3c15d63651` |

How you may use each input:

- `SP\Rom\deliverables\disputes\disputes_data.v1.jsonl`: read through your own scripts. The checked record: 28 full entries and 37 short ones.
- `SP\Rom\deliverables\disputes\ROMANS_DISPUTES.v1.md`: read the entries you need. The same record as it reads.
- `SP\Rom\close\landed\DRC_e1\disputes_reading.v1.json`: read through your own scripts. What the fresh reader found false or thin.
- `SP\Rom\decision_trail\parse_pairs_input.v1.json`: read whole. The 24 words of step 3.
- `SP\Rom\decision_trail\gen_parse_pairs_rom.py`: read. How they were found.
- `SP\campaign\decision_index\STANDARD_DRAFT.v1.md`: read whole. The form every book uses.
- `SP\campaign\decision_index\check_minimum_trail.py`: read. The exact tests.
- `SP\Rom\fable_end_review\routed_items.v3.jsonl`: read through your own scripts. The open items as they stand.
- `SP\Rom\review\boundary_trail_index.v1.json`: read through your own scripts. Every seam with its findings and rulings: the list you must cover.
- `SP\Rom\rows_v1_final.jsonl`: read through your own scripts. The final rows.
- `SP\Rom\close\row_id_crosswalk.v1.json`: read through your own scripts. Which row id became which.
- `SP\Rom\review\reviewed_book_composition.v1.json`: read through your own scripts. Where the reviewed parts stand.
- `SP\Rom\book_strategy_Rom.md`: read in ranges. The strategy: its disputed places and dispositions.
- `SP\Rom\strategy_plan_Rom.json`: read through your own scripts. The plan's seams and targets.
- `SP\Rom\Rom_rp.txt`: read through your own scripts. The RP witness.
- `SP\Rom\Rom_sbl.txt`: read through your own scripts. The SBLGNT witness.
- `SP\Rom\Rom_web_clean.txt`: read through your own scripts. The English witness.
- `SP\..\lexical_substrate\derived\Rom\review_products\rom_parsing.v1.jsonl`: read through your own scripts; quote single parse codes only. The staged parsings of both editions.
- `SP\Rom\writer\W1_rows.jsonl`: read through your own scripts. The writer's rows of W1.
- `SP\Rom\review\landed\lens_L1_W1.json`: read through your own scripts. Lens L1 on W1.
- `SP\Rom\review\landed\lens_L2_W1.json`: read through your own scripts. Lens L2 on W1.
- `SP\Rom\review\landed\ruling_PB_W1.json`: read through your own scripts. The first ruling on W1.
- `SP\Rom\writer\W2_rows.jsonl`: read through your own scripts. The writer's rows of W2.
- `SP\Rom\review\landed\lens_L1_W2.json`: read through your own scripts. Lens L1 on W2.
- `SP\Rom\review\landed\lens_L2_W2.json`: read through your own scripts. Lens L2 on W2.
- `SP\Rom\review\landed\ruling_PB_W2.json`: read through your own scripts. The first ruling on W2.
- `SP\Rom\writer\W3_rows.jsonl`: read through your own scripts. The writer's rows of W3.
- `SP\Rom\review\landed\lens_L1_W3.json`: read through your own scripts. Lens L1 on W3.
- `SP\Rom\review\landed\lens_L2_W3.json`: read through your own scripts. Lens L2 on W3.
- `SP\Rom\review\landed\ruling_PB_W3.json`: read through your own scripts. The first ruling on W3.
- `SP\Rom\writer\W4_rows.jsonl`: read through your own scripts. The writer's rows of W4.
- `SP\Rom\review\landed\lens_L1_W4.json`: read through your own scripts. Lens L1 on W4.
- `SP\Rom\review\landed\lens_L2_W4.json`: read through your own scripts. Lens L2 on W4.
- `SP\Rom\review\landed\ruling_PB_W4.json`: read through your own scripts. The first ruling on W4.
- `SP\Rom\writer\W5_rows.jsonl`: read through your own scripts. The writer's rows of W5.
- `SP\Rom\review\landed\lens_L1_W5.json`: read through your own scripts. Lens L1 on W5.
- `SP\Rom\review\landed\lens_L2_W5.json`: read through your own scripts. Lens L2 on W5.
- `SP\Rom\review\landed\ruling_PB_W5.json`: read through your own scripts. The first ruling on W5.
- `SP\Rom\writer\W6_rows.jsonl`: read through your own scripts. The writer's rows of W6.
- `SP\Rom\review\landed\lens_L1_W6.json`: read through your own scripts. Lens L1 on W6.
- `SP\Rom\review\landed\lens_L2_W6.json`: read through your own scripts. Lens L2 on W6.
- `SP\Rom\review\landed\ruling_PB_W6.json`: read through your own scripts. The first ruling on W6.
- `SP\Rom\writer\W7_rows.jsonl`: read through your own scripts. The writer's rows of W7.
- `SP\Rom\review\landed\lens_L1_W7.json`: read through your own scripts. Lens L1 on W7.
- `SP\Rom\review\landed\lens_L2_W7.json`: read through your own scripts. Lens L2 on W7.
- `SP\Rom\review\landed\ruling_PB_W7.json`: read through your own scripts. The first ruling on W7.
- `SP\Rom\writer\W8_rows.jsonl`: read through your own scripts. The writer's rows of W8.
- `SP\Rom\review\landed\lens_L1_W8.json`: read through your own scripts. Lens L1 on W8.
- `SP\Rom\review\landed\lens_L2_W8.json`: read through your own scripts. Lens L2 on W8.
- `SP\Rom\review\landed\ruling_PB_W8.json`: read through your own scripts. The first ruling on W8.
- `SP\Rom\writer\W9_rows.jsonl`: read through your own scripts. The writer's rows of W9.
- `SP\Rom\review\landed\lens_L1_W9.json`: read through your own scripts. Lens L1 on W9.
- `SP\Rom\review\landed\lens_L2_W9.json`: read through your own scripts. Lens L2 on W9.
- `SP\Rom\review\landed\ruling_PB_W9.json`: read through your own scripts. The first ruling on W9.
- `SP\Rom\review\landed\ruling_PB2_W1.json`: read through your own scripts. The second ruling on W1.
- `SP\Rom\review\landed\fixup_W1_changes.json`: read through your own scripts. The fix-up's change record.
- `SP\Rom\review\landed\ruling_PB2_W3.json`: read through your own scripts. The second ruling on W3.
- `SP\Rom\review\landed\fixup_W3_changes.json`: read through your own scripts. The fix-up's change record.
- `SP\Rom\review\landed\ruling_PB2_W9.json`: read through your own scripts. The second ruling on W9.
- `SP\Rom\review\landed\fixup_W9_changes.json`: read through your own scripts. The fix-up's change record.
- `SP\Rom\review\landed\ruling_TB_BOOK.json`: read through your own scripts. The class ruling.
- `SP\Rom\review\landed\ruling_TB_BOOK_N3_amendment.json`: read through your own scripts. Its first amendment.
- `SP\Rom\review\landed\ruling_TB_BOOK_NG2_amendment.json`: read through your own scripts. Its second amendment.
- `SP\Rom\review\landed\ruling_BB_BOOK.json`: read through your own scripts. The whole-book ruling.
- `SP\Rom\review\landed\ruling_BB_BOOK_BQ6_amendment.json`: read through your own scripts. Its amendment.

## Budget

About 90 tool calls; stop and report at 130. Keep printed output small: count and summarise, never print a file whole.

## YOUR FINAL MESSAGE

Write the result to `C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_close\rom_close_DT\DT_result.json`, then return the same JSON as your final message: one object with exactly
these keys: `attempt_id`, `execution_id`, `verdict`, `deliverables`, `verification`, `unresolved_uncertainty`. `verdict` is one of `delivered` or `delivered_with_gaps`, unless your task names another set. `deliverables` lists every file with name, sha256 and bytes. `verification` lists each claim with
how it was checked and the result. Add `e19_selfreport` as a note inside `verification`. This is an accountable work
summary, not chain of thought and not independent proof.
