## RE-CHECK (boss ruling `rev_merged_close_boss_mb_a1`)

This is a re-check of your own earlier grading of this close. It is not a new grading from nothing. Your six earlier files are pinned to you, read-only, at `{{OWN_EARLIER_DIR}}`. You see no file of the other lane, and nothing of the boss ruling beyond this text. Write six new files of the same names in OUT. A verdict you keep, you keep on evidence you hold now. A verdict or an answer you change, you list in `lane_meta.json` under `changed_since_e1`, each with its cause (R184).

**RC-1. What changed since you wrote.**

- `deliverables\README.md` was corrected by the orchestrator under the boss ruling. The record of that change is pinned (`{{README_CHANGE_RECORD}}`), and the bytes you read before are kept at `{{README_PRE_PATH}}`. Audit every number in the README again, by script, against `Rev_atlas_dimensions.v1.jsonl`, and say what you find.
- A new dry report was made after both lanes landed and after that correction: `{{NEW_DRY_DIR}}\gates.json`, `{{NEW_DRY_DIR}}\dry_report.json` and `{{NEW_DRY_DIR}}\Rev_completion.preview.json`, all pinned. Read its gates by script. Grade on this report, not on the one you were given before.

**RC-2. The close tool's rule on your files.** You were not given it before. It is pinned now: `campaign\_close_book.py` (read lines 398-402, lines 444-524 and the function `gate_item`, nothing else) and `close\close_params.v1.json` (read `constants.UNMET_TYPES` and `constants.DUE_AT_CLOSE` by key). It is a rule of form. It never tells you what to find.

- In `close_gate_assessment` every entry has `met` `true` or `false`. An entry with `met: false` carries in `type` exactly one of three strings and nothing more:
  - `DEFERRED_OW28_FABLE_END_REVIEW`: the campaign-end architect review that OW-28 deferred;
  - `OWED_TRANSCRIPT_AUDIT`: the stage-1 transcript audit;
  - `DUE_AT_CLOSE_ACT`: allowed only on items 1, 14, 16, 18, 19 and 25, and only where what is missing is what the orchestrator supplies at the close act. Write `item` for these in the form `gate_item` reads.
  Each of the first two strings must stand on at least one unmet entry, and never on a met one. Say what is missing in `evidence`, in your own words.
- If on your evidence some OTHER item is not met, record it `met: false` with a `type` in your own words. The close tool will then refuse, and that is the correct result. Never bend a finding to fit a string.
- Two things are not entries to grade unmet: the tool's own run condition (it writes only when every gate is met), and the owner's choices `--acf` and `--next-book`. The tool has its own gates for them. Say what the dry report shows of them in `evidence` or in `process_findings`.
- The words `DEFERRED (OW-28)` and `OWED, NOT MET` in the dry report's `deferred_never_met` are that report's display words. They are not the type strings.

**RC-3. Named questions: one id each.** The two lists of the task share the ids NQ-1 to NQ-6. In `named_questions.json` use exactly these sixteen keys. Each is a JSON object with a non-empty string `answer` at its top level, and `evidence`, `tier`, `class`. No other key begins with `NQ`; a note goes under a key such as `key_note`.

| key | question |
|---|---|
| `NQ-1` | the unruled pairs (first list) |
| `NQ-2` | licence wording (first list) |
| `NQ-3` | the adjudication (first list) |
| `NQ-4` | the shared files (first list) |
| `NQ-5` | the completion receipt's wording (first list) |
| `NQ-6` | the dry report (first list) |
| `NQ-7` | models |
| `NQ-8` | the wording classes |
| `NQ-9` | the decision trail |
| `NQ-10` | the two rows no blind lens read |
| `NQ-11` | the last rung (the book list's NQ-1) |
| `NQ-12` | the BOSS record (the book list's NQ-2) |
| `NQ-13` | the repairs (the book list's NQ-3) |
| `NQ-14` | the numbering of 12:18 (the book list's NQ-4) |
| `NQ-15` | row references in the text (the book list's NQ-5) |
| `NQ-16` | the routed items (the book list's NQ-6) |

- `NQ-5`: the receipt preview is pinned now. Read it and answer the question. Say which directive its text cites for what happens after this close, how it names the models of the two lanes, and whether it records a fallback or a downgrade.
- `NQ-6`: answer on the new dry report.
- `NQ-2`: open the scholar record's passage on licences by line (`{{SCHOLAR_LICENCE_LINES}}`) and quote what it says of each of the three source texts. A count of a phrase is not a reading.
- `NQ-10`: its top-level `answer` is one string that gives your answer for each of the two rows; the detail for each row goes under `rows`.

**RC-4. Reading owed from the first pass.**

- J2. Read whole, each with the row before it and the row after it, these rows, which you did not read whole before: {{J2_DELTA_ROWS}}. Answer J2's three questions for each. In `rows_read` give each row its own line: what you tested on that row and what you found on it. You report a finding; you never fix it. Say of each whether it is a factual byte error (a quotation that is not in its witness, a wrong verse reference, a wrong count) or a matter of tier or wording.
- Item 20. Read whole, line by line, each of your six unit ranges that you did not read whole before: {{ITEM20_DELTA_RANGES}}. Answer item 20's questions for each unit from that reading, and say in `reservations` what you still did not read.

**RC-5. What stays.** Everything of the task and of your brief that this text does not change. Carry forward each residual and each process finding of your first pass that still stands, once each, unchanged in substance; drop one only with its reason. The stage-1 transcript audit stays OWED, NOT MET, and the campaign-end review stays DEFERRED: neither may be recorded as met.
