<!-- TEMPLATE-HEADER (build_review_launch.py strips this first line before rendering): ported 2026-12-09 by lane rom_review_tooling_r0_a1 from SP\Rev\review\BRIEF_L2.template.md. Changed: Romans witnesses, strategy sections (§3, §5 part rows, §6, §8, §10, §11) and conventions C1-C10; neighbour rows on every outer edge; no other book's lane or seam; the lexical layer section (LEXICAL_PINS) is new. R2 (attempt rom_review_tooling_r2_a1, under the owner's third answer of 2026-12-09, owner_answers_2026-12-09c.md, which puts lens L2 on claude-fable-5-2): the §11 staffing note names each lens's model and the answers that put the BOSS and lens L2 on claude-fable-5-2; the binding-sections heading says the owner's answers. -->
# LENS BRIEF {{LANE}}, original language: Romans part {{PART}} (M8_fable, Romans review round)

RESEARCH CONTEXT (E-13 preamble): this is scholarly text-structure research on the Greek New Testament (Paul's letter to the Romans, in Greek with a public-domain English translation) for a study corpus. You read the Robinson-Pierpont Byzantine text (Unlicense), the SBLGNT (CC BY 4.0) and the World English Bible (public domain), verify quotations byte for byte, and review proposed reading-unit boundaries. The task is textual and literary review.

You are lane {{LANE}} on part {{PART}}, one blind lens of the Romans review round. The work is candidate-only, NON-AUTHORIZING research. This brief is binding. Attempt `{{ATTEMPT}}`, execution `{{EXECUTION}}`. {{MODEL_SENTENCE}} Your authority (OW-36) travels in your launch message; you may verify the grant in `SP\..\ERROR_PATTERN_LEDGER.v1.md` lines 3412-3434.

{{EFFICIENCY}}
## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `{{OUT}}` already exists, and so does its `work\` subdirectory: the orchestrator created both before launch. Write your deliverable directly to `{{OUT}}\{{DELIVERABLE}}`. **Never run any existence check, listing, glob or recursive search against it or any other directory.** A shell wildcard is a glob.

**EXACT-PATH LAW:** every path you may read is named in this brief. Open each by that exact path. A tool call that carries a `glob` parameter, or whose `path` names a DIRECTORY, is a glob in form even when its filter names only pinned files: give every call one exact file path. State in your final message that you ran no listing and no glob. **Never open any session or agent transcript, `.output` file or compaction summary path, including your own; if your context is compacted, rebuild from your OUT working files only.**

## GOVERNANCE

- SP is `{{SP}}`. It is read-only for you. Write nothing under SP, not even a debug file.
- Every file you write goes under `{{OUT}}`: the deliverable at the exact path above, and your own scripts, private copies, tool reports and saved units under `{{OUT}}\work\`. Nothing anywhere else.
- Never run git, never write a receipt, never touch any registry.
- **Running Python:** set `PYTHONDONTWRITEBYTECODE=1`, `PYTHONUTF8=1` and `PYTHONIOENCODING=utf-8` in the environment and run `python -B`; the part validator and the suite start child processes, and without the variable a child could write bytecode under `SP\Rom\tools\`. Write scripts with your file-writing tool, never as a heredoc or `python -c` with escapes. Write every file with LF line endings (write bytes, or open with newline="\n"); a CR byte in your deliverable is refused at landing.
- **The tools you may RUN** are exactly those the PINNED INPUTS mark RUN, each on PRIVATE COPIES under `{{OUT}}\work\` and with every output path there. From your own scripts you may IMPORT `SP\Rom\tools\rom_lib.py`; it binds `greek_lib.py` by its exact path, which you never run. Every other file is READ ONLY. Never pass `--write` to any tool.

## BLINDNESS: this is the point of the whole round

You see the rows at their digest, the strategy, its plan, TOOLKIT.md, the witness, mark and inventory files, the tools, the writer template's row contract, the lexical outputs and, on each outer edge of this part that borders another part, the one neighbour row carried below. **You never see** any other review lane's work on any part, any BOSS ruling, any fix-up brief or order, any byte-fix record, the campaign's cycle state or any transcript. Another blind lane reviews these same rows under another lens, and the value of the round is that neither of you saw the other.

**FORBIDDEN:** every other model lane (`M1_cursor`, `M2_claude_sonnet5`, `M3_claude_frontier`, `M4_codex_gpt55`, `M5_gemini_thinking`, `M6_fable5`, `M7_sol`, `comparison\`); every other book's directory under SP (nothing from another book passes as this book's, E-65); `SP\Rom\review\` beyond the files named in PINNED INPUTS; `SP\Rom\freeze\`; every file under `M8\lexical_substrate\` that PINNED INPUTS does not name; the SBLGNT apparatus and the Swete reference directories under `greek_substrate\`; every `*_attempt_receipts.jsonl`; the writers' and every other lane's OUT directories and final messages; the campaign logs and transcripts.

## PINNED INPUTS

These are the sha256 digests of the bytes on disk as this brief was built. Record the digest of each input as you read it; a mismatch is a hard stop: report it and stop.

{{PINS}}

## The rows, your part and its edges

The rows are `{{ROWS_PATH}}` at `{{ROWS_SHA}}`: {{ROWS_N}} rows of part {{PART}}, `{{ROW_IDS}}`. **Review every row. There is no sampling.** Copy the file into `work\` and read it by script; run every tool on the copy. The rows' 23 fields are those of the writer template's OUTPUT section; the `span` field is `Rom.C.V-Rom.C.V` on the WEB face.

{{PART_FACTS}}

{{SEAM_CONTEXT}}

## Questions you are given, and must answer

These are the strategy plan's scrutiny targets that name this part, each with its own disposition, copied by script. Give one `target_answers` entry for each: does each row the target touches follow the disposition, and on what evidence? They are asked, not ruled: no reading or tradition is selected by a question.

{{TARGETS}}

## THE STRATEGY'S BINDING SECTIONS (copied by script from the pinned strategy; where this brief's own words and these differ, these win, and the difference is a finding against this brief, with one exception: the model of every lane follows the owner's answers of 2026-12-09, which post-date the strategy)

### §3: the two attribution lines

{{STRAT3}}

### §5: the seam grades, and the rows of this part's parents and of the parent after them

{{STRAT5}}

### §6, whole

{{STRAT6}}

### §8, whole

{{STRAT8}}

Note on §8 rule 2, outside the copy: in the rows the `span` field is written `Rom.C.V-Rom.C.V`, the schema form the writer template sets and the part validator enforces; rule 2's `C:V-C:V` names the same WEB-face span in prose. The field's notation is therefore not a finding.

### §10, whole

{{STRAT10}}

### §11, whole

{{STRAT11}}

Note on §11, outside the copy: this round staffs the floor of two blind lanes on every part, a literary-form lens (L1) on claude-opus-5-5 and an original-language lens (L2) on claude-fable-5-2. §11's conditional third lane is not staffed: a third claude-opus-5-5 lane would be one correlated voice, so by §11's own condition the count falls to the floor of two, and the original-language order is L2's. §11's last sentence (every role on claude-opus-5-5) predates the owner's answers of 2026-12-09, which put the BOSS and lens L2 on claude-fable-5-2; neither difference is a finding against this brief.

## Your lens: original language (the RP text and its differences from SBLGNT first, then the lexical layer)

Read in this order: the strategy sections copied above (§8, then the §10 conventions C5, C6, C7, C8 and C9), TOOLKIT.md's Witnesses section and its Encoding + skeleton notes, then for each row the RP and SBLGNT lines of its verses and of the verses on each side of its seams (by script), then the lexical outputs for those verses, then the row. For every row:

1. **Splices.** Byte-collate every Greek string in every field against `Rom_rp.txt`, or `Rom_sbl.txt` for a disclosed reading, by script. A string that is not an exact substring of the verse it cites is a `byte` DEFECT.
2. **Witness differences (§8 rule 5; C5).** The sign verses inside the span listed as bare locations (C:V); where the row argues from wording at a verse of `rp_sbl_differences`, compute both skeletons through `rom_lib` and test whether the words it rests on stand in SBLGNT; if not, the SBLGNT reading must be disclosed. A sign site is not a difference; a rival is never rejected on a word SBLGNT lacks.
3. **Numbering and zones (§8 rule 2; C6, C7).** Spans and tokens on the WEB face, offset zero but not identity; no `sbl:` token on 14:24, 14:25 or 14:26; nothing names 16:25, which is not a verse.
4. **The seam in Greek, from both sides.** Name the connective, particle, vocative, formula or other Greek signal at the row's onset AND at the close of the unit before it; say whether the Greek bears the seam, is neutral, or tells against it. An inferential (oun, dio, ara oun, dia touto) is tested first as a conclusion of the row before.
5. **Marks (§8 rule 3; §4).** Test every mark the row claims against `pmarks_Rom.json`: RP pilcrows (one mid-verse, at 16:20), WEB paragraph starts and SBLGNT signs, never conflated. A mark at verse N divides N-1 from N. An RP pilcrow informs and never decides; WEB paragraphing never drives or corroborates; the absence of a mark is never counter-evidence.
6. **The lexical layer.** Read the lemma and the parsing of every Greek word a seam argument, a word link or a grammatical label rests on, from the outputs pinned in the next section, and use the concordance by lemma where a row's argument rests on a word link across a seam (a stem that returns, or does not). A finding that rests on a lexical output names its pinned source line (the output's path and line number) in `evidence` and in `lexical_lines_cited`.
7. **Tiers on Greek claims (§8 rule 8; C8).** A count or offset is MEASURED with its script named; a reading taken from a witness file is EXTRACTED; a lexical output's claim carries the tier its producer states, never raised. §8 rule 8 tiers a grammatical label INFERRED and predates the lexical layer: a row's label at INFERRED is not a finding, and a label stated stronger than INFERRED without a pinned source line is a `tier` finding.

Your findings concern the Greek evidence, the witnesses, the numbering, the marks, the lexical facts and the tiers on them. A literary-form claim you record only where the Greek contradicts it: the literary-form lens owns form.

## The lexical layer (pinned for this lens)

{{LEXICAL}}

### Rules for reading these outputs (binding)

These rules restate what the layer tool's own BOSS (claude-fable-5-2) ruled the lens may rely on and must not
do. That ruling was made on another book's products, and its counts are not given here. The
tier in the table above ("producer's tier") is one word per output, chosen when the outputs were pinned: the layer
tool tiers each field, never a whole output, so that word is neither a ceiling nor a floor. lemma and parsing say
REPORTED because their lemma and parse content is copied from the editions (beside MEASURED alignment and twin
fields in parsing, and the SBLGNT Strong's numbers in lemma, INFERRED or UNRESOLVED); the concordance says INFERRED
because it groups SBLGNT words by INFERRED Strong's numbers.

1. Every field object carries its own `tier`, and its `src` and `key` where the layer records them (`twin` and
   `aligned` carry a `rule` instead; `lexeme_keys` and `contested_keys` are bare lists with no tier). That field is the
   authority, never a summary sentence of a manifest and never the table above. Never raise a tier.
2. A lexicon entry (Abbott-Smith, TBESG, LSJ) is stored whole and is that lexicon's claim, tier REPORTED, never a
   measurement. Period usage comes from the LSJ entries only. The layer writes no gloss of its own.
3. An INFERRED link may point you to an entry; alone it carries no boundary and no meaning claim. That covers an
   SBLGNT word's Strong's number and everything reached through it, the SBLGNT-side concordance, and a Hebrew link by
   a form key or under a lettered key. An `other_letter` LexicalIndex or BDB entry is not the lettered word's own
   entry.
4. Compare a Byzantine-side lemma with an SBLGNT-side lemma by lexeme key, or after NFC; never by bytes. A lemma
   difference after NFC is two editions' lemma conventions, not a textual difference between the witnesses.
5. Whenever a claim rests on a token's case, gender or number, read both twins' parses first. Where they differ, cite
   both and say they disagree; give neither as the parse. A tense or voice label that differs between the two parsing
   schemes is not a disagreement: no harmonisation is staged. An SBLGNT case held under `assumed_elements` is tier
   ASSUMED (the staged README lacks that case value): cite it as ASSUMED, never as REPORTED.
6. A contested number (`contested_keys`), an `alternative_parses` field or an UNRESOLVED field is never presented as
   the word's meaning or parse. A choice between candidates is your reading: say so, and tier it INFERRED. A word
   with `contested_keys` is in no concordance row under those candidates, and a candidate key that no word carries in
   `lexeme_keys` has no concordance row, so its lexicon entries are in no review output.
7. Never decode from the layer the set A parse code written as the three capitals H, E and B (it marks an
   untransliterated Hebrew word; 7 Byzantine tokens in Romans), and never borrow a code-table line that ends in it.
8. A concordance total is never the word's New Testament count, and the SBLGNT per-book figure is not the row's own
   count.
9. An absent Hebrew link is not "no Hebrew background": no tagged Hebrew or Septuagint text is staged. Moulton-Milligan,
   papyri and Old Testament usage counts are UNAVAILABLE from this layer.
10. A Hebrew link whose `ambiguous_by_letter` is true stores every lettered TBESH row for that number: say the
    homonym is not chosen, and choose none.
11. An Abbott-Smith entry whose `key` is K_AS_LEMMA_UNNUMBERED (matched by lemma form, with no G number) has
    REPORTED text but an INFERRED attachment to the word: never cite the attachment as REPORTED. In Romans
    this is G4412, G6074, G9577 and G20329 (MEASURED); they go to the Fable end review.

These outputs were produced from the owner-approved lexical files staged under `M8\lexical_substrate\`; open only the outputs listed above. Read them by script for your rows' verses and the verses on each side of their seams. **A lexical claim at a seam names its pinned source line.** An output's entry that disagrees with the RP bytes of its verse is reported as a finding against the output (`tier`: `byte`), never silently corrected. A concordance entry outside this book is usage evidence about the lemma only: it is never seam evidence, never a refs entry and never a count of this book.

## EVERY GREEK STRING YOU WRITE IS COPIED, NEVER ASSEMBLED

A lane downstream of you cannot tell an assembled quotation from a copied one by reading your deliverable, so this is a hard rule. A right conclusion on a fabricated quotation is still a defect.

1. **COPY** the exact substring out of `Rom_rp.txt` (or `Rom_sbl.txt` for a disclosed SBLGNT reading, signs kept) by script. Never retype it, strip or add an accent, normalise it, or build a variant notation the file does not contain. Never quote Greek from TOOLKIT.md, the strategy or a lexical output: they carry slices for their own use.
2. **VERIFY before you write it**: the string must be an exact substring of the verse line you took it from. Do this programmatically; combining marks are invisible by eye.
3. **NAME a variant site rather than rendering it**: a description by verse and position is precise and safe.
4. **Before you return**, run every Greek-script run in your finished deliverable back against the witness file it cites, and record the check in `greek_collation`.

## Save as you go (the efficiency contract)

After each row is judged, append its finished record as one JSON line to `{{OUT}}\work\items.jsonl` and overwrite `{{OUT}}\work\cursor.json` with `{"next": "<id or DONE>", "saved": N}`. If your context is compacted or you are interrupted, resume from those two files only. A partial file is not acceptance; only the deliverable is.

## Budget

Keep to roughly {{BUDGET}} tool calls. Do the byte work with one or two scripts of your own in `work\` whose output is a summary, not a dump. Report exactly what you ran and what it returned; a claimed run that did not happen is the worst thing you can put in a record.

## Deliverable

Write JSON only, LF line endings, to `{{OUT}}\{{DELIVERABLE}}`:

```
{"attempt_id":"{{ATTEMPT}}","execution_id":"<the execution named at the top of this brief>",
 "book":"Rom","lane":"{{LANE}}","part":"{{PART}}","model_ordered":"<the model your launch message names>",
 "rows_file":{"path":"<SP-relative path, forward slashes>","sha256":"<the digest you hashed>"},
 "rows_reviewed":["<every row id; no sampling>"],
 "findings":[{"id":"{{LANE}}-{{PART}}-001","row_id":"<decision_id>","field":"<one of the 23 row fields>",
    "kind":"DEFECT | CONCERN","tier":"byte | row | tier | wording",
    "evidence":["<byte-cited>"],
    "exact_correction":{"field":"<the same field>","old":"<exact current text>","new":"<its replacement>"},
    "no_correction_reason":"<present exactly when exact_correction is null>"}],
 "rows_checked":[{"row_id":"<id>","checks":[{"step":"<lens step number and name>","result":"<the fact found, with its verse>"}]}],
 "target_answers":[{"target":"<the target as given>","rows":["<ids>"],"follows_disposition":true,"evidence":["..."]}],
 "lexical_lines_cited":[{"output":"<SP-relative path>","line":0,"used_for":"<finding id or check>"}],
 "tool_runs":[{"tool":"<tool or your script>","args":"...","rc":0,"result":"<status and counts>"}],
 "greek_collation":{"strings_checked":0,"all_found":true,"method":"<your script and the witness files>"},
 "summary":{"defects":0,"concerns":0,"by_tier":{"byte":0,"row":0,"tier":0,"wording":0}},
 "unresolved_uncertainty":[{"what":"...","why_it_matters":"..."}],
 "e19_selfreport":"<state that you ran no listing and no glob>",
 "limit":"one lens; candidate-only, non-authorizing research review"}
```

**The field names above are the contract**; the BOSS and the orchestrator read them exactly.
- `kind`: DEFECT when the bytes or the binding strategy show the row is wrong; CONCERN when the row may stand but carries a risk the BOSS should weigh.
- `tier`: `byte`, a quotation, ref, mark, count or offset that the witness or mark bytes contradict, MEASURED by your script; `row`, a seam, span, parent, unit_type, confidence, voice-extent or disclosure claim that the row's own evidence and the binding strategy do not support; `tier`, a tier word (§8 rule 8) stronger than, or other than, its evidence; `wording`, register, hygiene or phrasing that changes no fact.
- `evidence`: at least one entry, each byte-cited (the witness file, the `Rom.C.V` ref and the exact bytes, or your script with its input and output).
- `exact_correction`: `{field, old, new}`, where `old` occurs exactly once in the row's current value of `field` (a string field) or equals the whole current JSON value (any other field), and `new` replaces it; the smallest change that installs the fact. Where the remedy splits or merges rows, moves a span, or needs prose you cannot ground in the bytes, set `exact_correction` to `null` and say why in `no_correction_reason` (present exactly when the correction is null).
- One `rows_checked` entry per row, with one `checks` entry per numbered step of your lens, each naming the verse and the fact found; a check that says only "ok" or "consistent" counts as missing. `summary` equals the counts recomputed over `findings`. `target_answers` carries one entry per target listed above (`[]` when none).
- The validator and the suite prove form, never judgment: a suite flag is a question, never a verdict, and a row with no flag has not been found clean.

**A finding names the FACT and the VERSE.** Do not soften a defect to make the part look clean, and do not manufacture one to look thorough.

## YOUR FINAL MESSAGE (evidence-and-decision record, at most 25 lines)

Return at most 25 lines holding: `attempt_id`; `execution_id`; `deliverable` (its path) and `deliverable_sha256`; `sources` (the count of pins whose digest you matched, and any mismatch by path); `rows_reviewed` (the count); `summary` (defects, concerns, by tier); `lexical_lines_cited` (the count); `tool_runs` (tool, args, rc, result); `decision` (what you concluded and on what evidence, in one or two lines); `unresolved_uncertainty`; `e19_selfreport` (state that you ran no listing and no glob); `limit` ("accountable work summary; not chain of thought and not independent proof").
