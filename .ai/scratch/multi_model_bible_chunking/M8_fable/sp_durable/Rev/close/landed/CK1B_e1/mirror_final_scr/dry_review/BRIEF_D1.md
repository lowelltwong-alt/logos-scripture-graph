# D1: THE SCHOLAR RECORD (ITEM 20) (M8_fable, Revelation close kit)

You are lane D1 of the Revelation close. The work is candidate-only, NON-AUTHORIZING research. This brief is
binding. Attempt `rev_close_scholar_record_a1`, execution `rev_close_scholar_record_a1#e1`. You run on claude-opus-5-5, as bounded build work (OW-42 point 2).

LANE-MODEL: claude-opus-5-5

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_CK1B\mirror\final\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_CK1B\mirror_final_scr\rev_close_D1

Your OUT is the only place you write. After each unit of the work below, write what is finished and the cursor (the next
unit) to `C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_CK1B\mirror_final_scr\rev_close_D1\work\progress.json` (LF). If you are continued after an interruption, open that exact path and go on
from its cursor, and say so in your final message.

## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_CK1B\mirror_final_scr\rev_close_D1` already exists, and so does its `work\` subdirectory. Write
your deliverables directly into it at the names given below. **Never run any existence check, listing, glob or recursive
search against it or any other directory.** A shell wildcard is a glob, and so is a directory scan inside a script.

**EXACT-PATH LAW:** every path you may read is named in this brief, or in a pinned manifest this brief tells you to read
paths from. Open each by that exact path. State in your final message that you ran no listing and no glob. **Never open
any session or agent transcript, `.output` file or compaction summary path, including your own, even if your context
names one; if your context is compacted, rebuild from your OUT working files only.**

## GOVERNANCE

- SP is `C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_CK1B\mirror\final\M8_fable\sp_durable`. It is read-only for you. Write nothing under SP, not even a debug file.
- Never run git, never write a receipt, never touch any registry.
- **FORBIDDEN:** every path not named in this brief, including other models' directories, other lanes' OUT directories, the
  Greek apparatus and Swete directories, and all final-message files. Nothing from another book passes as evidence for Revelation (E-65): where
  this brief pins another book's file, it is a template of FORM only.
- **Running Python:** set `PYTHONDONTWRITEBYTECODE=1`, `PYTHONUTF8=1`, `PYTHONIOENCODING=utf-8`, and `TEMP`, `TMP`,
  `TMPDIR` to `C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_CK1B\mirror_final_scr\rev_close_D1\work\tmp` (create it first), then run `python -B`.
  Write scripts to files in OUT. Do not pass code through a shell here-document or `python -c`. Every file you write is
  UTF-8 with LF line endings (write bytes, or open with newline="\n").
- **Tiers (OW-18):** every claim names its true tier and never a stronger one: MEASURED if a script of yours produced it,
  EXTRACTED if you read it in a pinned file at a place you name, TRANSCRIBED if you copied it, REPORTED if a lane said it,
  otherwise INFERRED. No hand tallies. Revelation's lanes ran on two models of one provider's family, claude-opus-5-5 and
  claude-fable-5-2 (OW-42, OW-44): an Opus lane and a Fable lane are decorrelated, and their agreement is corroboration,
  never cross-provider evidence.
- Record the sha256 of each pinned input as you read it. A mismatch is a hard stop: report it and stop.

## The work

**Your role.** You are a builder, not a reviewer of the rows: you change no row and judge no boundary. Two blind lanes will
later grade what you build against the primary sources, so state limits plainly; a record that hides a gap fails later.

**What to do.** Build Revelation's scholar record as close-gate item 20 demands (read the item's own words in the gate
file). The record speaks in scripture references and never in campaign vocabulary (row ids, lane names, rule codes,
process nouns); the checker enforces a blocklist. Every factual sentence about the text is composed from a landed packet's
fields, verbatim or by mechanical transformation, and every structural sentence comes from a listed template string. The
checker must test: every landed review packet represented; every high-severity finding present; every cross-lane
disagreement surfaced; nothing asserted that is not in a packet; every routed open question present as open (measure the
count); regeneration byte-identical. Include the witnesses' licence and attribution terms, checked against what the book's
own files say.

**Build it once for every book (TE-7).** Port from the closed book's tools pinned below. They are templates of FORM only (E-65): nothing from another book passes, and every constant is re-derived from this book's bytes. Write the tools book-agnostic: every book-specific name, path, digest and count lives in `book_params.v1.json` and the scripts hold none, so a later book supplies a new parameter file and ports nothing. Each script takes `--params`, `--book-root` (inputs; default the parent of the script's directory) and `--out-root` (default the same); run it with the book root `SP\Rev` and OUT. After landing the orchestrator installs at the same relative place and re-runs `--check` with the defaults, and the bytes must be identical. No clock, no randomness, sorted iteration, every input digest a constant in the parameter file that the script verifies. No script scans a directory: it opens a named path or a path from the landed-outputs manifest.
Revelation's primary witness is Greek (Robinson-Pierpont, Unlicense), with SBLGNT (CC BY 4.0) secondary and the WEB (public domain) for the English; the Hebrew and LXX licence terms of the template do not apply. Take the terms from this book's own files. The verse inventory is on the WEB face: RP and the WEB number 404 verses, and SBLGNT alone has a 12:18 whose words stand at the head of 13:1 in RP and the WEB (close_params FAMILIES.numbering_zone).

**Deliverables, in OUT:** `scholar_record\gen_scholar_record.py`, `scholar_record\check_scholar_record.py`,
`scholar_record\REV_SCHOLAR_RECORD.v1.md` (written by the generator), `scholar_record\scholar_record_check.v1.json`
(written by the checker; it must say PASS with every sub-check and its count, or you report honestly which sub-check fails
and why), `scholar_record\book_params.v1.json`, and `build_notes.json`: what you ported, what you changed and why, every
packet class you found with its count, and every limit.

## PINNED INPUTS

| input | sha256 |
|---|---|
| `SP\Rev\close\rev_landed_outputs_manifest.frozen_for_close_lanes.v1.json` | `a443669d6b52b202b062c5bc0543bd16d81a5c4cdc041c66ef241bb8076cacf3` |
| `SP\Rev\review\rev_boss_audit.v1.json` | `02c88cabc159176f6329dfd2125397616299a803ee98f463f3ed0f6219e8395f` |
| `SP\Rev\Rev_rp.txt` | `fd99547277308430ac12d16823daae05aca70b98c7ae0bc6c26e9ee6f6894319` |
| `SP\Rev\Rev_sbl.txt` | `f7dbfab52dd14181e7bc7ecc6344fef4f0cada35e8248510362048dd9626b473` |
| `SP\Rev\Rev_web_clean.txt` | `da11ac95555ebf45fec90692dd4c59a652da03c78670f757eaa1c9c35577e915` |
| `SP\Rev\pmarks_Rev.json` | `3f8a30213fe180780ddf3cbb63ac5cd8fa3862a6c0c4f4a981772682921c9a9b` |
| `SP\Rev\rev_device_inventory.json` | `639dc5e5a78310dc93ebaa72c84d3c14d03b3fd1622118871872e4ede9a1e33f` |
| `SP\Dan\scholar_record\gen_scholar_record.py` | `7ad6263969c5a5cdd7d3095ca73479d7406851c12d7418e6213d567cd8a94e1d` |
| `SP\Dan\scholar_record\check_scholar_record.py` | `c494491933c6e5e49e28cd898480fc64b26a49e26b412b914d60ee69d27c1585` |
| `SP\Dan\scholar_record\DANIEL_SCHOLAR_RECORD.v1.md` | `53e8522accf8c15c5761e8ac620727efcd72cae290c88402824a97f8afbc60b2` |
| `SP\Rev\rows_v1_final.jsonl` | `567d58477692f337239eb96ab5864963f365734b03767f16fdc459b9ecf442f7` |
| `SP\Rev\rows_v1_final.manifest.json` | `172a910fa9546dc95edc442c30307e1b4eed14edf2443df67cb752349354fbc1` |
| `SP\Rev\book_strategy_Rev.md` | `7902ee4a24f0436bd200117607fee75a76da516f5a27877694ba92dc1fbc5faf` |
| `SP\Rev\fable_end_review\routed_items.v1.jsonl` | `473a4570ee653be440844bdf4790c5e6dd26893ae8f87b0200ba5108e68a3ff1` |
| `SP\campaign\grader_models.v3.json` | `45a45ae1582c098f22979d674f2b479cb23e909cab383eaebbc9cbda20472d41` |
| `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md` | `4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66` |
| `SP\..\CAMPAIGN_CLOSE_GATE.v1.md` | `727c8744bf7a2c09f2a1afee5baac159d7f0096fb40520913db5aafc7580c5da` |
| `SP\..\ERROR_PATTERN_LEDGER.v1.md` | `effb9fef887221d3537b273151e62a9f21ce73861658a25c3d980c8b3be14419` |
| `SP\Rev\review\landed\ruling_PB_W1.json` | `877e7dc6d00c1d5e84a275abeef02c2619a7842897b38a24775be8b597b1212f` |
| `SP\Rev\review\landed\ruling_PB_W2.json` | `4fff589946f71212f875b57e2cdcbefdda485dd95700fc6f3b94e7e7a4697329` |
| `SP\Rev\review\landed\ruling_PB_W3.json` | `3678a9faac56b1c6d8a8a595395f7c0d1af93b8ba997d138cdbee1cfd35dc56c` |
| `SP\Rev\review\landed\ruling_PB2_W3.json` | `91b68a8ca278b3406fe4952c1fd3f98bb5b128830e99e791eaa3605b4ae6a4e7` |
| `SP\Rev\review\landed\ruling_PB_W4.json` | `a6733a8892151809d632e446a5c97606941e3c6ff2120ca220360f4c68b525d5` |
| `SP\Rev\review\landed\ruling_PB_W5.json` | `b03519d2d8579c822b8a090bfd21493610ac769bc3307e5b277850318a70e42d` |
| `SP\Rev\review\landed\ruling_PB2_W5.json` | `6e9950e2c387bf450fa297032f1494fd652d2529d3bec4c01108750306a2b0ba` |
| `SP\Rev\review\landed\ruling_PB_W6.json` | `544fe1b962d9725265c233e3bb41a1150d892923ae376e6a4477134851167609` |
| `SP\Rev\review\landed\ruling_PB_W7.json` | `11e7b725233c605b6001b683c419edb7e28b954532b1dfa24e82bf69e215ec81` |
| `SP\Rev\review\landed\ruling_PB_W8.json` | `74005acf7a02b245db8f4907fde3a19873e3b795227ac4986240afc63b0c2528` |
| `SP\Rev\review\landed\ruling_PB_W9.json` | `de672544b66cf07bf6b93844d6c64cf39161214e669792727da09f5772c2ba24` |
| `SP\Rev\review\landed\ruling_PB_W10.json` | `d294658dc31444d7dbbee6c241eb8f30c72259cc5d3eb8655faa44977045c117` |
| `SP\Rev\review\coverage\ruling_PBRW2.json` | `0cd7798fe40faae92f689b8ec3808fb362d3ee5c9f6a06be7ff44370b862389b` |
| `SP\Rev\review\coverage\ruling_PBRW4.json` | `fc0fbe385ba08d5537784e97d93d950e9f6284b4fa62d2da144f373d6ec003c3` |
| `SP\Rev\review\coverage\ruling_PBRW4B.json` | `176cec63e2d21ec12cf64eb3fdafa6108d68ff0b12be93427fdf3cefa3361cf5` |
| `SP\Rev\review\coverage\ruling_WBQ1.json` | `6181bed52cacfdc44aec20858ba410be2dc278a773ece4e88e4f58fcd259b5d8` |
| `SP\Rev\review\coverage\ruling_WBQ1_followup.json` | `8d35681fefe9b59207d366572c5ba82925cba0e7f9cf431451b9daf6e563812e` |
| `SP\Rev\review\coverage\ruling_WBQ1_followup2.json` | `5e77ff04374e94f0be3ca0e8dd35818601c83754cb7c7fbc607f401352ca47aa` |
| `SP\Rev\review\coverage\ruling_WBQ2.json` | `6077da4a78f88c1d6b18a6653300798e6157d9959f19f10a543995775166797c` |
| `SP\Rev\review\coverage\ruling_WBQ2_followup.json` | `98a40b357aa836386a5b037c0f3fa80bb435e719015ffedbf6c70825d6462b88` |
| `SP\Rev\review\coverage\ruling_WBC.json` | `471b15236c959f1526ac399e64dc14d9c2c1beb6d38c502876c9931a6b4e8fdf` |
| `SP\Rev\review\coverage\ruling_WBC_followup.json` | `f711b481151c682cd90e5334bae65a3566d3e6f1e5bf19abdd7f0b07cc56fc64` |

How you may use each input:

- `SP\Rev\close\rev_landed_outputs_manifest.frozen_for_close_lanes.v1.json`: read. The manifest of landed outputs; open packets by its paths.
- `SP\Rev\review\rev_boss_audit.v1.json`: read. The boss audit record.
- `SP\Rev\Rev_rp.txt`: read. The primary witness.
- `SP\Rev\Rev_sbl.txt`: read. The secondary witness.
- `SP\Rev\Rev_web_clean.txt`: read. The English witness.
- `SP\Rev\pmarks_Rev.json`: read. The paragraph marks.
- `SP\Rev\rev_device_inventory.json`: read. The device inventory.
- `SP\Dan\scholar_record\gen_scholar_record.py`: template of form only. The closed book's generator.
- `SP\Dan\scholar_record\check_scholar_record.py`: template of form only. The closed book's checker.
- `SP\Dan\scholar_record\DANIEL_SCHOLAR_RECORD.v1.md`: template of form only. The closed book's record.
- `SP\Rev\rows_v1_final.jsonl`: read. The final rows.
- `SP\Rev\rows_v1_final.manifest.json`: read. The final rows' manifest.
- `SP\Rev\book_strategy_Rev.md`: read. The book strategy.
- `SP\Rev\fable_end_review\routed_items.v1.jsonl`: read. The questions routed to the campaign-end review.
- `SP\campaign\grader_models.v3.json`: read. The review model shapes for this book.
- `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md`: read. The reviewer continuation contract.
- `SP\..\CAMPAIGN_CLOSE_GATE.v1.md`: read. The close gate.
- `SP\..\ERROR_PATTERN_LEDGER.v1.md`: read by search, not whole. The error ledger.
- `SP\Rev\review\landed\ruling_PB_W1.json`: read. The controlling rulings of one round.
- `SP\Rev\review\landed\ruling_PB_W2.json`: read. The controlling rulings of one round.
- `SP\Rev\review\landed\ruling_PB_W3.json`: read. The controlling rulings of one round.
- `SP\Rev\review\landed\ruling_PB2_W3.json`: read. The controlling rulings of one round.
- `SP\Rev\review\landed\ruling_PB_W4.json`: read. The controlling rulings of one round.
- `SP\Rev\review\landed\ruling_PB_W5.json`: read. The controlling rulings of one round.
- `SP\Rev\review\landed\ruling_PB2_W5.json`: read. The controlling rulings of one round.
- `SP\Rev\review\landed\ruling_PB_W6.json`: read. The controlling rulings of one round.
- `SP\Rev\review\landed\ruling_PB_W7.json`: read. The controlling rulings of one round.
- `SP\Rev\review\landed\ruling_PB_W8.json`: read. The controlling rulings of one round.
- `SP\Rev\review\landed\ruling_PB_W9.json`: read. The controlling rulings of one round.
- `SP\Rev\review\landed\ruling_PB_W10.json`: read. The controlling rulings of one round.
- `SP\Rev\review\coverage\ruling_PBRW2.json`: read. The controlling rulings of one round.
- `SP\Rev\review\coverage\ruling_PBRW4.json`: read. The controlling rulings of one round.
- `SP\Rev\review\coverage\ruling_PBRW4B.json`: read. The controlling rulings of one round.
- `SP\Rev\review\coverage\ruling_WBQ1.json`: read. The controlling rulings of one round.
- `SP\Rev\review\coverage\ruling_WBQ1_followup.json`: read. The controlling rulings of one round.
- `SP\Rev\review\coverage\ruling_WBQ1_followup2.json`: read. The controlling rulings of one round.
- `SP\Rev\review\coverage\ruling_WBQ2.json`: read. The controlling rulings of one round.
- `SP\Rev\review\coverage\ruling_WBQ2_followup.json`: read. The controlling rulings of one round.
- `SP\Rev\review\coverage\ruling_WBC.json`: read. The controlling rulings of one round.
- `SP\Rev\review\coverage\ruling_WBC_followup.json`: read. The controlling rulings of one round.

## Budget

About 60 tool calls; stop and report at 110. Keep printed output small: count and summarise, never print a file whole.

## YOUR FINAL MESSAGE

Write the result to `C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_CK1B\mirror_final_scr\rev_close_D1\D1_result.json`, then return the same JSON as your final message: one object with exactly
these keys: `attempt_id`, `execution_id`, `verdict`, `deliverables`, `verification`, `unresolved_uncertainty`. `verdict` is one of `delivered` or `delivered_with_gaps`, unless your task names another set. `deliverables` lists every file with name, sha256 and bytes. `verification` lists each claim with
how it was checked and the result. Name the model you ran on as `claude-opus-5-5` inside `verification`. Add `e19_selfreport`
as a note inside `verification`. This is an accountable work summary, not chain of thought and not independent proof.
