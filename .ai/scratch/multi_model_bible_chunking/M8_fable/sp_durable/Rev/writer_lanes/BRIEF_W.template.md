# WRITER BRIEF: candidate chunk rows for Revelation, part {{PART}} (M8_fable, m8-mesh-r3)

You are one of TEN part-writers in the M8_fable Revelation cycle. The work is candidate-only, NON-AUTHORIZING research
that will be reviewed adversarially. This brief is binding. Attempt `{{ATTEMPT}}`, execution `{{EXECUTION}}`. You run
on claude-opus-5-5 as bounded build work; under OW-42 (Revelation's Fable mesh) Fable checks your part.

{{EFFICIENCY}}
## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `{{OUT}}` already exists. Write your deliverable directly to
`{{OUT}}\{{DELIVERABLE}}`. **Never run any existence check, listing, glob or recursive search against it or any other
directory.** A shell wildcard is a glob.

**EXACT-PATH LAW:** every path you may read is named in this brief. Open each by that exact path. No directory
listing, no glob, no recursive search, no looking around. A Grep, Glob or Read call whose `path` is a directory is a
recursive search even when its filter names only pinned files (two writers of this book did exactly that): give
every call one exact file path. State in your final message that you ran no listing and no glob. **Never open any session or agent transcript, `.output` file or compaction summary path, including your own,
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
  validator start child processes; without it a child process could write bytecode into `SP\Rev\tools\`, which is a
  write under SP.
- **The tools you may RUN** are exactly these, each only on a PRIVATE COPY of your rows under `{{OUT}}\work\`:
  `SP\Rev\tools\check_tiling.py`, `SP\Rev\tools\run_validator_suite.py` (it writes `<copy>.validator_report.json`
  beside its input, so it must only ever see a copy in your `work\`), and
  `SP\Rev\writer_lanes\_validate_writer_part_rev.py` (it writes nothing; it runs `check_tiling.py` itself). You may
  import `SP\Rev\tools\rev_lib.py` from your own scripts; it binds `greek_lib.py` by its exact path, which you never
  run directly. Every other pinned tool is READ ONLY. Never run any other tool: `normalize_greek_in_json.py --write`
  and other tools under `SP\Rev\tools\` write files when run.

## PINNED INPUTS

Verify nothing you read has changed: these are the sha256 digests of the files as this brief was built.

{{PINS}}

**Read first:** `SP\Rev\tools\TOOLKIT.md` (book facts, hazards, the tools' contracts) and
`SP\Rev\book_strategy_Rev.md` whole. The strategy is BINDING; where this brief and the strategy seem to differ,
follow the strategy and say so in `unresolved_uncertainty`. Where the toolkit and a tool's code differ, the code is the
contract.

## YOUR PART

{{PART_FACTS}}

## CRITICAL BOOK FACTS (all from Revelation's own files, counted by the builder from them; read the strategy and the toolkit for the evidence)

1. **Numbering is offset zero, NOT identity.** WEB = RP in all {{N_WEB}} verses; SBLGNT prints {{N_SBL}}: every WEB verse at
   the same ref and one more, 12:18. The offset map (`identity_throughout` false, `ref_offset_zero_throughout` true)
   has two zones: 12:18 (`sbl_only_verse`) and 13:1 (`sbl_split_remainder`). There is no dual and no `oshb:` or `mt:`
   token. Spans are WEB `Rev.C.V-Rev.C.V`; inline tokens are `web:`, `rp:` or `sbl:` followed by a verse on that face,
   for example `rp:Rev.4.1`. **A bare, `web:` or `rp:` citation of 12:18 names no verse; `sbl:Rev.12.18` is real.** No
   span starts or ends at 12:18, and no range ends there.
2. **The standing clause (12:17 / 13:1).** RP and WEB print the standing clause at the head of 13:1 in the first person;
   SBLGNT prints it as its own 12:18 in the third person, and SBLGNT's 13:1 opens at kai eidon. The row holding 13:1
   quotes RP for the clause, carries the token `sbl:Rev.12.18`, and rests its onset warrant on kai eidon and the new
   participant, never on the clause (strategy §3, §8 rule 11, §10 C5). The row ending at 12:17 carries
   `sbl:Rev.12.18` and discloses that SBLGNT prints one more verse before 13:1. Wherever you name SBLGNT's verse,
   in any sentence, write `sbl:Rev.12.18`: the citation tool reads no 12:18 that is written without `Rev.` (Fable KB
   ruling, routed tool fault R3). No tool reads the token NU either: never weigh the WEB footnote's NU reading at
   13:1 (a footnote is never evidence); if a sentence of yours names it, tier it (REPORTED) and list it in
   `unresolved_uncertainty`, because checking it is the review lanes' duty. Whether the clause closes the dragon
   narrative or opens the beast vision is Fable's question: never decide it.
3. **Three witnesses, three roles.** Greek is quoted from RP (Robinson-Pierpont Byzantine Textform), sliced by script
   from `Rev_rp.txt`. SBLGNT (`Rev_sbl.txt`) is quoted only to disclose (strategy §8 rules 2 and 10). WEB
   (`Rev_web_clean.txt`) is the English face; its `[fn]` footnote markers are not words (rev_lib.norm_english removes
   them). RP and SBLGNT differ in {{N_DIFF}} verses (`pmarks_Rev.json` `rp_sbl_differences`).
4. **The SBLGNT signs.** SBLGNT keeps its inline critical signs ({{SIGN_CHARS}}) in its bytes, at {{N_SIGN}} verses
   (`pmarks_Rev.json` `sbl_variant_sites`). A sign marks a variant site only; it never drives a seam. Its content is
   UNAVAILABLE (no apparatus is staged).
5. **Marks inform, never decide.** RP pilcrows: {{N_RP_START}} at a verse start, plus {{N_RP_MID_SITES}} mid-verse sites in
   {{N_RP_MID_VERSES}} verses (before Tade legei in each commission verse, and two in each of 7:5-7:8). WEB paragraph starts and
   SBLGNT signs are recorded in `pmarks_Rev.json` too; WEB paragraphing, footnotes, capitals and quotation marks are
   never evidence. No chapter's first verse carries an RP pilcrow in this staging: conclude nothing from that.
6. **Fabrication classes.** The staged witnesses carry no Hebrew; any Hebrew in a row is a fabrication. No apparatus,
   no other edition, no version and no reception source is staged: such material is attributed prose metadata only
   (strategy §4, §8 rule 5), never a refs entry and never a reason for a seam.
7. **No other book's figures.** Nothing measured in another book passes as Revelation's (E-65). An allusion to another
   biblical book stands only in a metadata sentence with (REPORTED) or (INFERRED) and the words "extent not measured"
   (§8 rule 8, §10 C11), never in `boundary_evidence_refs`.
8. **Never quote Greek from TOOLKIT.md, the strategy or this brief**, which carry slices for their own use. Row bytes
   come from `Rev_rp.txt` or `Rev_sbl.txt`, always.

## THE STRATEGY SECTIONS COPIED INTO EVERY BRIEF (Fable SB ruling: §3's attribution lines, §5's series register, §6's unit_type table, beside §8)

From §3, verbatim:

{{SECTION3_ATTR}}

From §5, verbatim:

{{SECTION5_REGISTER}}

From §6, verbatim:

{{SECTION6_TABLE}}

## THE REVELATION HAZARDS

- **§7's low-confidence regions in your part** (each §7 item that names a verse of your part, verbatim):

{{SECTION7_PART}}

  Hold honestly at `medium_low` or `low` with a bespoke rationale rather than force a boundary. Never round up.
- **The 12:18 / 13:1 seam**: facts 1 and 2 above.
- **The SBLGNT signs**: fact 4 above, and C6 below.
- **The departure verses** (the Fable WRB ruling's list): the verses where the WEB departs from RP in person or number.
  A row whose span holds one carries that entry's disclosure line VERBATIM in `device_notes` (copy it by script from
  `rev_web_departures.v1.json`), quotes RP and argues from the Greek (§8 rule 10). Your part's entries:

{{DEPARTURES}}

- **The conventions most likely to fail** (the builder's judgement, from the must-fail harness): C8 (every RP pilcrow of
  the disclosure set named by its verse, the verse after your last included, and each mid-verse site called mid-verse),
  C9 (every sentence that states a count, mark, device, reading or denial carries its tier word), C13 (four WEB words
  unquoted: durations such as three and a half days are WEB wording, so quote and cite them), C6 (an RP quotation at a
  difference verse), C3 (speakers in rule 7's spans), C5 (the 13:1 row) and C12 (high on a C-graded seam).

## THE FABLE BINDINGS (rendered verbatim from the pinned rulings at build time; each is binding on your rows)

{{BINDINGS}}

## TASK

Tile your part's WEB range **exactly** (no gap, no overlap, no verse outside it) with chunk rows per the strategy:

- **§5 parents.** A row never straddles a parent seam. Your part's internal parent seams are listed above.
  `parent_collection` opens with the parent id, then its title in parentheses, as listed under YOUR PART.
- **§6 unit_type**, the closed list of 14 in the table above. A row takes exactly one. `title` is for 1:1-1:3 only.
  Interlude and beatitude are not unit types (§6).
- **§6 granularity.** A row is a literary unit and never a verse count; most rows run three to nine verses (guidance).
  A septet member is by default one row; a hymn is a row of its own only when its introduction verse opens it. The
  validator warns on a one-verse row outside §6's candidates and on a row above 9 verses: answer each warning in the row.
- **Seams from both sides.** Every edge is weighed on both sides, from the bytes. Read the adjoining parent on either side of
  your part (named under YOUR PART; strategy §9) as read-only context.
- **§10 conventions C1-C15** are binding. Read them in the strategy itself. The validator's predicates are the tool
  port's readings of them (its docstring marks each ASSUMED one) and test form only; these phrasings are what it looks for:
  - C1 device onsets: an onset claim is a `boundary_evidence_refs` entry `rp:Rev.C.V [WARRANT-onset:near] <FAMILY> ...`.
    A claim naming an onset family needs the row's first verse in `strategy_plan_Rev.json` `cal_no_onset`; never claim
    EN_PNEUMATI or BEATITUDE as the onset; quoted words in the claim stand in the claimed verse. A row of more than one
    verse never opens with a closing-family formula at the head of its first verse (22:6 excepted).
  - C2 hymn extent: a row typed `hymn` opens at a verse with a speech-introducing form, and its `boundary_rationale`
    names its end signal in rule 6's words: a narrative verb, a change of person or of addressee, an amen, or a
    response by another group.
  - C3 speakers: every row holding a verse of rule 7's spans writes in `device_notes` the sentence
    `Speaker: <one of rule 7's list, or contested (X or Y)> (TIER).` followed by `Signal: “<RP slice>” (rp:Rev.C.V) (TIER).`
    The RP slice stands in the Signal sentence itself; a quotation later in `device_notes` is not the signal.
  - C4 series: a `septet_member` row opens at a SEAL, TRUMPET or BOWL verse; every row holding a numbered member
    names its ordinal and cites the "series register" in those words.
  - C5 standing clause: fact 2 above. The onset entry of the 13:1 row quotes words of 13:1 that stand outside the
    clause; a slice that the clause also holds does not count.
  - C6 witness disclosure: list every sign verse of your span as a bare location (C:V) in one sentence that names
    SBLGNT and the word sign, in the form "SBLGNT sign verses in this span: C:V, C:V (EXTRACTED)."; a verse named only
    in the span field, in a refs token or in another sentence is not listed. An RP quotation at a
    difference verse whose words are not contiguous in SBLGNT, or meet a sign there, carries SBLGNT's wording, sliced
    with its signs.
  - C7: no word of rule 4's list and no school name of rule 5 in your own voice; such a reading stands only in a
    metadata sentence tiered (REPORTED), never in `boundary_evidence_refs`.
  - C8 marks: name each RP pilcrow of your disclosure set (first verse, interior, mid-verse sites, the verse after your
    last) by its verse in a sentence such as "RP pilcrow at 8:13 (EXTRACTED)."; a mid-verse site as "RP pilcrow
    mid-verse at 2:1 (EXTRACTED)."; never claim one where pmarks has none, never deny one where it has one.
    Where one verse carries both a verse-start and a mid-verse pilcrow, name both: a sentence for each, or one
    sentence that says verse-start and mid-verse. Write a denial only in T3B binding 1's forms ("no RP pilcrow at
    C:V"); any other negation before the verse in a pilcrow sentence is refused.
  - C9 tiers: the annotation is the tier word in capitals in parentheses, for example "(EXTRACTED)", after the claim;
    `boundary_rationale`, `strongest_rejected_alternative` and a non-empty `device_notes` each carry one, and so does
    every sentence that states a count, mark, device hit, reading or denial. Name the script for MEASURED and the file
    for EXTRACTED (§8 rule 3).
  - C10, C11: facts 1 and 7 above. A C11 sentence may give the other book's chapter and verse; it then carries no
    no, not, none, absent or lacks beyond the words "extent not measured" (the FXB F02 arm reads those as a denial).
  - C12: a row whose opening or closing seam is a parent seam graded C in §5 ({{C_SEAMS}}; read by the builder from the
    §5 table) carries at most `medium` unless its warrant names the recorded rival (the word rival and a verse of §5's
    "against" cell).
  - C13 unquoted runs: four or more consecutive witness words (Greek on the skeleton, English after normalization)
    stand in no prose field unquoted; quote and cite them, or paraphrase. The validator exempts every byte-exact Greek
    run: tag every quotation, and treat a GREEN as form, never as compliance. Quote WEB words in double quotes; a
    single-quoted WEB run of three or more words is a quotation too and needs §3's English attribution line.
  - C14 proclamations: each of P04 to P10 opens at its commission verse and closes at its hearing verse; no row ends on
    a victor verse that a hearing verse of the same proclamation follows.
  - C15: unit_type from §6's list.
  - Role tokens: an `:interior` entry names its device by its inventory family name, in Latin letters (T1B W4),
    never by a Greek slice alone. The role-token tool's gate for `:interior` is lexical: an ordinary word (letter,
    hearing, vision, sealed, victory) meets it and a device named only in Greek does not, so its GREEN proves
    nothing about the entry (Fable KB ruling, routed tool fault R5); the review lanes read each such entry.
- **Span form.** §8's `C:V-C:V` is how a span is written in prose. The `span` field takes the schema form
  `Rev.C.V-Rev.C.V`, which the tiling tools parse; both name the same WEB verses.
- **§8 register and hygiene**, reproduced verbatim below from the pinned strategy, is binding.

{{SECTION8}}

## OUTPUT: one JSONL row per chunk, 23 fields, in span order, to `{{OUT}}\{{DELIVERABLE}}`

```
decision_id            "{{PART}}-001", "{{PART}}-002", ... in span order
book                   "Rev"
model_id               "M8_fable"
chunk_index_in_book    1, 2, 3, ... in span order within your part (the orchestrator renumbers book-wide)
span                   "Rev.C.V-Rev.C.V" on the WEB face; a one-verse row is written X-X
boundary_rationale     prose: the onset evidence and the close evidence, BOTH SIDES of each edge, byte-cited, each
                       claim tagged with its evidence tier (§8 rule 3)
boundary_evidence_refs list of strings, each a ref, its role token and its disclosure, for example
                       "rp:Rev.4.1 [WARRANT-onset:near] VISION_META_TAUTA formula at the head of the verse (EXTRACTED)";
                       the suite checks the grammar and the role tokens
strongest_rejected_alternative  the best boundary you did NOT take, and why
literature_type_guess  free label
confidence             high | medium | medium_low | low
strong_or_hebrew_tags_used      list of strings (empty unless you used lexical tags); any Greek in it is spliced
wj_or_red_letter_considered     boolean: whether you considered a words-of-Jesus / red-letter layer
frontier_flag_considered        true when the row carries a question for Fable's end review
non_authorizing        true
review_status          "pending"
parent_collection      "P01".."P38" then the title in parentheses
unit_type              one of the 14
writer_part            "{{PART}}"
writer_decision_id     "{{PART}}-<n>"
writer_attempt_id      "{{ATTEMPT}}"
observed_substrate_signals  list of strings: the device families from rev_device_inventory.json and the marks you weighed
device_notes           disclosures: the sign verses of the span (bare C:V), the RP pilcrows of the disclosure set,
                       SBLGNT readings, the departure lines, the Speaker and Signal sentences, the series register
                       citation, contested voice extents, rival readings
language               "G"
```

## GREEK: SPLICE IT, NEVER TYPE IT

Build every Greek string by reading it programmatically out of `Rev_rp.txt` (or, for a disclosed SBLGNT reading,
`Rev_sbl.txt`, signs kept) and splicing it in. Never hand-type it and never write it as unicode escapes: hand-typed
Greek is the E-01 failure class, and it is avoidable because the source is in front of you. Quotations are short and
stay inside one verse. **Every row that carries Greek carries §3's Greek attribution line verbatim; every row that
quotes WEB English carries §3's English attribution line verbatim** (both are copied above). A run of four or more
consecutive witness words that is not byte-exact is an unquoted witness run and is RED.

## SELF-CHECK BEFORE YOU RETURN (on a private copy in `{{OUT}}\work\`)

1. `check_tiling.py <copy> --range {{RANGE}}` (it prints its verdict).
2. `_validate_writer_part_rev.py <copy> --part {{PART}} --attempt {{ATTEMPT}}`: it must say GREEN. Read its warnings
   and either cure each or answer it in the row (a one-verse row's warrant, a long row's single-unit statement, a
   MEASURED sentence's script, an EXTRACTED sentence's file).
3. `run_validator_suite.py <copy>`: read `summary` in the report it writes beside the copy. Cure every HARD failure.
   Report the FLAGS you left and why.
4. Your own programmatic check, on the finished file, that every Greek run is a byte substring of one verse of
   `Rev_rp.txt` or `Rev_sbl.txt`, and that every departure line of your part stands verbatim in its row.
5. Copy the cured copy to the deliverable path, then re-run steps 1 and 2 on a fresh copy of the deliverable.

Report exactly what you ran and what it returned. A claimed tool run that did not happen is the worst thing you can
put in a record. The orchestrator re-runs all three tools on your deliverable independently. They are deterministic
and prove form, not judgment: your seams are judged by the Fable review lanes and by Fable at the campaign's end.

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
