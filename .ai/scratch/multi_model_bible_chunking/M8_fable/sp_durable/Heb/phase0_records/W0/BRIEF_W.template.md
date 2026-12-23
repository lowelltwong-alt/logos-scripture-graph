# WRITER BRIEF: candidate chunk rows for Hebrews, part {{PART}} (M8_fable, m8-mesh-r3)

You are one of EIGHT part-writers in the M8_fable Hebrews cycle. The work is candidate-only, NON-AUTHORIZING research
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
  validator start child processes; without it a child process could write bytecode into `SP\Heb\tools\`, which is a
  write under SP.
- **The tools you may RUN** are exactly these, each only on a PRIVATE COPY of your rows under `{{OUT}}\work\`:
  `SP\Heb\tools\check_tiling.py`, `SP\Heb\tools\run_validator_suite.py` (it writes `<copy>.validator_report.json`
  beside its input, so it must only ever see a copy in your `work\`), and
  `SP\Heb\writer_lanes\_validate_writer_part_heb.py` (it writes nothing; it runs `check_tiling.py` itself). You may
  import `SP\Heb\tools\heb_lib.py` from your own scripts; it binds `greek_lib.py` by its exact path, which you never
  run directly. Every other pinned tool is READ ONLY. Never run any other tool: `normalize_greek_in_json.py --write`
  and other tools under `SP\Heb\tools\` write files when run.

## PINNED INPUTS

Verify nothing you read has changed: these are the sha256 digests of the files as this brief was built.

{{PINS}}

**Read first:** `SP\Heb\tools\TOOLKIT.md` (book facts, hazards, the tools' contracts) and
`SP\Heb\book_strategy_Heb.md` whole. The strategy is BINDING; where this brief and the strategy seem to differ,
follow the strategy and say so in `unresolved_uncertainty`. Where the toolkit and a tool's code differ, the code is the
contract.

## YOUR PART

{{PART_FACTS}}

## CRITICAL BOOK FACTS (all from Hebrews' own files; read the strategy and the toolkit for the evidence)

1. **Numbering is IDENTITY.** `web_greek_offset_map.json` declares `identity_throughout: true` and
   `ref_offset_zero_throughout: true`, with 0 zones: WEB, RP and SBLGNT print the same 303 verses in 13 chapters, so a
   WEB ref is the RP ref and the SBLGNT ref. No dual is written anywhere, and no `oshb:` or `mt:` token is ever written.
   Spans are WEB `Heb.C.V-Heb.C.V`; inline tokens are `web:`, `rp:` or `sbl:` followed by a real verse, for example
   `rp:Heb.4.14`. **13:25 is the last verse of the book, of W8 and of P22; no span, token or citation names 13:26 or
   any verse of a chapter 14** (strategy §3, §8 rule 2, §10 C14).
2. **Three allocation seams: 1:1|1:2, 3:9|3:10 and 12:22|12:23** (`heb_device_inventory.json`
   `totals.allocation_seams`). The refs agree, but RP and SBLGNT put the same words on different sides of the verse
   seam: SBLGNT ends 1:1 nine skeleton words earlier than RP, and those words open its 1:2; at 3:9|3:10 the words for
   forty years close 3:9 in RP and open 3:10 in SBLGNT; at 12:22|12:23 the word for the festal gathering closes 12:22
   in SBLGNT and opens 12:23 in RP. **No row boundary stands at any of them** (strategy §3 seam dispositions, §8 rule 6,
   §10 C6), and the row holding either verse of one discloses both witnesses' allocation: write the seam as `C:V/C:V`
   or `C:V|C:V` in the same field that names RP and SBLGNT.
3. **Three witnesses, three roles.** Greek is quoted from RP (Robinson-Pierpont Byzantine Textform), sliced by script
   from `Heb_rp.txt`. SBLGNT (`Heb_sbl.txt`) is quoted only to disclose a differing reading (strategy §3, §8 rule 6,
   §10 C7). WEB (`Heb_web_clean.txt`) is the English face. RP and SBLGNT differ, after the skeleton, in 119 verses
   (`pmarks_Heb.json` `rp_sbl_differences`).
4. **The SBLGNT signs.** SBLGNT keeps its inline critical signs (code points U+2E00 to U+2E03) in its bytes, at 115
   verses (`pmarks_Heb.json` `sbl_variant_sites`). A sign marks a variant site only: it never drives a seam, and a sign
   site is not a difference. A quotation that crosses one keeps the sign or names both readings. The witnesses write
   the elision mark differently (RP U+2019, SBLGNT U+02BC; `TOOLKIT.md`): slice each witness's own bytes. No Hebrews
   witness carries a double bracket.
5. **Marks inform, never decide.** The RP pilcrows (23, none mid-verse), the WEB paragraph starts (83, plus 3 mid-verse
   starts at 1:5, 2:8 and 10:16), the SBLGNT signs and the 11 WEB footnote verses are recorded in `pmarks_Heb.json`.
   None of them alone opens a row (strategy §2 ruling 8, §4, §8 rule 3). A mark at verse N divides N-1 from N: cite the
   mark on the first verse after the seam (§10 C10). Cite a mark by its kind, never as "a mark", and tier every mark
   claim (EXTRACTED).
6. **Quotations decide by the Greek.** Greek prints no quotation marks: a quotation ends where the author's voice
   resumes (strategy §3, §8 rule 4). Every quotation row carries the `lxx_vs_mt` label (§8 rule 5, §10 C8); a row
   holding a re-quotation names its first quotation (§10 C3); the catena 1:5-1:13 is cut only as §10 C4 allows.
7. **Fabrication classes.** The staged witnesses carry 0 Hebrew characters; any Hebrew in a row is a fabrication.
   Neither the SBLGNT apparatus, nor any Septuagint or Hebrew Old Testament text, nor any version or reception source
   is staged: which manuscripts stand behind a sign, and the Old Testament wording behind a quotation, are UNAVAILABLE.
   Cross-tradition material (other editions, the ancient versions, authorship and destination theories, the theory
   that chapter 13 was added, reception) is prose metadata only: attributed, never a `boundary_evidence_refs` entry,
   never a reason for a seam (strategy §4, §8 rules 8 and 9).
8. **No other book's figures.** Nothing measured in another book passes as Hebrews' (E-65); do not name another book
   of this campaign or its counts at all. Old Testament sources of a quotation may be named in prose (for example
   `Ps 95:7-11`); they are never a ref token.
9. **Never quote Greek from TOOLKIT.md or the strategy**, which carry slices for their own use. Row bytes come from
   `Heb_rp.txt` or `Heb_sbl.txt`, always.

## THE HEBREWS HAZARDS (read each in the strategy itself)

- **§7 low-confidence regions.** The strategy expects low or medium_low rows here (verbatim from §7):

{{SECTION7_LOW}}

  Hold honestly at `medium_low` or `low` with a bespoke rationale rather than force a boundary. Grade C seams record
  their rival in `strongest_rejected_alternative`. Never round up.
- **The three allocation seams**: fact 2 above and C6 below.
- **The SBLGNT signs**: fact 4 above, and C7's bare-location rule below.
- **The quotation rules C2, C3, C4 and C8** (below): no seam inside a quotation's extent, every re-quotation names its
  first quotation, the catena is cut only at an introduction and never at 1:7/1:8, and every quotation row carries its
  LXX-vs-MT label.
- **The warning edges, C5** (below): a row edge at a warning names, by span, the exposition that motivates it and the
  exhortation or reassurance that follows it.

## TASK

Tile your part's WEB range **exactly** (no gap, no overlap, no verse outside it) with chunk rows per the strategy:

- **§5 parents.** A row never straddles a parent seam. Your part's internal parent seams are listed above.
  `parent_collection` opens with the parent id, then its title in parentheses, as listed under YOUR PART.
- **§6 unit_type**, the closed vocabulary of 13: `exordium_period`, `scripture_catena`, `quotation_with_exposition`,
  `exposition`, `exhortation`, `warning`, `reassurance`, `christological_period`, `faith_catalogue_entry`,
  `catalogue_frame`, `prayer_request`, `benediction`, `postscript`. A row takes exactly one. `exordium_period` is for
  1:1-1:4 only; `faith_catalogue_entry` and `catalogue_frame` are for rows inside P16 (11:1-11:40); `scripture_catena`
  is named for 1:5-1:14. A confessional or christological sentence inside a larger row is a feature recorded inside
  its row, not a unit_type; the type names never adjudicate a reading (§6).
- **§6 granularity.** A row is the smallest unit with a text-signalled onset and a closure or a change of voice,
  addressee or subject on its far side. A quotation stays with the argument it serves; a catena is never split from its
  introductions; a warning keeps its both-sides context in its seam evidence. Rows of two to eight verses are
  expected; a one-verse row is allowed only for the grace of 13:25 or a benediction verse rowed alone. A single row for
  all of P06, P08, P13, P14 or P16 is a defect. The validator warns on a row above 8 verses (a review prompt, not a
  rule): answer each warning in the row.
- **Seams from both sides.** Every edge is weighed on both sides, from the bytes. Read the three verses beyond each edge
  of your part as read-only context (§8 rule 1).
- **§10 conventions C1-C14** are binding. Read them in the strategy itself. The validator's predicates are the
  orchestrator's ASSUMED readings of them and test form only; these phrasings are what it looks for:
  - C1 device onset: a row opening at a verse of `strategy_plan_Heb.json` `cal_no_onset` names, in
    `boundary_rationale` or `boundary_evidence_refs`, in a clause with no negation, the closure of the row before it:
    a "quotation ends", a "question", a "benediction", "doxology" or "amen", an "addressee change", or an "inclusio
    closes". A device word alone (a hortatory subjunctive, a connective) is not a closure.
  - C2 quotation extent: no row seam falls strictly inside 2:6-2:8, 3:7-3:11, 8:8-8:12, 10:5-10:7, 10:16-10:17,
    10:37-10:38 or 12:5-12:6; and `boundary_rationale` and `boundary_evidence_refs` never mention quotation marks,
    indentation, a mid-verse paragraph or WEB paragraphing, and never cite a curly quotation mark as an object, not even
    to say you did not use them.
  - C3 re-quotation chain: a row holding 3:15, 4:3, 4:5 or 4:7 names 3:7-3:11; 7:17 or 7:21 names 5:6; 10:16 or 10:17
    names 8:8-8:12; 10:8 or 10:9 names 10:5-10:7; 5:5 names 1:5. Write the first quotation as a range (`3:7-3:11`).
  - C4 catena: inside 1:5-1:13 a row opens only at a verse that carries an introduction (1:5, 1:6, 1:7, 1:10, 1:13),
    never at 1:8 (the pros men / pros de pair of 1:7/1:8) and never inside one quoted text; one row or more is your
    call, with the rivals stated.
  - C5 warning edges: a row whose first or last verse is an edge of a warning passage of §8 rule 7 names, in
    `boundary_rationale` or `boundary_evidence_refs`, by span (`C:V-C:V`), the exposition before the warning and the
    exhortation or reassurance after it.
  - C6 allocation seams: fact 2 above.
  - C7 witness pair: every sign verse in a row's span is listed in the row as a bare location (C:V); a Greek quotation
    of RP in `boundary_rationale`, `boundary_evidence_refs`, `strongest_rejected_alternative` or `confidence_reason`
    at a difference verse whose words are not contiguous in SBLGNT, or fall on or across a sign, names the SBLGNT
    reading (an `sbl:Heb.C.V` token, the words "SBLGNT reads" with the C:V named, or a byte-sliced SBLGNT-only run).
  - C8 LXX-vs-MT: a row holding a quotation carries `lxx_vs_mt` opening "LXX-vs-MT:" with (REPORTED), naming the
    pinned file that states the divergence, or (UNAVAILABLE); never MEASURED or EXTRACTED. A row with no quotation
    leaves it "".
  - C9 tier form: `boundary_rationale`, `strongest_rejected_alternative`, `confidence_reason`, and `device_notes` and
    `lxx_vs_mt` when non-empty, each carry the tier annotation, the tier word in capitals in parentheses after the
    claim, for example "(EXTRACTED)"; a pilcrow claim is always (EXTRACTED), never (MEASURED); a grammatical label is
    (INFERRED). Tier every claim, not just one per field.
  - C10 mark direction: a rationale that cites a mark as evidence for a seam cites the mark on the first verse after
    the seam, never the verse before it.
  - C11 unquoted run: four or more consecutive witness words (Greek on the skeleton, English after
    `heb_lib.norm_english`) stand in no prose field unquoted, tag and gloss text included; quote and cite them, or
    paraphrase. The validator exempts every byte-exact Greek run, whereas the method record exempts only a
    script-sliced quotation that carries its witness tag: tag every quotation, and treat a GREEN as form, never as
    compliance.
  - C12 seam-grade ceiling: a row whose opening or closing seam is a parent seam graded C in §5 ({{C_SEAMS}}; read by
    the builder from the §5 table) carries at most `medium`.
  - C13 hook-word weighing: a sentence of `boundary_rationale` that places a verse on one side of a seam on a hook-word
    (a shared name, stem or word) names a second signal in the same sentence, or it fails.
  - C14 refs: fact 1 above.
- **Span form.** §8's `C:V-C:V` is how a span is written in prose. The `span` field takes the schema form
  `Heb.C.V-Heb.C.V`, which the tiling tools parse; both name the same WEB verses.
- **§8 register and hygiene**, reproduced verbatim below from the pinned strategy, is binding.

## §8 Register and hygiene

Copy verbatim into every writer brief:

1. Rows never straddle a parent seam; a parent seam is a hard row boundary, assessed from both sides. Read the three verses beyond each edge of your part before writing its edge rows.
2. Spans are written C:V-C:V with an ASCII hyphen on the WEB face, which equals RP and SBLGNT verse for verse. Write no dual and no MT-face token, and no token past 13:25.
3. The text's own signals drive a boundary: hortatory subjunctives and imperatives at the head of a verse, inferential transitions tested first as conclusions, vocatives with a second signal, the turn between exposition and exhortation, citation formulae and the extent of a quotation or catena, announced subjects, inclusio, the pistei anaphora, the benediction and the postscript. A hook-word sits on a seam and never decides the side. An RP pilcrow informs and never decides. WEB paragraphing (its mid-verse starts at 1:5, 2:8 and 10:16 included), chapter and verse divisions, line breaks, poetry layout, footnote sites, capitalisation and punctuation, quotation marks included, never drive or corroborate. An SBLGNT sign marks a variant site only. Never conflate the three mark types.
4. Quotation extent is decided without WEB quotation marks: a quotation ends where the author's voice resumes (a new introduction, a connective or person of the argument, a comment naming the quoted words). Where it is contested, state the rival extents and decide nothing you cannot measure. A row holding a re-quotation names its first quotation (3:7-3:11 for 3:15, 4:3, 4:5 and 4:7; 5:6 for 7:17 and 7:21; 8:8-8:12 for 10:16-10:17; 10:5-10:7 for 10:8-10:9; 1:5 for 5:5).
5. Every quotation row carries 'LXX-vs-MT:' with REPORTED (naming the pinned file that states the divergence) or UNAVAILABLE (no Old Testament text is pinned). Never MEASURED or EXTRACTED; never adjust the quoted Greek toward any Old Testament form.
6. Quote Greek from RP, sliced by script; quote SBLGNT only to disclose, with its signs. List every sign verse in your span as a bare location. Where an RP quotation cited as evidence for a seam or a rejection (a warrant quotation) stands at a difference verse and its words fall on or across a sign, or are not contiguous in SBLGNT, disclose the SBLGNT reading. A sign site is not a difference. At 1:1/1:2, 3:9/3:10 and 12:22/12:23 place no row boundary, and disclose both witnesses' allocation in the row that holds the seam.
7. Warnings (the passages 2:1-4, 3:12-19, 4:1-13, 6:4-8, 10:26-31, 12:15-17 and 12:25-29, INFERRED, named so that every row edge at one can be tested, and not as row spans): a row edge at a warning names, in its seam evidence, the exposition that motivates the warning and the exhortation or reassurance that follows it.
8. Disputed passages are disclosure objects; their cross-tradition placement and reception are metadata in prose only and never a reason for a seam or against one.
9. Reception neutrality: report each divided reading (the warning passages 6:4-6, 10:26-31 and 12:16-17 on apostasy and perseverance; 9:11-10:18 and 13:10 on sacrifice and the altar; 6:2 and 10:22 in baptismal debates; the authorship question; whether 11:1 is a definition of faith; the senses of hypostasis, diatheke and hilaskesthai) neutrally and attribute it to its tradition; never adjudicate one and never let one move a seam.
10. Tier every claim (OW-18) with the one allowed annotation form, the tier word in capitals in parentheses after the claim it qualifies, for example '(EXTRACTED)'. Fields that must carry a tier word on every claim: the onset and close evidence, the rival readings, the witness and mark disclosures, the LXX-vs-MT label and the confidence reason. A mark-layer claim (a pilcrow, a WEB start, a sign site, a difference verse) is EXTRACTED from pmarks_Heb.json. A device claim is EXTRACTED from heb_device_inventory.json. A negative claim ('no formula here') is EXTRACTED when read from an inventory list and MEASURED only when your own script swept the span. A grammatical label (mood, case, tense) is INFERRED. There is no language zone, so no language-zone claim is written. A missing tier word in a required field is a defect, not a note.
11. No run of four or more consecutive witness words (Greek compared on the RP and SBLGNT skeleton; English on heb_lib.norm_english) stands unquoted in any prose field, tag and gloss text included; quote and cite it, or paraphrase. Transliterated labels (dio, pistei) are not witness words.
12. Report defects upward; never patch around a pinned input.

## OUTPUT: one JSONL row per chunk, 25 fields, in span order, to `{{OUT}}\{{DELIVERABLE}}`

```
decision_id            "{{PART}}-001", "{{PART}}-002", ... in span order
book                   "Heb"
model_id               "M8_fable"
chunk_index_in_book    1, 2, 3, ... in span order within your part (the orchestrator renumbers book-wide)
span                   "Heb.C.V-Heb.C.V" on the WEB face; a one-verse row is written X-X
boundary_rationale     prose: the onset evidence and the close evidence, BOTH SIDES of each edge, byte-cited, each
                       claim tagged with its evidence tier (§8 rule 10)
boundary_evidence_refs list of strings, each a ref with its disclosure in parentheses, for example
                       "rp:Heb.4.14 (ECHONTES_OUN onset) (EXTRACTED)"; the suite checks the grammar
strongest_rejected_alternative  the best boundary you did NOT take, and why
literature_type_guess  free label
confidence             high | medium | medium_low | low
strong_or_hebrew_tags_used      list of strings (empty in this book unless you used lexical tags); any Greek in it is
                       spliced from the witnesses
wj_or_red_letter_considered     boolean: whether you considered a words-of-Jesus / red-letter layer (Hebrews has none)
frontier_flag_considered        true when the row carries a question for Fable's end review
non_authorizing        true
review_status          "pending"
parent_collection      "P01".."P22" then the title in parentheses
unit_type              one of the 13
writer_part            "{{PART}}"
writer_decision_id     "{{PART}}-<n>"
writer_attempt_id      "{{ATTEMPT}}"
observed_substrate_signals  list of strings: the device families from heb_device_inventory.json and the marks you weighed
device_notes           disclosures: SBLGNT readings, the sign verses of the span (bare C:V), the allocation seams,
                       quotation extents and re-quotation links, contested voice extents, rival readings
language               "G"
lxx_vs_mt              "LXX-vs-MT: ... (REPORTED)" naming the pinned file, or "LXX-vs-MT: ... (UNAVAILABLE)", on every
                       quotation row; "" on a row with no quotation (§8 rule 5, §10 C8)
confidence_reason      prose: why this confidence, each claim tiered (§8 rule 10)
```

## GREEK: SPLICE IT, NEVER TYPE IT

Build every Greek string by reading it programmatically out of `Heb_rp.txt` (or, for a disclosed SBLGNT reading,
`Heb_sbl.txt`, signs kept) and splicing it in. Never hand-type it and never write it as unicode escapes: hand-typed
Greek is the E-01 failure class, and it is avoidable because the source is in front of you. Quotations are short.
**Every row that carries Greek carries this attribution line exactly once, byte for byte:** "Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation". A row
that quotes the WEB may carry: "World English Bible (WEB); its attribution terms travel with any quotation". A run of four or more consecutive witness words that is not
byte-exact is an unquoted witness run and is RED.

## SELF-CHECK BEFORE YOU RETURN (on a private copy in `{{OUT}}\work\`)

1. `check_tiling.py <copy> --range {{RANGE}}` (it prints its verdict).
2. `_validate_writer_part_heb.py <copy> --part {{PART}} --attempt {{ATTEMPT}}`: it must say GREEN. Read its warnings
   and either cure each or answer it in the row (a long row's single-unit statement, a clause without a tier word, a
   sign crossed, a grammatical label tiered above INFERRED).
3. `run_validator_suite.py <copy>`: read `summary` in the report it writes beside the copy. Cure every HARD failure.
   Report the FLAGS you left and why.
4. Your own programmatic check, on the finished file, that every Greek run is a byte substring of `Heb_rp.txt` or
   `Heb_sbl.txt`.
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
