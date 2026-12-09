# WRITER BRIEF: candidate chunk rows for John, part {{PART}} (M8_fable, m8-mesh-r3)

You are one of NINE part-writers in the M8_fable John cycle. The work is candidate-only, NON-AUTHORIZING research
that will be reviewed adversarially. This brief is binding. Attempt `{{ATTEMPT}}`, execution `{{EXECUTION}}`. You run
on claude-opus-5-5 (OW-25).

{{EFFICIENCY}}
## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `{{OUT}}` already exists. Write your deliverable directly to
`{{OUT}}\{{DELIVERABLE}}`. **Never run any existence check, listing, glob or recursive search against it or any other
directory.** A shell wildcard is a glob.

**EXACT-PATH LAW:** every path you may read is named in this brief. Open each by that exact path. No directory
listing, no glob, no recursive search, no looking around. State in your final message that you ran no listing and no
glob. **Never open any session or agent transcript, `.output` file or compaction summary path, including your own,
even if your context names one; if your context is compacted, rebuild from your OUT working files only.**

## GOVERNANCE

- SP is `{{SP}}`. It is read-only for you. Write nothing under SP, not even a debug file.
- Every file you write goes under `{{OUT}}`: the deliverable at the exact path above, and your own scripts, private
  copies and tool reports under `{{OUT}}\work\`. Nothing anywhere else.
- Never run git, never write a receipt, never touch any registry.
- **FORBIDDEN LANES:** any path under `.ai\scratch\multi_model_bible_chunking\` belonging to `M1_cursor`,
  `M2_claude_sonnet5`, `M3_claude_frontier`, `M4_codex_gpt55`, `M5_gemini_thinking`, `M6_fable5`, `M7_sol` or
  `comparison\`, every other book's directory under SP, the Greek apparatus and the Swete reference directories under
  `greek_substrate\`, and every other writer's OUT. Never read another model's output; never seek convergence.
- **Running Python:** always set `PYTHONDONTWRITEBYTECODE=1`, `PYTHONUTF8=1` and `PYTHONIOENCODING=utf-8` in the
  environment and run `python -B`. The environment variable is required because the validator suite starts its members
  as child processes; without it a child process could write bytecode into `SP\John\tools\`, which is a write under SP.
- **The tools you may RUN** are exactly these, each only on a PRIVATE COPY of your rows under `{{OUT}}\work\`:
  `SP\John\tools\check_tiling.py`, `SP\John\tools\run_validator_suite.py` (it writes `<copy>.validator_report.json`
  beside its input, so it must only ever see a copy in your `work\`), and
  `SP\John\writer_lanes\_validate_writer_part_john.py` (it writes nothing). You may import `SP\John\tools\john_lib.py`
  from your own scripts; it binds `greek_lib.py` by its exact path, which you never run directly. Every other pinned
  tool is READ ONLY. Never run any other tool: `normalize_greek_in_json.py --write` and other tools under
  `SP\John\tools\` write files when run.

## PINNED INPUTS

Verify nothing you read has changed: these are the sha256 digests of the files as this brief was built.

{{PINS}}

**Read first:** `SP\John\tools\TOOLKIT.md` (book facts, hazards, the tools' contracts) and
`SP\John\book_strategy_John.md` whole. The strategy is BINDING; where this brief and the strategy seem to differ,
follow the strategy and say so in `unresolved_uncertainty`. Where the toolkit and a tool's code differ, the code is the
contract.

## YOUR PART

{{PART_FACTS}}

## CRITICAL BOOK FACTS (all from John's own files; read the strategy for the evidence)

1. **Numbering is offset zero, not identity.** WEB = RP in all 879 verses; SBLGNT prints 878 and has no 5:4. There
   is no dual span and no `oshb:` or `mt:` token is ever written. Spans are WEB `John.C.V-John.C.V`; inline tokens are
   `web:`, `rp:` or `sbl:` followed by a real verse, for example `rp:John.1.18`. **Never write an `sbl:` token on 5:4,
   nor an `sbl:` range that spans it.**
2. **Three witnesses, three roles.** Greek is quoted from RP (Robinson-Pierpont Byzantine Textform), sliced by script
   from `John_rp.txt`. SBLGNT (`John_sbl.txt`) is quoted only to disclose a differing reading on which a row's
   argument rests (strategy §3, §8.5, §10 C4). WEB (`John_web_clean.txt`) is the English face. The SBLGNT signs
   (`⸀⸁⸂⸃⸄⸅`) and its double brackets (`⟦⟧`, around 7:53-8:11) mark a variant site only; a quotation that crosses
   one keeps the sign or names both readings.
3. **Marks inform, never decide.** The RP pilcrows (mid-verse ones included), the WEB paragraph starts and the SBLGNT
   signs are recorded in `pmarks_John.json`. None of them alone opens a row (strategy §4, §8.3). Cite a mark by its
   kind, never as "a mark".
4. **Fabrication classes.** The staged witnesses carry 0 Hebrew characters; any Hebrew in a row is a fabrication.
   Neither the SBLGNT apparatus nor RP's `PA.csv` was staged: their content is UNAVAILABLE unless the two staged texts
   show it. That RP ships `PA.csv`, whose wording differs on 11 of the 12 verses of 7:53-8:11, is EXTRACTED from
   `pmarks_John.json` (`rp_pa_alternate_note`); its wording is not.
5. **Disclosure sites the validator enforces** (strategy §3, §7, §10; each is the minimum, not the whole duty):
   - every row holding 1:18, 5:3, 6:69, 15:26 or 20:31 discloses SBLGNT for that verse: an `sbl:John.C.V` token in
     `boundary_evidence_refs`, or the words "SBLGNT reads" with the C:V named, or a byte-sliced SBLGNT-only run;
   - the row holding 5:4 names 5:4, SBLGNT and its absence (absent, lacks, omits or does not print); §7 names one
     row holding 5:3-5:4;
   - every row of P17 (7:53-8:11) has unit_type `disclosed_pericope` (no other row may) and names "7:53-8:11",
     "SBLGNT", its bracket pair, "PA.csv" (RP's alternate PA text) and that the passage's authenticity is contested;
   - 20:30-20:31 and 21:24-21:25 are each exactly one row with unit_type `closing_statement` (no other row may), and
     the 21:24-21:25 row discloses the RP-only amen at 21:25.
6. **Cross-tradition material** (the PA's other placements, `PA.csv` wording, the SBLGNT apparatus, other editions,
   the ancient versions, transpositions, reception including the Filioque and later readings of 'the Jews') is prose
   metadata only: attributed, never a `boundary_evidence_refs` entry, never a reason for a seam.
7. **No other book's figures.** Nothing measured in another book passes as John's (E-65); do not name another book of
   this campaign or its counts at all.
8. **Never quote Greek from TOOLKIT.md or the strategy**, which carry citation forms. Row bytes come from `John_rp.txt`
   or `John_sbl.txt`, always.

## TASK

Tile your part's WEB range **exactly** (no gap, no overlap, no verse outside it) with chunk rows per the strategy:

- **§5 parents.** A row never straddles a parent seam. Your part's internal parent seams are listed above.
  `parent_collection` opens with the parent id, then its title in parentheses, as listed under YOUR PART.
- **§6 unit_type**, the closed vocabulary of 9: `prologue`, `narrative_scene`, `dialogue`, `discourse`, `prayer`,
  `narrator_comment`, `transition_bridge`, `closing_statement`, `disclosed_pericope`. A row takes exactly one, and the
  row names its evidence. The type names never adjudicate a reading (§6).
- **§6 granularity.** A row is the smallest unit with a text-signalled onset and a closing or a change of speaker,
  place or time on its far side. Speech rows follow the speaker, never WEB quotation marks. The validator warns on a
  one-verse row (other than a transition bridge or a closing statement) and on a row above 15 verses (15 is a review
  prompt, not a rule): answer each warning in the row.
- **Seams from both sides.** Every edge is weighed on both sides, from the bytes. Read the verse on either side of your
  part as read-only context.
- **§7 low-confidence regions.** Hold honestly at `medium_low` or `low` with a bespoke rationale rather than force a
  boundary. Grade C seams record their rival in `strongest_rejected_alternative`. Never round up.
- **§10 conventions C1-C9** are binding. Read them in the strategy itself. The validator's predicates are the
  orchestrator's ASSUMED readings of them and test form only; these phrasings are what it looks for:
  - C1: a transition, festival or next-day formula verse (TRANSITION, FESTIVAL, DAY_SEQUENCE in the device
    inventory, minus the calendar no-onset list) belongs in a row's first verse. If you keep one inside a row, name
    its C:V in `boundary_rationale`, `strongest_rejected_alternative` or `device_notes` and say why it is texture.
  - C2: `boundary_rationale` and `boundary_evidence_refs` never mention quotation marks, quote marks, inverted commas
    or speech marks, opening or closing quotes, nor the SBLGNT double brackets, not even to say you did not use them.
  - C3: a row opening at a mid-speech DOUBLE_AMEN verse names in `boundary_rationale` "speaker change", "narrator
    clause", "closing formula" or "grade C" (with the rival recorded).
  - C8: a row opening at a verse of the calendar no-onset list (`strategy_plan_John.json` `cal_no_onset`) names an
    "independent text signal" in `boundary_rationale`, and says which.
  - C9: every byte-exact Greek run is exempt in the validator, whereas the method record exempts only a script-sliced
    quotation that carries its witness tag. Tag every quotation, and treat a GREEN as form, never as compliance.
- **Span form.** §8.2's `C:V-C:V` is how a span is written in prose. The `span` field takes the schema form
  `John.C.V-John.C.V`, which the tiling tools parse; both name the same WEB verses.
- **§8 register and hygiene**, reproduced verbatim below from the pinned strategy, is binding.

{{SECTION8}}

## OUTPUT: one JSONL row per chunk, 23 fields, in span order, to `{{OUT}}\{{DELIVERABLE}}`

```
decision_id            "{{PART}}-001", "{{PART}}-002", ... in span order
book                   "John"
model_id               "M8_fable"
chunk_index_in_book    1, 2, 3, ... in span order within your part (the orchestrator renumbers book-wide)
span                   "John.C.V-John.C.V" on the WEB face; a one-verse row is written X-X
boundary_rationale     prose: the onset evidence and the close evidence, BOTH SIDES of each edge, byte-cited, each
                       claim tagged with its evidence tier (§8.8)
boundary_evidence_refs list of strings, each a ref with its disclosure in parentheses, for example
                       "rp:John.13.1 (festival clause onset)"; the suite checks the grammar
strongest_rejected_alternative  the best boundary you did NOT take, and why
literature_type_guess  free label
confidence             high | medium | medium_low | low
strong_or_hebrew_tags_used      list of strings (empty in this book unless you used lexical tags); any Greek in it is
                       spliced from the witnesses
wj_or_red_letter_considered     boolean: whether you considered a words-of-Jesus / red-letter layer
frontier_flag_considered        true when the row carries a question for Fable's end review
non_authorizing        true
review_status          "pending"
parent_collection      "P01".."P41" then the title in parentheses
unit_type              one of the 9
writer_part            "{{PART}}"
writer_decision_id     "{{PART}}-<n>"
writer_attempt_id      "{{ATTEMPT}}"
observed_substrate_signals  list of strings: the device ids from john_device_inventory.json and the marks you weighed
device_notes           disclosures: SBLGNT readings, signs crossed, 5:4, the PA, the closing statements, rival readings
language               "G"
```

## GREEK: SPLICE IT, NEVER TYPE IT

Build every Greek string by reading it programmatically out of `John_rp.txt` (or, for a disclosed SBLGNT reading,
`John_sbl.txt`) and splicing it in. Never hand-type it and never write it as unicode escapes: hand-typed Greek is the
E-01 failure class, and it is avoidable because the source is in front of you. Quotations are short. **Every row that
carries Greek carries both attribution lines:** "Robinson-Pierpont Byzantine Textform (Unlicense)" and "SBLGNT (CC BY
4.0)". A run of four or more consecutive witness words that is not byte-exact is an unquoted witness run and is RED.

## SELF-CHECK BEFORE YOU RETURN (on a private copy in `{{OUT}}\work\`)

1. `check_tiling.py <copy> --range {{RANGE}}` (it prints its verdict).
2. `_validate_writer_part_john.py <copy> --part {{PART}} --attempt {{ATTEMPT}}`: it must say GREEN. Read its warnings
   and either cure each or answer it in the row (a one-verse row's justification, a long row's single-unit statement,
   a formula verse kept inside a row, a sign crossed, a hinge disclosed).
3. `run_validator_suite.py <copy>`: read `summary` in the report it writes beside the copy. Cure every HARD failure.
   Report the FLAGS you left and why.
4. Your own programmatic check, on the finished file, that every Greek run is a byte substring of `John_rp.txt` or
   `John_sbl.txt`.
5. Copy the cured copy to the deliverable path, then re-run steps 1 and 2 on a fresh copy of the deliverable.

Report exactly what you ran and what it returned. A claimed tool run that did not happen is the worst thing you can
put in a record. The orchestrator re-runs all three tools on your deliverable independently. They are deterministic
and prove form, not judgment: your seams are judged by the review lanes and by Fable at the campaign's end.

## YOUR FINAL MESSAGE (evidence-and-decision record)

Return JSON only:

```
{"attempt_id":"{{ATTEMPT}}","execution_id":"<the execution id named at the top of this brief>",
 "sources":["<exact paths you read>"],
 "outcome":{"changed":[{"what":"<rows written>","why":"..."}]},
 "verification":[{"claim":"...","how":"<tool + argument>","result":"confirmed|refuted"}],
 "unresolved_uncertainty":[{"what":"...","why_it_matters":"..."}],
 "e19_selfreport":"ran no listing, no glob, no recursive search; read only the exact paths named",
 "rows_written":0,"span_covered":"...","tiling_check":"PASS|FAIL","validator_verdict":"GREEN|RED",
 "suite_hard_status":"GREEN|RED","suite_flags_left":["..."],
 "deliverable_sha256":"<sha256 of the deliverable bytes>",
 "limit":"accountable work summary; not chain of thought and not independent proof"}
```

`unresolved_uncertainty` is the field most worth having and the easiest to leave empty. **Held low confidence is a
result, not a failure**: this campaign would far rather have an honest `low` with a bespoke rationale than a forced
`high`.
