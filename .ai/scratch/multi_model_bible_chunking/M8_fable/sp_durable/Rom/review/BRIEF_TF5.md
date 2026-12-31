# TF5: THE ONE BLIND CONFIRM OF A LATE FACTUAL CORRECTION (M8_fable, Romans close kit)

You are lane TF5 of the Romans close. The work is candidate-only, NON-AUTHORIZING research. This brief is
binding. Attempt `rom_ot_source_fix_confirm_tf5_a1`, execution `rom_ot_source_fix_confirm_tf5_a1#e1`. You run on claude-opus-5-5 (OW-25).

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_close\rom_close_TF5

Your OUT is the only place you write. After each unit of the work below, write what is finished and the cursor (the next
unit) to `C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_close\rom_close_TF5\work\progress.json` (LF). If you are continued after an interruption, open that exact path and go on
from its cursor, and say so in your final message.

## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_close\rom_close_TF5` already exists, and so does its `work\` subdirectory. Write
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
  `TMPDIR` to `C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_close\rom_close_TF5\work\tmp` (create it first), then run `python -B`.
  Write scripts to files in OUT. Do not pass code through a shell here-document or `python -c`. Every file you write is
  UTF-8 with LF line endings (write bytes, or open with newline="\n").
- **Tiers (OW-18):** every claim names its true tier and never a stronger one: MEASURED if a script of yours produced it,
  EXTRACTED if you read it in a pinned file at a place you name, TRANSCRIBED if you copied it, REPORTED if a lane said it,
  otherwise INFERRED. No hand tallies. Every lane of this book ran on one provider's model family (claude-opus-5-5 and
  claude-fable-5-2), so agreement between lanes is one voice (OW-19).
- Record the sha256 of each pinned input as you read it. A mismatch is a hard stop: report it and stop.

## The work

**Your role.** You are the ONE blind confirm lane for a late factual correction (OW-40). You wrote none of the rows and none
of the correction. Try to refute it from the bytes.

**What is corrected.** The rows quote Scripture many times, and in 28 places a row says that the Old Testament text behind a
quotation or image is not staged. Hebrew texts are staged in this campaign for other books, so the bare statement is false
wherever the quoted source is one of them. The orchestrator changed each such sentence to say that the text is not staged
**for this book**, and changed nothing else. `Rom/review/byte_fix/OT_SOURCE_fix.json` is the record: the ground, the measured
inventory, and for each part the file before, the file after and every old and new sentence. It is a candidate: the book is
unchanged until you answer.

**Check, in this order.** Write what is finished to `work\progress.json` after each one.
1. **Only the recorded sentences changed.** By your own script, for W1 to W8: the after file differs from the before file only
   in the recorded sentences; each old sentence stood exactly once in its field; every other row, key, key order and byte is
   the same. The record's digests are right, and the nine parts of `reviewed_book_composition.v1.json` are its before files.
2. **Each new sentence is TRUE.** "Staged for this book" means: named in the input tables of the writer briefs, or staged under
   the Romans directory or the lexical receipt for Romans. Read the nine writer briefs' input tables, `rom_stage_report.json`,
   `TOOLKIT.md` lines 60 to 80 and the two staging receipts. Is any Old Testament text, Hebrew or Greek, staged for this book? If one is, the new sentences are false and
   the verdict is REFUTED.
3. **The old sentences were worth changing.** For at least six of the changed rows, name the source that the row or the verse
   itself points to, find its wording in a pinned Hebrew file, and say what you found. Say how many you could not settle.
   This shows whether the ground is true; it adds nothing to the rows.
4. **Each new sentence reads right in its place.** Read the whole field of all 25 rows. Is any sentence broken, or at odds
   with another sentence of the same row?
5. **Does the same false statement stand anywhere else?** Search EVERY field of all 86 rows, with your own patterns and not
   the record's, for any statement in any wording that a text, a tool, a layer or a source is missing, not staged, not held or
   not checkable. List each one, say whether it is true now, and on what evidence. Include the sentences that no reception
   source is staged and those on the writers' morphology layer.
6. **Nothing else moved.** On your own copies run the part validator (`--part <P> --attempt rom_writer_<P>_a1`) on each after
   file; join the nine parts in part order, compare with `joined_sha256_after`, and run `check_tiling.py` with
   `--range Rom.1.1-Rom.16.24` and `run_validator_suite.py`.

A wording preference is not a defect: list it under `for_the_end_review`.

**Deliverable, in OUT:** `confirm_tf5.json`: `attempt_id`, `execution_id`, `model`, `inputs_verified`; `parts` (one entry for
each of W1 to W8: verdict, digests, `only_recorded_changes`, validator result); `changes` (28 entries: `row_id`, `field`,
`exact`, `true`, `reads_right`, `evidence`); `sources_found` (check 3); `other_missing_source_statements` (check 5: `row_id`,
`field`, `text`, `true_now`, `evidence`); `whole_book` (`sha256`, `tiling`, `suite`); `defects`, each with `id`, `row_id`, `what`,
`evidence`, `severity` (blocking or minor) and `exact_correction`, or `[]`; `for_the_end_review`; `what_i_did_not_check`.

Your `verdict` is `CONFIRMED` or `REFUTED`.

## PINNED INPUTS

| input | sha256 |
|---|---|
| `SP\Rom\review\byte_fix\OT_SOURCE_fix.json` | `233a3d99df30230d10e405b16b301aa890938f77c6ebf2d36937c00dbdd6d4df` |
| `SP\Rom\review\reviewed_book_composition.v1.json` | `8e735cd0e34a435b7563b576b801ae2128dcdc457bc3ef955cc1d8ee1fdac12f` |
| `SP\Rom\rows_v1_final.jsonl` | `07660ca836d6f7f5ea463a5720445a74b813d3ab4504331c70f015aeb1a12ba6` |
| `SP\Rom\review\byte_fix\W1_rows_fixed.jsonl` | `fbfeeb9cad9cfedcc60409fe870bd6036b67a390a34d3343b9e1a633cf519b58` |
| `SP\Rom\review\byte_fix\W1_rows_fixed.v2.jsonl` | `d53ec67a1c01f48018daa9fca1014158134bc4ef11830c83c6781076913222cd` |
| `SP\Rom\writer_lanes\BRIEF_W1.md` | `0d61ce9dc4a4ba8c2072de382866877ce8fc8278130aacbbae2619c813fb43e9` |
| `SP\Rom\review\byte_fix\W2_rows_fixed.jsonl` | `a909a81b04f7952703d22a3c4a316451c1210ad46e2496222004e6026984a0d2` |
| `SP\Rom\review\byte_fix\W2_rows_fixed.v2.jsonl` | `7f9edfda9cb4afde145262729d2aafd754c998d0cca9b1652c72a1b97c14f4c5` |
| `SP\Rom\writer_lanes\BRIEF_W2.md` | `573c25f5080bf01a781b4b8013d6b9e7ecb79b6e1ac348c1ed8149896dac8fba` |
| `SP\Rom\review\byte_fix\W3_rows_fixed.jsonl` | `2acec0ee7f045fb67f32042b1ec69eb213fe1b52a04f196b65248bea0772366d` |
| `SP\Rom\review\byte_fix\W3_rows_fixed.v2.jsonl` | `c0943e6e82badb88dad81bd599f2b86f0876ff46a8c16c9f611fefa12101a60b` |
| `SP\Rom\writer_lanes\BRIEF_W3.md` | `2fd0650607c31b92a0d2f459750d9f8ae6693c7f41a0821f360e15241fe5ff93` |
| `SP\Rom\review\byte_fix\W4_rows_fixed.v2.jsonl` | `dae80a91f21f2a5aaa31b3148c277517179cb5d20e5118333b3231762515b501` |
| `SP\Rom\review\byte_fix\W4_rows_fixed.v3.jsonl` | `1a17fd6745ab5d3656e4db428b1fe7875804712b9ae50580a727d3034d4dfb9c` |
| `SP\Rom\writer_lanes\BRIEF_W4.md` | `0ab67e2148e14aa6165abb8f0c465a89eea917088fbb3dd540c514d3aa5c2b96` |
| `SP\Rom\review\accepted\W5_rows.jsonl` | `75c63ced4454681c7a16181752b68022b55aaf47ace6c9ddc95910a534e26d56` |
| `SP\Rom\review\byte_fix\W5_rows_fixed.jsonl` | `fac1d6f52d3ac8602a9bf16dd1f5bf782d46d347598b30f78e19288ec763047c` |
| `SP\Rom\writer_lanes\BRIEF_W5.md` | `16a5887ec32dc2bfad7b39793998246e84fa3b5420a35426f401b1fb912e1d9e` |
| `SP\Rom\review\accepted\W6_rows.jsonl` | `efecb7ee7fb692dbe25c55195500df8554df878c4e53581737b966adf5eada96` |
| `SP\Rom\review\byte_fix\W6_rows_fixed.jsonl` | `dd80fa9b12f2124107fbb88e0ba2982ae4f6bb116add32b347cf990ded1dec8b` |
| `SP\Rom\writer_lanes\BRIEF_W6.md` | `73b5a685a5c2605314175f89ebf0e792725ddea41a59b6c9b79b3df371c27c23` |
| `SP\Rom\review\byte_fix\W7_rows_fixed.jsonl` | `e178e4793c277e1aefc9500eae1e8ccf6e3bd5e8f06ad0484ad595c9cdf119d4` |
| `SP\Rom\review\byte_fix\W7_rows_fixed.v2.jsonl` | `13a768ffd419464620fe42312d80297848ee42d58926e9fa9bbdfc7f212f87ce` |
| `SP\Rom\writer_lanes\BRIEF_W7.md` | `d60f18f779c009574dc4c10532f6b36774d8cb190b6c6b6bc054f35b16f351c9` |
| `SP\Rom\review\byte_fix\W8_rows_fixed.jsonl` | `8476a3ff839ca8f65baf58468ee181cd67606208cc7e395c3b4d36a9333b5567` |
| `SP\Rom\review\byte_fix\W8_rows_fixed.v2.jsonl` | `7262db96bf7fb07455873f63e1f167a15c0b466a5797c1e02b95554cff571ec6` |
| `SP\Rom\writer_lanes\BRIEF_W8.md` | `7c634c4573e0cec0c4552341e9f2d295392a69c18534442a839b808a5afc00a7` |
| `SP\Rom\review\accepted\W9_rows.jsonl` | `b5caab052e706f38abbe29ea172d784a350e247adbf83cd61a703750211e138d` |
| `SP\Rom\writer_lanes\BRIEF_W9.md` | `ded77b4e84059133aa383b17b0fdab3f33dddb9c55f48ccfc2c3edd6d351f1f4` |
| `SP\Rom\rom_stage_report.json` | `2295936cabbbc1226214d6cea26c8b7fc1a670cbd0b2dd09569355325782468a` |
| `SP\Rom\tools\TOOLKIT.md` | `644367e721c1d0392f359df803d17e091101d747a0673ef28408b989ec181deb` |
| `SP\..\greek_substrate\STAGING_RECEIPT.v1.json` | `a086b7c30ffd0871095bdaf85adbe792c56f98ecee5743c5914d6743a1d041e9` |
| `SP\..\lexical_substrate\STAGING_RECEIPT.v1.json` | `4f7d3f8508dfdf40c482d98846605fac93f8efb9dc82dfcb11b36f4b55b4630c` |
| `SP\Rom\Rom_rp.txt` | `4013bb8f1b08fe296c60d8d7ef19bc2d7404231bb78e72c505f321dd5f48e203` |
| `SP\Rom\Rom_sbl.txt` | `9c179cfd84670f12f1067da89a22404816e9651997039f9bfa4f34425bc316e6` |
| `SP\Rom\Rom_web_clean.txt` | `addf345a043ff73612494f85924ab8f74c572295f76f62aa84c923f9e20b2b50` |
| `SP\Rom\writer_lanes\_validate_writer_part_rom.py` | `7a2c3e8c316b5e6baa7a9640b16e7c92d81619cd795a286592418e159404af4e` |
| `SP\Rom\tools\check_tiling.py` | `074e56dedc12711410124f1e07ba71826ff97ceebbc8c3aa361d19048ff52acd` |
| `SP\Rom\tools\run_validator_suite.py` | `9c3f207fdda486a937953bbc3a5494ed3169b3327d6c01e0f6367d049ad6ad9e` |
| `SP\Dan\Dan_oshb.txt` | `8424e3630879c53a44530dee0b87e6c1a64f020619a3c3c0ac758a387a33b3a0` |
| `SP\Eccl\Eccl_oshb.txt` | `969c4cda4b996f851d7f76d09889ee7c58f9f127abf017978ccfc0207bafbd32` |
| `SP\Ezek\Ezek_oshb.txt` | `337c779b75cad384f1f9c8d37e3f81999b021639cd3afa1a26519ae7438c329e` |
| `SP\Isa\Isa_oshb.txt` | `32732b63077bc9d1db148a050d09e72cbb0af217d9a053dd28dd62aea5ad4e5b` |
| `SP\Jer\Jer_oshb.txt` | `54921c12883c6584b86c8f4b3251c081ba417f2a9ef8661f29e52c839364c197` |
| `SP\Job\audit_tools\Job_oshb.txt` | `30c0511c907729694a061222780f64cf07c0f6a5f61d688d94224d2b84d27e70` |
| `SP\Lam\Lam_oshb.txt` | `ae2e56c4973611c807a8c234e1f88c0d60a9a2c31baa07441aa34aab0c9de1c0` |
| `SP\Prov\Prov_oshb.txt` | `229de2b2d9c2dadf4f8a6d2b602edbb2476def7596d719ecb2d08d9e00d796e7` |
| `SP\Ps\audit_tools\Ps_oshb.txt` | `82c2182596a70399f41709e23216585836e85f6d35cc5a45494302f7016c2935` |
| `SP\Song\Song_oshb.txt` | `9fa2f64bd55cd980f3f75bbb8edb3f1bf58063399351d5c8659f0ada7fb0cdb0` |

How you may use each input:

- `SP\Rom\review\byte_fix\OT_SOURCE_fix.json`: read through your own scripts. The record of the correction.
- `SP\Rom\review\reviewed_book_composition.v1.json`: read through your own scripts. The nine part files in force.
- `SP\Rom\rows_v1_final.jsonl`: read through your own scripts. The final rows before the correction.
- `SP\Rom\review\byte_fix\W1_rows_fixed.jsonl`: read through your own scripts. W1 before.
- `SP\Rom\review\byte_fix\W1_rows_fixed.v2.jsonl`: read through your own scripts. W1 after.
- `SP\Rom\writer_lanes\BRIEF_W1.md`: read through your own scripts; its input tables. What the writer of W1 had.
- `SP\Rom\review\byte_fix\W2_rows_fixed.jsonl`: read through your own scripts. W2 before.
- `SP\Rom\review\byte_fix\W2_rows_fixed.v2.jsonl`: read through your own scripts. W2 after.
- `SP\Rom\writer_lanes\BRIEF_W2.md`: read through your own scripts; its input tables. What the writer of W2 had.
- `SP\Rom\review\byte_fix\W3_rows_fixed.jsonl`: read through your own scripts. W3 before.
- `SP\Rom\review\byte_fix\W3_rows_fixed.v2.jsonl`: read through your own scripts. W3 after.
- `SP\Rom\writer_lanes\BRIEF_W3.md`: read through your own scripts; its input tables. What the writer of W3 had.
- `SP\Rom\review\byte_fix\W4_rows_fixed.v2.jsonl`: read through your own scripts. W4 before.
- `SP\Rom\review\byte_fix\W4_rows_fixed.v3.jsonl`: read through your own scripts. W4 after.
- `SP\Rom\writer_lanes\BRIEF_W4.md`: read through your own scripts; its input tables. What the writer of W4 had.
- `SP\Rom\review\accepted\W5_rows.jsonl`: read through your own scripts. W5 before.
- `SP\Rom\review\byte_fix\W5_rows_fixed.jsonl`: read through your own scripts. W5 after.
- `SP\Rom\writer_lanes\BRIEF_W5.md`: read through your own scripts; its input tables. What the writer of W5 had.
- `SP\Rom\review\accepted\W6_rows.jsonl`: read through your own scripts. W6 before.
- `SP\Rom\review\byte_fix\W6_rows_fixed.jsonl`: read through your own scripts. W6 after.
- `SP\Rom\writer_lanes\BRIEF_W6.md`: read through your own scripts; its input tables. What the writer of W6 had.
- `SP\Rom\review\byte_fix\W7_rows_fixed.jsonl`: read through your own scripts. W7 before.
- `SP\Rom\review\byte_fix\W7_rows_fixed.v2.jsonl`: read through your own scripts. W7 after.
- `SP\Rom\writer_lanes\BRIEF_W7.md`: read through your own scripts; its input tables. What the writer of W7 had.
- `SP\Rom\review\byte_fix\W8_rows_fixed.jsonl`: read through your own scripts. W8 before.
- `SP\Rom\review\byte_fix\W8_rows_fixed.v2.jsonl`: read through your own scripts. W8 after.
- `SP\Rom\writer_lanes\BRIEF_W8.md`: read through your own scripts; its input tables. What the writer of W8 had.
- `SP\Rom\review\accepted\W9_rows.jsonl`: read through your own scripts. W9 before.
- `SP\Rom\writer_lanes\BRIEF_W9.md`: read through your own scripts; its input tables. What the writer of W9 had.
- `SP\Rom\rom_stage_report.json`: read through your own scripts. What was staged for this book.
- `SP\Rom\tools\TOOLKIT.md`: read lines 30 to 80 and 250 to 270. What it says of the sources.
- `SP\..\greek_substrate\STAGING_RECEIPT.v1.json`: read through your own scripts. Which Greek texts are staged, and for what.
- `SP\..\lexical_substrate\STAGING_RECEIPT.v1.json`: read through your own scripts. Which lexical files are staged.
- `SP\Rom\Rom_rp.txt`: read through your own scripts. The RP witness.
- `SP\Rom\Rom_sbl.txt`: read through your own scripts. The SBLGNT witness.
- `SP\Rom\Rom_web_clean.txt`: read through your own scripts. The English witness.
- `SP\Rom\writer_lanes\_validate_writer_part_rom.py`: run by this exact path on a COPY in OUT. The part validator.
- `SP\Rom\tools\check_tiling.py`: run by this exact path on a COPY in OUT. The tiling check.
- `SP\Rom\tools\run_validator_suite.py`: run by this exact path on a COPY in OUT. The validator suite.
- `SP\Dan\Dan_oshb.txt`: read through your own scripts; print single verses only. A Hebrew text staged for another book: evidence of what is staged, never evidence for a row.
- `SP\Eccl\Eccl_oshb.txt`: read through your own scripts; print single verses only. A Hebrew text staged for another book: evidence of what is staged, never evidence for a row.
- `SP\Ezek\Ezek_oshb.txt`: read through your own scripts; print single verses only. A Hebrew text staged for another book: evidence of what is staged, never evidence for a row.
- `SP\Isa\Isa_oshb.txt`: read through your own scripts; print single verses only. A Hebrew text staged for another book: evidence of what is staged, never evidence for a row.
- `SP\Jer\Jer_oshb.txt`: read through your own scripts; print single verses only. A Hebrew text staged for another book: evidence of what is staged, never evidence for a row.
- `SP\Job\audit_tools\Job_oshb.txt`: read through your own scripts; print single verses only. A Hebrew text staged for another book: evidence of what is staged, never evidence for a row.
- `SP\Lam\Lam_oshb.txt`: read through your own scripts; print single verses only. A Hebrew text staged for another book: evidence of what is staged, never evidence for a row.
- `SP\Prov\Prov_oshb.txt`: read through your own scripts; print single verses only. A Hebrew text staged for another book: evidence of what is staged, never evidence for a row.
- `SP\Ps\audit_tools\Ps_oshb.txt`: read through your own scripts; print single verses only. A Hebrew text staged for another book: evidence of what is staged, never evidence for a row.
- `SP\Song\Song_oshb.txt`: read through your own scripts; print single verses only. A Hebrew text staged for another book: evidence of what is staged, never evidence for a row.

## Budget

About 35 tool calls; stop and report at 55. Keep printed output small: count and summarise, never print a file whole.

## YOUR FINAL MESSAGE

Write the result to `C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_close\rom_close_TF5\TF5_result.json`, then return the same JSON as your final message: one object with exactly
these keys: `attempt_id`, `execution_id`, `verdict`, `deliverables`, `verification`, `unresolved_uncertainty`. `verdict` is one of `delivered` or `delivered_with_gaps`, unless your task names another set. `deliverables` lists every file with name, sha256 and bytes. `verification` lists each claim with
how it was checked and the result. Add `e19_selfreport` as a note inside `verification`. This is an accountable work
summary, not chain of thought and not independent proof.
