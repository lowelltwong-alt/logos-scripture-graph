# D1: THE SCHOLAR RECORD (ITEM 20) (M8_fable, Romans close kit)

You are lane D1 of the Romans close. The work is candidate-only, NON-AUTHORIZING research. This brief is
binding. Attempt `rom_close_scholar_record_a1`, execution `rom_close_scholar_record_a1#e1`. You run on claude-opus-5-5 (OW-25).

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_close\rom_close_D1

Your OUT is the only place you write. After each unit of the work below, write what is finished and the cursor (the next
unit) to `C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_close\rom_close_D1\work\progress.json` (LF). If you are continued after an interruption, open that exact path and go on
from its cursor, and say so in your final message.

## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_close\rom_close_D1` already exists, and so does its `work\` subdirectory. Write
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
  `TMPDIR` to `C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_close\rom_close_D1\work\tmp` (create it first), then run `python -B`.
  Write scripts to files in OUT. Do not pass code through a shell here-document or `python -c`. Every file you write is
  UTF-8 with LF line endings (write bytes, or open with newline="\n").
- **Tiers (OW-18):** every claim names its true tier and never a stronger one: MEASURED if a script of yours produced it,
  EXTRACTED if you read it in a pinned file at a place you name, TRANSCRIBED if you copied it, REPORTED if a lane said it,
  otherwise INFERRED. No hand tallies. Every lane of this book ran on one provider's model family (claude-opus-5-5 and
  claude-fable-5-2), so agreement between lanes is one voice (OW-19).
- Record the sha256 of each pinned input as you read it. A mismatch is a hard stop: report it and stop.

## The work

**Your role.** You are a builder, not a reviewer of the rows: you change no row and judge no boundary. Two blind lanes will
later grade what you build against the primary sources, so state limits plainly; a record that hides a gap fails later.

**What to do.** Build Romans's scholar record as close-gate item 20 demands (read the item's own words in the gate
file). The record speaks in scripture references and never in campaign vocabulary (row ids, lane names, rule codes,
process nouns); the checker enforces a blocklist. Every factual sentence about the text is composed from a landed packet's
fields, verbatim or by mechanical transformation, and every structural sentence comes from a listed template string. The
checker must test: every landed review packet represented; every high-severity finding present; every cross-lane
disagreement surfaced; nothing asserted that is not in a packet; every routed open question present as open (measure the
count); regeneration byte-identical. Include the witnesses' licence and attribution terms, checked against what the book's
own files say.

**Build it once for every book (TE-7).** Port from the closed book's tools pinned below. They are templates of FORM only (E-65): nothing from another book passes, and every constant is re-derived from this book's bytes. Write the tools book-agnostic: every book-specific name, path, digest and count lives in `book_params.v1.json` and the scripts hold none, so a later book supplies a new parameter file and ports nothing. Each script takes `--params`, `--book-root` (inputs; default the parent of the script's directory) and `--out-root` (default the same); run it with the book root `SP\Rom` and OUT. After landing the orchestrator installs at the same relative place and re-runs `--check` with the defaults, and the bytes must be identical. No clock, no randomness, sorted iteration, every input digest a constant in the parameter file that the script verifies. No script scans a directory: it opens a named path or a path from the landed-outputs manifest.
This book's primary witness is Greek (RP), with SBLGNT secondary and WEB for the English; the Hebrew and LXX licence terms of the template do not apply. Take the terms from this book's own files.

**Deliverables, in OUT:** `scholar_record\gen_scholar_record.py`, `scholar_record\check_scholar_record.py`,
`scholar_record\ROM_SCHOLAR_RECORD.v1.md` (written by the generator), `scholar_record\scholar_record_check.v1.json`
(written by the checker; it must say PASS with every sub-check and its count, or you report honestly which sub-check fails
and why), `scholar_record\book_params.v1.json`, and `build_notes.json`: what you ported, what you changed and why, every
packet class you found with its count, and every limit.

## PINNED INPUTS

| input | sha256 |
|---|---|
| `SP\Rom\close\rom_landed_outputs_manifest.frozen_for_close_lanes.v1.json` | `1916651617ebddb348bcc92eeb53acab5c86813ea034218e040086e2c4f1059f` |
| `SP\Rom\review\rom_boss_audit.v1.json` | `c604ecaf11e858efb581c9b7eaeebf011e00a065fd6ef2b1d64ef8b1bc034594` |
| `SP\Rom\Rom_rp.txt` | `4013bb8f1b08fe296c60d8d7ef19bc2d7404231bb78e72c505f321dd5f48e203` |
| `SP\Rom\Rom_sbl.txt` | `9c179cfd84670f12f1067da89a22404816e9651997039f9bfa4f34425bc316e6` |
| `SP\Rom\Rom_web_clean.txt` | `addf345a043ff73612494f85924ab8f74c572295f76f62aa84c923f9e20b2b50` |
| `SP\Rom\pmarks_Rom.json` | `434cac73952f3cb572fb694626173652c7bed397080357478b5d92695345e29f` |
| `SP\Rom\rom_device_inventory.json` | `ef8e4df71166858fa7c27a32c0f9df62a99557932bc6adeaf6706a9cc5c4efea` |
| `SP\Dan\scholar_record\gen_scholar_record.py` | `8b05c519660ba6f5c78c8a5bcd3e346e391fa54ff2a884de29f35dd15ef2ec34` |
| `SP\Dan\scholar_record\check_scholar_record.py` | `7eb3ea431ed634307176b0edbfb83a44e00199804aac26ada9cadaf1975c9a08` |
| `SP\Dan\scholar_record\DANIEL_SCHOLAR_RECORD.v1.md` | `d45690bed1198f5459b38cbc7a9ec943c8136e1daad75161ea09fc23cb8961b0` |
| `SP\Rom\rows_v1_final.jsonl` | `07660ca836d6f7f5ea463a5720445a74b813d3ab4504331c70f015aeb1a12ba6` |
| `SP\Rom\rows_v1_final.manifest.json` | `33a0a1817603481a443fae79bc190e6c33712a666d45d613304d99e1689127c7` |
| `SP\Rom\book_strategy_Rom.md` | `abd1e8f4d10ae0c2a83b20f390ced7e290a97316e869dc959cd91d5b423baba4` |
| `SP\Rom\fable_end_review\routed_items.v1.jsonl` | `1915e88d0f23bf7bace7363f9cbf371a5bbea83652a15dafb8267d5de076f2e2` |
| `SP\campaign\grader_models.v3.json` | `45a45ae1582c098f22979d674f2b479cb23e909cab383eaebbc9cbda20472d41` |
| `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md` | `4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66` |
| `SP\..\CAMPAIGN_CLOSE_GATE.v1.md` | `ee2ce9dc92196334229ecabe071cd1a5c7a857f75bd9c44190e4cd09d89f1076` |
| `SP\..\ERROR_PATTERN_LEDGER.v1.md` | `6ce57c251fcb0a14f6fc44c172782933efa0e48250039229c83f2a6a83e5bb3b` |
| `SP\Rom\review\landed\ruling_PB2_W1.json` | `37f0611fa139da89ecbea8586f302dff2ceaa8a5da69dd7ea7dc4617a0fac003` |
| `SP\Rom\review\landed\ruling_PB_W2.json` | `5f8b3277e4d9e32df7a25cd55c3944d27540f058e02dc57646c9902c5f1dd872` |
| `SP\Rom\review\landed\ruling_PB2_W3.json` | `c9367d29c2dcf120225dd8fe57ed089080f8109aceb80fac9656015913d526b7` |
| `SP\Rom\review\landed\ruling_PB_W4.json` | `13eacbdd8dc3ff4e6ed4ac32e1e37428b5ed95546371962e898c2e22a48f7250` |
| `SP\Rom\review\landed\ruling_PB_W5.json` | `3fe8f4dc20aca676910705a294abd944e4d0c782807af8de999b6f8fc6f3a72c` |
| `SP\Rom\review\landed\ruling_PB_W6.json` | `eda5232b59d0d9a72d779f7ed149789090246cb86c633071a30c17bd0cc99d24` |
| `SP\Rom\review\landed\ruling_PB_W7.json` | `6e9ff0230caf7025c0db61d440595da4ff77c1ce4010f94d1fc1b314d224af5d` |
| `SP\Rom\review\landed\ruling_PB_W8.json` | `e8380c0a9e32bf9bad3c980cf8d212791f9a6b44dec672ce014d8142501fe376` |
| `SP\Rom\review\landed\ruling_PB2_W9.json` | `fbdce521335e70cf7469a204c90abb57e5dac54e9ff993cc758611212719c498` |
| `SP\Rom\review\landed\ruling_TB_BOOK.json` | `f204142fba4e8d6fa5291af4c15b1725e16431b7154a694c61fada679724e979` |
| `SP\Rom\review\landed\ruling_TB_BOOK_N3_amendment.json` | `2622a16f75b135355c61f9b48d216fabf638bcf0206bebbab43f9626f0396fe4` |
| `SP\Rom\review\landed\ruling_TB_BOOK_NG2_amendment.json` | `f9819acbdedfcadfd730bdaade2ea0d3ca7841a2c3a2a9595d689e4c48588351` |
| `SP\Rom\review\landed\ruling_BB_BOOK.json` | `11da512765594b4c5b582ae3571cb206637aa6885bcd953a49b938636ff5bd75` |
| `SP\Rom\review\landed\ruling_BB_BOOK_BQ6_amendment.json` | `116294aa9a6583eced41ef34d5fa712c5ddb26439dc32469219b8c3c15d63651` |

How you may use each input:

- `SP\Rom\close\rom_landed_outputs_manifest.frozen_for_close_lanes.v1.json`: read. The manifest of landed outputs; open packets by its paths.
- `SP\Rom\review\rom_boss_audit.v1.json`: read. The boss audit record.
- `SP\Rom\Rom_rp.txt`: read. The primary witness.
- `SP\Rom\Rom_sbl.txt`: read. The secondary witness.
- `SP\Rom\Rom_web_clean.txt`: read. The English witness.
- `SP\Rom\pmarks_Rom.json`: read. The paragraph marks.
- `SP\Rom\rom_device_inventory.json`: read. The device inventory.
- `SP\Dan\scholar_record\gen_scholar_record.py`: template of form only. The closed book's generator.
- `SP\Dan\scholar_record\check_scholar_record.py`: template of form only. The closed book's checker.
- `SP\Dan\scholar_record\DANIEL_SCHOLAR_RECORD.v1.md`: template of form only. The closed book's record.
- `SP\Rom\rows_v1_final.jsonl`: read. The final rows.
- `SP\Rom\rows_v1_final.manifest.json`: read. The final rows' manifest.
- `SP\Rom\book_strategy_Rom.md`: read. The book strategy.
- `SP\Rom\fable_end_review\routed_items.v1.jsonl`: read. The questions routed to the campaign-end review.
- `SP\campaign\grader_models.v3.json`: read. The review model shapes for this book.
- `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md`: read. The reviewer continuation contract.
- `SP\..\CAMPAIGN_CLOSE_GATE.v1.md`: read. The close gate.
- `SP\..\ERROR_PATTERN_LEDGER.v1.md`: read by search, not whole. The error ledger.
- `SP\Rom\review\landed\ruling_PB2_W1.json`: read. The controlling rulings of one round.
- `SP\Rom\review\landed\ruling_PB_W2.json`: read. The controlling rulings of one round.
- `SP\Rom\review\landed\ruling_PB2_W3.json`: read. The controlling rulings of one round.
- `SP\Rom\review\landed\ruling_PB_W4.json`: read. The controlling rulings of one round.
- `SP\Rom\review\landed\ruling_PB_W5.json`: read. The controlling rulings of one round.
- `SP\Rom\review\landed\ruling_PB_W6.json`: read. The controlling rulings of one round.
- `SP\Rom\review\landed\ruling_PB_W7.json`: read. The controlling rulings of one round.
- `SP\Rom\review\landed\ruling_PB_W8.json`: read. The controlling rulings of one round.
- `SP\Rom\review\landed\ruling_PB2_W9.json`: read. The controlling rulings of one round.
- `SP\Rom\review\landed\ruling_TB_BOOK.json`: read. The controlling rulings of one round.
- `SP\Rom\review\landed\ruling_TB_BOOK_N3_amendment.json`: read. The controlling rulings of one round.
- `SP\Rom\review\landed\ruling_TB_BOOK_NG2_amendment.json`: read. The controlling rulings of one round.
- `SP\Rom\review\landed\ruling_BB_BOOK.json`: read. The controlling rulings of one round.
- `SP\Rom\review\landed\ruling_BB_BOOK_BQ6_amendment.json`: read. The controlling rulings of one round.

## Budget

About 60 tool calls; stop and report at 110. Keep printed output small: count and summarise, never print a file whole.

## YOUR FINAL MESSAGE

Write the result to `C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_close\rom_close_D1\D1_result.json`, then return the same JSON as your final message: one object with exactly
these keys: `attempt_id`, `execution_id`, `verdict`, `deliverables`, `verification`, `unresolved_uncertainty`. `verdict` is one of `delivered` or `delivered_with_gaps`, unless your task names another set. `deliverables` lists every file with name, sha256 and bytes. `verification` lists each claim with
how it was checked and the result. Add `e19_selfreport` as a note inside `verification`. This is an accountable work
summary, not chain of thought and not independent proof.
