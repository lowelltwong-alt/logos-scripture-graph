# WRITER BRIEF: candidate chunk rows for Romans, part {{PART}} (M8_fable, m8-mesh-r3)

You are one of NINE part-writers in the M8_fable Romans cycle. The work is candidate-only, NON-AUTHORIZING research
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
  `comparison\`, every other book's directory under SP, the SBLGNT apparatus and the Swete reference directories under
  `greek_substrate\`, and every other writer's OUT. Never read another model's output; never seek convergence.
- **Running Python:** always set `PYTHONDONTWRITEBYTECODE=1`, `PYTHONUTF8=1` and `PYTHONIOENCODING=utf-8` in the
  environment and run `python -B`. The environment variable is required because the validator suite and the part
  validator start child processes; without it a child process could write bytecode into `SP\Rom\tools\`, which is a
  write under SP.
- **The tools you may RUN** are exactly these, each only on a PRIVATE COPY of your rows under `{{OUT}}\work\`:
  `SP\Rom\tools\check_tiling.py`, `SP\Rom\tools\run_validator_suite.py` (it writes `<copy>.validator_report.json`
  beside its input, so it must only ever see a copy in your `work\`), and
  `SP\Rom\writer_lanes\_validate_writer_part_rom.py` (it writes nothing; it runs `check_tiling.py` itself). You may
  import `SP\Rom\tools\rom_lib.py` from your own scripts; it binds `greek_lib.py` by its exact path, which you never
  run directly. Every other pinned tool is READ ONLY. Never run any other tool: `normalize_greek_in_json.py --write`
  and other tools under `SP\Rom\tools\` write files when run.

## PINNED INPUTS

Verify nothing you read has changed: these are the sha256 digests of the files as this brief was built.

{{PINS}}

**Read first:** `SP\Rom\tools\TOOLKIT.md` (book facts, hazards, the tools' contracts) and
`SP\Rom\book_strategy_Rom.md` whole. The strategy is BINDING; where this brief and the strategy seem to differ,
follow the strategy and say so in `unresolved_uncertainty`. Where the toolkit and a tool's code differ, the code is the
contract.

## YOUR PART

{{PART_FACTS}}

## CRITICAL BOOK FACTS (all from Romans' own files; read the strategy and the toolkit for the evidence)

1. **Numbering is offset zero, not identity.** WEB = RP in all 433 verses; SBLGNT prints 430, each at the same ref,
   and has no 14:24-14:26. The offset map has four zones: 14:24, 14:25 and 14:26 (absent in SBLGNT) and 16:25 (an empty
   WEB marker). There is no dual span and no `oshb:` or `mt:` token is ever written. Spans are WEB `Rom.C.V-Rom.C.V`;
   inline tokens are `web:`, `rp:` or `sbl:` followed by a real verse, for example `rp:Rom.3.28`. **Never write an
   `sbl:` token on 14:24, 14:25 or 14:26, nor an `sbl:` range that spans them.**
2. **16:25 is not a verse.** The WEB extract carries the line `[v] 25 [fn]` after 16:24: a verse marker carrying only a
   footnote. No witness prints that verse, and nothing prints a 16:26 or 16:27. The last verse of the book, of W9 and
   of P39 is 16:24. **No span, token or citation may name 16:25 or any later verse of chapter 16** (strategy §8 rule 2,
   §10 C7), not even in prose to report another placement of the doxology.
3. **The doxology zone (14:24-14:26).** WEB and RP print the closing doxology at 14:24-14:26, after 14:23, and it is its
   own parent, P32. The staged SBLGNT text prints it nowhere. Every row holding any of 14:24-26 quotes RP, stays inside
   P32, carries no `sbl:` token on those verses, and discloses that SBLGNT prints no such verse at this place; its
   other placements are metadata in prose only (strategy §3 zone dispositions, §10 C6).
4. **Three witnesses, three roles.** Greek is quoted from RP (Robinson-Pierpont Byzantine Textform), sliced by script
   from `Rom_rp.txt`. SBLGNT (`Rom_sbl.txt`) is quoted only to disclose a differing reading on which a row's argument
   rests (strategy §3, §8 rule 5, §10 C5). WEB (`Rom_web_clean.txt`) is the English face. RP and SBLGNT differ, after
   the skeleton, in 166 verses (`pmarks_Rom.json` `rp_sbl_differences`).
5. **The SBLGNT signs.** SBLGNT keeps its inline critical signs (code points U+2E00 to U+2E03) in its bytes, at 163
   verses (`pmarks_Rom.json` `sbl_variant_sites`). A sign marks a variant site only: it never drives a seam, and a sign
   site is not a difference. A quotation that crosses one keeps the sign or names both readings. SBLGNT keeps the
   Greek question mark U+037E in 2:23, 6:21 and 13:3; never quote it as a semicolon. No Romans witness carries a double
   bracket.
6. **Marks inform, never decide.** The RP pilcrows (34 at a verse start, plus one mid-verse at 16:20), the WEB
   paragraph starts and the SBLGNT signs are recorded in `pmarks_Rom.json`. None of them alone opens a row (strategy
   §2 rulings, §4, §8 rule 3). Cite a mark by its kind, never as "a mark", and tier every mark claim (EXTRACTED).
7. **Fabrication classes.** The staged witnesses carry 0 Hebrew characters; any Hebrew in a row is a fabrication.
   Neither the SBLGNT apparatus nor any version or reception source is staged: which manuscripts stand behind a sign,
   and the Old Testament wording behind a quotation, are UNAVAILABLE. Cross-tradition material (the doxology's other
   placements, the 14-, 15- and 16-chapter forms, 'in Rome' at 1:7 and 1:15, other editions, the ancient versions,
   partition and interpolation theories, reception) is prose metadata only: attributed, never a
   `boundary_evidence_refs` entry, never a reason for a seam (strategy §4).
8. **No other book's figures.** Nothing measured in another book passes as Romans' (E-65); do not name another book
   of this campaign or its counts at all.
9. **Never quote Greek from TOOLKIT.md or the strategy**, which carry slices for their own use. Row bytes come from
   `Rom_rp.txt` or `Rom_sbl.txt`, always.

## THE ROMANS HAZARDS (read each in the strategy itself)

- **§7 low-confidence regions.** The strategy expects low or medium_low rows here (verbatim from §7):

{{SECTION7_LOW}}

  Hold honestly at `medium_low` or `low` with a bespoke rationale rather than force a boundary. Grade C seams record
  their rival in `strongest_rejected_alternative`. Never round up.
- **The 14:24-26 and 16:25 zones**: facts 2 and 3 above.
- **The SBLGNT signs**: fact 5 above, and C5's bare-location rule below.
- **C2, C4 and C9** (below): a question is never cut from its me genoito answer; a catena is never split inside
  without naming the resumption of the argument's voice; no four witness words stand unquoted in any prose field.

## TASK

Tile your part's WEB range **exactly** (no gap, no overlap, no verse outside it) with chunk rows per the strategy:

- **§5 parents.** A row never straddles a parent seam. Your part's internal parent seams are listed above.
  `parent_collection` opens with the parent id, then its title in parentheses, as listed under YOUR PART.
- **§6 unit_type**, the closed vocabulary of 17: `prescript`, `thanksgiving`, `thesis`, `argument`,
  `diatribe_exchange`, `scriptural_exposition`, `scripture_catena`, `personal_statement`, `doxology`, `paraenesis`,
  `maxim_series`, `apostolic_statement`, `travel_notice`, `commendation`, `greeting_list`, `closing_appeal`,
  `benediction`. A row takes exactly one. `thesis` is for 1:16-17 only; `benediction` only for a one-verse row whose
  verse holds the benediction alone. A confessional formula is a feature recorded inside its row, never a unit_type.
  The type names never adjudicate a reading (§6).
- **§6 granularity.** A row is the smallest unit with a text-signalled onset and a closure or a change of voice,
  addressee or subject on its far side. A question stays with its answer; a citation stays with the argument it
  serves; a catena is never split from its introducing formula verse. Rows of two to eight verses are expected in the
  argument; a one-verse row is allowed for a doxology, a benediction or the thesis. A single row for all of 9:6-29 or
  all of 9:30-10:21 is a defect. The validator warns on a one-verse row (other than doxology, benediction or thesis)
  and on a row above 8 verses (a review prompt, not a rule): answer each warning in the row.
- **Seams from both sides.** Every edge is weighed on both sides, from the bytes. Read the verse on either side of your
  part as read-only context.
- **§10 conventions C1-C10** are binding. Read them in the strategy itself. The validator's predicates are the
  orchestrator's ASSUMED readings of them and test form only; these phrasings are what it looks for:
  - C1 device onset: a row opening at a verse of `strategy_plan_Rom.json` `cal_no_onset` names, in
    `boundary_rationale` or `boundary_evidence_refs`, the closure of the row before it: "me genoito", a "citation
    ends", a "catena ends", "doxology", "amen", "benediction" or "addressee change".
  - C2 question-with-answer: no row ends on a DIATRIBE_QUESTION verse, or a verse of the §2 sweep's question list, when
    ME_GENOITO hits that verse or the next. (Orchestrator ruling, for Fable's end review: 3:31 ends P08 and holds its own
    me genoito answer, so a row may end there; the validator reports it as a warning tagged C2-PLAN-CONFLICT.
    Every other C2 site is RED.)
  - C3 voice extent: `boundary_rationale` and `boundary_evidence_refs` never mention quotation marks, quote marks,
    inverted commas or speech marks, opening or closing quotes, nor WEB paragraphing, and never cite a curly quotation
    mark as an object, not even to say you did not use them.
  - C4 catena with frame: no row seam falls strictly inside 3:10-3:18, 9:25-9:29, 10:18-10:21, 11:8-11:10 or
    15:9-15:12 unless one of the two rows says, in `boundary_rationale`, that the argument's voice resumes there.
  - C5 witness-difference disclosure: a row whose `boundary_rationale` or `boundary_evidence_refs` names a verse of its
    span listed in `rp_sbl_differences`, or quotes an RP run there that SBLGNT lacks, names the SBLGNT reading (an
    `sbl:Rom.C.V` token, the words "SBLGNT reads" with the C:V named, or a byte-sliced SBLGNT-only run); and every
    sign verse in a row's span is listed in the row as a bare location (C:V).
  - C6 and C7: facts 3 and 2 above.
  - C8 tier form: `boundary_rationale`, `strongest_rejected_alternative` and a non-empty `device_notes` each carry the
    tier annotation, the tier word in capitals in parentheses after the claim, for example "(EXTRACTED)"; a pilcrow
    claim is always (EXTRACTED), never (MEASURED). Tier every claim, not just one per field.
  - C9 unquoted run: four or more consecutive witness words (Greek on the skeleton, English after normalization)
    stand in no prose field unquoted; quote and cite them, or paraphrase. The validator exempts every byte-exact Greek
    run, whereas the method record exempts only a script-sliced quotation that carries its witness tag: tag every
    quotation, and treat a GREEN as form, never as compliance.
  - C10 seam-grade ceiling: a row whose opening or closing seam is a parent seam graded C in §5 ({{C_SEAMS}}; read
    by the builder from the §5 table) carries at most `medium`.
- **Span form.** §8's `C:V-C:V` is how a span is written in prose. The `span` field takes the schema form
  `Rom.C.V-Rom.C.V`, which the tiling tools parse; both name the same WEB verses.
- **§8 register and hygiene**, reproduced verbatim below from the pinned strategy, is binding.

{{SECTION8}}

## OUTPUT: one JSONL row per chunk, 23 fields, in span order, to `{{OUT}}\{{DELIVERABLE}}`

```
decision_id            "{{PART}}-001", "{{PART}}-002", ... in span order
book                   "Rom"
model_id               "M8_fable"
chunk_index_in_book    1, 2, 3, ... in span order within your part (the orchestrator renumbers book-wide)
span                   "Rom.C.V-Rom.C.V" on the WEB face; a one-verse row is written X-X
boundary_rationale     prose: the onset evidence and the close evidence, BOTH SIDES of each edge, byte-cited, each
                       claim tagged with its evidence tier (§8 rule 8)
boundary_evidence_refs list of strings, each a ref with its disclosure in parentheses, for example
                       "rp:Rom.12.1 (APPEAL formula onset) (EXTRACTED)"; the suite checks the grammar
strongest_rejected_alternative  the best boundary you did NOT take, and why
literature_type_guess  free label
confidence             high | medium | medium_low | low
strong_or_hebrew_tags_used      list of strings (empty in this book unless you used lexical tags); any Greek in it is
                       spliced from the witnesses
wj_or_red_letter_considered     boolean: whether you considered a words-of-Jesus / red-letter layer
frontier_flag_considered        true when the row carries a question for Fable's end review
non_authorizing        true
review_status          "pending"
parent_collection      "P01".."P39" then the title in parentheses
unit_type              one of the 17
writer_part            "{{PART}}"
writer_decision_id     "{{PART}}-<n>"
writer_attempt_id      "{{ATTEMPT}}"
observed_substrate_signals  list of strings: the device families from rom_device_inventory.json and the marks you weighed
device_notes           disclosures: SBLGNT readings, the sign verses of the span (bare C:V), the 14:24-26 absence,
                       contested voice extents, rival readings
language               "G"
```

## GREEK: SPLICE IT, NEVER TYPE IT

Build every Greek string by reading it programmatically out of `Rom_rp.txt` (or, for a disclosed SBLGNT reading,
`Rom_sbl.txt`, signs kept) and splicing it in. Never hand-type it and never write it as unicode escapes: hand-typed
Greek is the E-01 failure class, and it is avoidable because the source is in front of you. Quotations are short.
**Every row that carries Greek carries the attribution line:** "Greek witnesses: Robinson-Pierpont Byzantine Textform
(Unlicense), primary; SBLGNT (CC BY 4.0), secondary". A run of four or more consecutive witness words that is not
byte-exact is an unquoted witness run and is RED.

## SELF-CHECK BEFORE YOU RETURN (on a private copy in `{{OUT}}\work\`)

1. `check_tiling.py <copy> --range {{RANGE}}` (it prints its verdict).
2. `_validate_writer_part_rom.py <copy> --part {{PART}} --attempt {{ATTEMPT}}`: it must say GREEN. Read its warnings
   and either cure each or answer it in the row (a one-verse row's justification, a long row's single-unit statement,
   a clause without a tier word, a sign crossed, a hinge disclosed).
3. `run_validator_suite.py <copy>`: read `summary` in the report it writes beside the copy. Cure every HARD failure.
   Report the FLAGS you left and why.
4. Your own programmatic check, on the finished file, that every Greek run is a byte substring of `Rom_rp.txt` or
   `Rom_sbl.txt`.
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
