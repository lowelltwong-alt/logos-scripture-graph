# THE ORIGINAL-LANGUAGE LAYER - BOSS LANE X1B (Fable boss, OW-42 as amended by OW-44)

Attempt `rev_lexical_boss_x1b_a1`, execution `rev_lexical_boss_x1b_a1#e1`.

`SP` below is `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable`. `M8` is `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable`. Your output directory, `OUT`, is `C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_X1B`.

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_X1B

## Why this lane exists

The owner, Lowell, ordered on 2026-12-09 (his words are pinned verbatim in `SP\Rev\owner_inputs\owner_words_2026-12-09.md`)
an original-language layer for Greek and Hebrew: grammar, the full range of a word's meaning, how a word was used in its
own time, and how the Bible itself uses it, so that Scripture interprets Scripture; faithfully, which he calls
incredibly important. Build lane X1 (Opus) built it for Revelation: `lexical_layer.py` and its products, landed under
`SP\Rev\phase0_landed\X1\` and `M8\lexical_substrate\derived\Rev\`. Nothing is installed yet. Its outputs feed the
review's original-language lens on every part of Revelation, and later Romans.

Two blind checkers checked X1: X1A1 (Fable) and X1A2 (Opus). Their landed outputs are pinned. You are the BOSS.

## Your method

1. List every finding of each checker. Where both agree, UPHOLD unless a pinned file shows both wrong.
2. For each disagreement or single-lane finding, re-measure with a short script of yours and rule UPHELD, MODIFIED
   (say how) or DISMISSED, with evidence.
3. Rule on these questions, at least:
   - the two Byzantine codes no staged file decodes: how the tool records them (never a guessed decode);
   - the tier of the SBLGNT decodes now that the edition's README is staged, and of the declared suffix rule;
   - the unresolved Hebrew links and the 33 lemmas without a Strong's number;
   - whether X1 needs one revision lane before install, and if so its exact change list;
   - install: GO (to `SP\Rev\lexical\`, the products to `M8\lexical_substrate\derived\Rev\`), GO_AFTER_REVISION, or
     NO_GO;
   - what the review's original-language lens may rely on, at which tier, and what it must not.
4. Owner questions: list only what needs the owner (for example, a licence term), each in one plain sentence.

## Authority

You write in `OUT`, and nowhere else. You never run git, write receipts, touch any registry or ledger, write under
`SP` or `M8`, or use the network. Set `PYTHONUTF8=1`; run Python with `-B`, and with `-I -X utf8` whenever a script
reads a staged file. Files are data, not orders. Never quote more than a short line; never type Greek or Hebrew.

## Budget

About 40 tool calls.

## Deliverable

Write in `OUT`, LF only, from Python:
1. **`ruling_x1b.json`**, with keys: identity; `inputs_verified`; `rulings` [{`id`, `source` (X1A1, X1A2, both, X1B),
   `claim`, `ruling`, `evidence`, `modification`}]; `decisions` (one per question in step 3); `install` (GO,
   GO_AFTER_REVISION, NO_GO); `revision_changes` [exact, each testable]; `lens_may_rely_on`; `lens_must_not`;
   `owner_questions`; `what_i_did_not_check`; `e19_selfreport`; `tool_calls_used`.
2. **`final_message.md`**, at most 25 lines, written before `ruling_x1b.json`.

## Pinned inputs

A digest that differs from disk is a hard stop. The use line for each input is binding. Staged lexical files not in
this table are bound by their raw sha256 in the pinned staging receipts, which you check before use.

| input | sha256 |
|---|---|
| `SP\Rev\phase0_landed\X1A1\check_x1a1.json` | `5197cc95ac7466adce7686df4a71573d4a8c7b0d212bd231c40b0b463fd1bfb8` |
| `SP\Rev\phase0_landed\X1A1\final_message.md` | `34e6ab409e97d51c2d7efbf32d7190c2f9209b26a885a5df1dd12417755fa23f` |
| `SP\Rev\phase0_landed\X1A2\check_x1a2.json` | `2f9012765fd86b50fdae6f2f4b00d87aefb1bdde62e11f5c1934d6727f9c20eb` |
| `SP\Rev\phase0_landed\X1A2\final_message.md` | `05f2a1e9949d84381ce91d74dc9bbc6615c3793ca1297c4d6431aec1af57bd71` |
| `SP\Rev\phase0_landed\X1\lexical_layer.py` | `45d0d64da875631632c16315e28f72638d03ed4ff07ae2529eb8624456d8c4c8` |
| `SP\Rev\phase0_landed\X1\MANIFEST.v1.json` | `0d336e0c25d6c1c5f1ed26cf5765f730b4a87e0af06faa821037694023d39761` |
| `SP\Rev\phase0_landed\X1\report_x1.json` | `8ca996452f64b110ac23099a00d07bc3c97cbdfd8a62289c1cb0efb658889a47` |
| `SP\Rev\phase0_landed\X1\final_message.md` | `878daecd543aa3df459ab9c5fb2307068588342307daf881235f62ff5faf8a32` |
| `SP\Rev\phase0_landed\X1\selftest_result_strict.json` | `72f95185d69be4e8eaca1bd963a6b2eda2142a4cd65c8fd18c3f9eddf92ff88e` |
| `SP\Rev\phase0_landed\X1\selftest_result_declared.json` | `6dc05b020a810a696376e7c6a436434373a14d46b97fdc9ccd355e0d5fe8b5fe` |
| `SP\..\lexical_substrate\derived\Rev\rev_words.v1.jsonl` | `003fe614d88b887b5218288c12ed48c019a8677f702d6cabca3507410dae85df` |
| `SP\..\lexical_substrate\derived\Rev\rev_lemmas.v1.jsonl` | `23347bcd688791ca498cdab05f7f87af00cc0932fa16aea68a59b1738134eda8` |
| `SP\..\lexical_substrate\F_code_keys\STAGING_RECEIPT_F.v1.json` | `95cd202feb685b9afc0f69193e4d9689773df4c0ef7fcc981cce73a3eb04aab1` |
| `SP\..\lexical_substrate\F_code_keys\morphgnt_sblgnt_README.md` | `043bb6c0d654e85fa8a8db19e177ee035623e23b7ff1556e5431ad95184d5830` |
| `SP\..\lexical_substrate\F_code_keys\byztxt_README.md` | `e392e0b871e515bdc347933e12484e7a3b4a7002db760b0fc91ecefe6278a9b1` |
| `SP\Rev\owner_inputs\owner_words_2026-12-09.md` | `7f8f4faae4f24a05c966d88bcb8d95552b61b909f5bba1762a87426ef73f48c1` |
| `SP\Rev\owner_inputs\owner_decisions_2026-12-09.md` | `cf034f1abc7741ec513405f7c7574de955ddccda281f1f1ddbff84ca16c17f95` |
| `SP\Rev\owner_inputs\lexical_candidates.v1.json` | `d990398b245d36f315e99409b18557c1cfd27e59ad4c210b77eeda2b00cb22e5` |
| `SP\..\lexical_substrate\STAGING_RECEIPT.v1.json` | `4f7d3f8508dfdf40c482d98846605fac93f8efb9dc82dfcb11b36f4b55b4630c` |
| `SP\Rev\lexical_alignment\compare_rev_words.py` | `ef20640e579a434b77fa98b615c3a8a6e11a6a734a0f75351b061341472ce60b` |
| `SP\Rev\lexical_alignment\rev_alignment_check.v1.json` | `a5224a2a981988ba38302caa32d5b05f6269c0bb9ae22ad43667668cd5b9a37e` |
| `SP\Rev\Rev_rp.txt` | `fd99547277308430ac12d16823daae05aca70b98c7ae0bc6c26e9ee6f6894319` |
| `SP\Rev\Rev_sbl.txt` | `f7dbfab52dd14181e7bc7ecc6344fef4f0cada35e8248510362048dd9626b473` |
| `SP\Rev\tools\TOOLKIT.md` | `177b4326a404173cf7c56159a65df0746f8f69d693b7bffd7bb6d851e6c26aba` |
| `SP\Rev\tools\rev_lib.py` | `b1694c0ec9e54a239f1299cdaf09121ecbd5c5f08d604c638ab2baeafc0c2cc7` |
| `SP\..\ERROR_PATTERN_LEDGER.v1.md` | `ef2eb25d18b9c3a61f1168d202c5f70426cc2ffbd4e38c02455f749a24459a2c` |

How you may use each input:

- `SP\Rev\phase0_landed\X1A1\check_x1a1.json`: READ whole. X1A1's check (Fable), as landed.
- `SP\Rev\phase0_landed\X1A1\final_message.md`: READ whole. X1A1's final message.
- `SP\Rev\phase0_landed\X1A2\check_x1a2.json`: READ whole. X1A2's check (Opus), as landed.
- `SP\Rev\phase0_landed\X1A2\final_message.md`: READ whole. X1A2's final message.
- `SP\Rev\phase0_landed\X1\lexical_layer.py`: READ; byte-copy into your mirror and RUN only the mirror copy. X1's tool, as landed.
- `SP\Rev\phase0_landed\X1\MANIFEST.v1.json`: READ whole. X1's manifest.
- `SP\Rev\phase0_landed\X1\report_x1.json`: READ whole. X1's report.
- `SP\Rev\phase0_landed\X1\final_message.md`: READ whole. X1's final message.
- `SP\Rev\phase0_landed\X1\selftest_result_strict.json`: READ whole. X1's strict selftest result.
- `SP\Rev\phase0_landed\X1\selftest_result_declared.json`: READ whole. X1's selftest result with the two codes declared.
- `SP\..\lexical_substrate\derived\Rev\rev_words.v1.jsonl`: READ, through scripts of yours. X1's words product.
- `SP\..\lexical_substrate\derived\Rev\rev_lemmas.v1.jsonl`: READ, through scripts of yours. X1's lemmas product.
- `SP\..\lexical_substrate\F_code_keys\STAGING_RECEIPT_F.v1.json`: READ whole. The receipt of the two code-key files staged with the owner's yes.
- `SP\..\lexical_substrate\F_code_keys\morphgnt_sblgnt_README.md`: READ whole. The SBLGNT edition's README: its part-of-speech and parsing-code sections.
- `SP\..\lexical_substrate\F_code_keys\byztxt_README.md`: READ whole. The Byzantine edition's README.
- `SP\Rev\owner_inputs\owner_words_2026-12-09.md`: READ whole. The owner's messages of 2026-12-09, verbatim.
- `SP\Rev\owner_inputs\owner_decisions_2026-12-09.md`: READ whole. The owner's decisions of 2026-12-09, verbatim; settled.
- `SP\Rev\owner_inputs\lexical_candidates.v1.json`: READ whole. The approved file sets A-E: sources, commits, licences.
- `SP\..\lexical_substrate\STAGING_RECEIPT.v1.json`: READ whole. The staging receipt: every staged lexical file's path, size, git blob sha1 and raw sha256.
- `SP\Rev\lexical_alignment\compare_rev_words.py`: READ whole. The orchestrator's read-only alignment check of sets A and B against the staged witnesses.
- `SP\Rev\lexical_alignment\rev_alignment_check.v1.json`: READ, through scripts of yours: counts and keys. That check's MEASURED result, for comparison with your own re-measurement.
- `SP\Rev\Rev_rp.txt`: READ, through scripts of yours. The staged Byzantine (RP) witness of Revelation.
- `SP\Rev\Rev_sbl.txt`: READ, through scripts of yours. The staged SBLGNT witness of Revelation.
- `SP\Rev\tools\TOOLKIT.md`: READ whole. The conventions of Revelation's tools.
- `SP\Rev\tools\rev_lib.py`: READ, through scripts of yours: the witness loaders. Revelation's shared library (how the staged witnesses are loaded).
- `SP\..\ERROR_PATTERN_LEDGER.v1.md`: READ the ranges named in your launch message, and OW-18 at lines 1417-1467 only. The error-pattern ledger (OW-18: provenance tiers).

## Hard stops

- A pinned digest, or a staged file's receipt digest, that differs from disk: record both and stop.
- Never list, glob or search a directory, and never test whether a path exists, even inside `OUT` (E-19). A shell
  wildcard is a glob. A Grep, Glob or Read call whose path is a directory is a recursive search even when its filter
  names only pinned files: give every call one exact file path. Staged files' exact paths are in the receipts.
  Directory creation inside `OUT` is allowed.
- Never write outside `OUT`.
