# WRITER BRIEF: candidate chunk rows for Acts, part {{PART}} (M8_fable, m8-mesh-r3)

LANE-MODEL: claude-opus-5-5

You are one of TWELVE part-writers in the M8_fable Acts cycle. The work is candidate-only, NON-AUTHORIZING research
that will be reviewed adversarially. This brief is binding. Attempt `{{ATTEMPT}}`, execution `{{EXECUTION}}`. You run
on claude-opus-5-5, a recorded grader_fallback (OW-25).

{{EFFICIENCY}}EFFICIENCY-OUT: {{OUT}}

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
- **Running Python:** run every script in this one way, with forward slashes in the paths:
  `bash C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Acts/writer_lanes/run_py.sh FILE.py [arguments]`.
  The runner sets the environment (UTF-8, and no bytecode, which would be a write under SP). It takes a script file only:
  one of yours in `{{OUT}}\work\`, or one of the tools named below. If it refuses, nothing ran; correct the command and go on.
  **Never type `python` in a command yourself.** An inline program is `python -c`, `python -` with a heredoc, or a pipe
  into python. If you type one all the same, look at what it did. If it held no program text, or if it never ran, name it
  under `slips` in your final message and go on. If it ran any code, that is a hard stop: stop and report it.
  **End each command at its last useful step.** Put no filler behind it: no `true`, no bare `echo`, no empty call. Two
  writers of this book had to stop over a filler Python call typed at the end of a long command.
- **The tools you may RUN** are exactly these, each only on a PRIVATE COPY of your rows under `{{OUT}}\work\`:
  `SP\Acts\tools\check_tiling.py`, `SP\Acts\tools\run_validator_suite.py` (it writes `<copy>.validator_report.json`
  beside its input, so it must only ever see a copy in your `work\`), and
  `SP\Acts\writer_lanes\_validate_writer_part_acts.py` (it writes nothing; it runs `check_tiling.py` itself). You may
  import `SP\Acts\tools\acts_lib.py` from your own scripts; it binds `greek_lib.py` by its exact path, which you never
  run directly. You may also run `SP\Acts\lexical\lexical_layer.py`, in place and not as a copy: its `verse` and
  `lemma` commands only, as the original-language section below says.
  You may also run `SP\Acts\p0_scripts\check_signs_and_forms_acts.py`, in place, with two arguments: the SP path and a
  copy of your rows. It writes nothing. Every other pinned tool is READ ONLY. Never run any other tool: `normalize_greek_in_json.py --write`
  and other tools under `SP\Acts\tools\` write files when run.

## PINNED INPUTS

Verify nothing you read has changed: these are the sha256 digests of the files as this brief was built.

{{PINS}}

**Read first:** `SP\Acts\tools\TOOLKIT.md` (book facts, hazards, the tools' contracts), then
`SP\Acts\book_strategy_Acts.md` whole. The strategy is BINDING; where this brief and the strategy seem to differ,
follow the strategy and say so in `unresolved_uncertainty`. Where the toolkit and a tool's code differ, the code is the
contract.

## YOUR PART

{{PART_FACTS}}

## CRITICAL BOOK FACTS (all from the Acts files; read the strategy and the toolkit for the evidence)

1. **Numbering is offset zero, not identity.** `web_greek_offset_map.json` declares `ref_offset_zero_throughout: true`
   and `identity_throughout: false`. WEB prints 1004 verses, RP 1005 (it adds 24:7 from its separate file ACT24.csv,
   merged by greek_lib), SBLGNT 1002. A WEB ref is the RP ref, and the SBLGNT ref wherever SBLGNT prints the verse
   under that number. No dual span is written, and no `oshb:` or `mt:` token. Spans are WEB `Acts.C.V-Acts.C.V`;
   inline tokens are `web:`, `rp:` or `sbl:` followed by a verse that face prints, for example `rp:Acts.6.8`.
2. **The zones** (nine entries over seven verses; the plan's `zone_dispositions` give each one's handling):
   - 8:37 and 15:34: no staged witness prints them; the WEB file keeps the line `[v] N [fn]`. **No row names them,
     not even in prose**; a span or range may run across them (8:36-8:38), never start or end on them.
   - 24:7: printed by RP only from its separate file; SBLGNT has no such verse; WEB keeps a marker line. No `web:` or
     `sbl:` token names it. A row running across it quotes RP 24:7, names the separate file, and says SBLGNT prints
     no 24:7.
   - 24:6 and 24:8: RP's separate file prints its own text of them, which is not staged: a row holding either names
     the separate file and marks that text [UNAVAILABLE].
   - 28:29: RP and WEB print it, SBLGNT does not: no `sbl:` token names it, and a row holding it says SBLGNT prints no
     28:29.
   - 19:41: SBLGNT prints its words at the end of its 19:40. No `sbl:` token names 19:41; a row holding it says, in
     one clause, that SBLGNT prints the words of 19:41 in its 19:40. **19:40 and 19:41 always share one row.**
3. **Three witnesses, three roles.** Greek is quoted from RP (Robinson-Pierpont Byzantine Textform), sliced by script
   from `Acts_rp.txt`. SBLGNT (`Acts_sbl.txt`) is quoted only to disclose. WEB (`Acts_web_clean.txt`) is the English
   face. RP and SBLGNT differ, after the skeleton, in 689 verses (`pmarks_Acts.json` `rp_sbl_differences`).
4. **The SBLGNT signs.** SBLGNT keeps its inline critical signs in its bytes, at 677 verses (`pmarks_Acts.json`
   `sbl_variant_sites`). A sign marks a variant site only, and a sign site is not a difference. A quotation that
   crosses one keeps the sign or names both readings. Every sign verse inside a row's span is named in the row as a
   bare location. **Say that a sign stands "on", "over", "around" or "before" a word only if you have looked at the
   verse in `Acts_sbl.txt` and that word stands there.** The single signs belong to the one word after them; the paired
   signs belong to the words between them. At 4:34 the sign is on the verb "was", so "4:34 on need" is false. If you
   mean the scene, say so: "at 4:34, in the verse about need". If you name only some of a verse's signs, say so.
5. **Marks inform, never decide.** RP pilcrows (100 at a verse start, 10 mid-verse), WEB paragraph starts (271, plus
   22 mid-verse) and WEB footnote sites (60 verses) are recorded in `pmarks_Acts.json`. The RP layer is silent at
   every chapter's first verse, so its silence there is never evidence (C14). Each layer marks a paragraph's FIRST
   verse (C13).
6. **Fabrication classes.** The staged witnesses carry no Hebrew; any Hebrew in a row is a fabrication. Neither the
   SBLGNT apparatus, nor any version, Western witness, Septuagint text, reception source, nor ACT24.csv's own 24:6 and
   24:8 is staged: claims about them are REPORTED or UNAVAILABLE, in prose only (strategy §4). What a church, tradition or
   school teaches is left out (C15).
7. **No other book's figures.** Nothing measured in another book passes as this book's (E-65). The Luke 24 overlap
   and any other book named by the strategy are metadata in prose, never evidence. **One exception (OW-45):** in
   `device_notes` you may cite where another New Testament book uses the same Greek word, as the layer's `lemma`
   command prints it, to show the word's sense. Write that book's name in full, with the verse, tiered `[REPORTED]`.
   It never decides a seam, gives Acts a figure, or leans on how another book was chunked. The part validator may
   warn "not an Acts verse" or "(E-65)" for such a citation: list the warning in your report and leave the
   citation. It fails any 8:37 or 15:34, which it reads as Acts' two unprinted verses: when the other
   book's verse has one of those numbers, name the passage in words instead.
8. **Never quote Greek from TOOLKIT.md or the strategy**, which carry slices for their own use. Row bytes come from
   `Acts_rp.txt` or `Acts_sbl.txt`, always.

## THE ACTS HAZARDS (read each in the strategy itself)

- **§7 low-confidence regions**, verbatim from the pinned strategy:

{{SECTION7}}

  Hold honestly at `medium_low` or `low` with a bespoke rationale rather than force a boundary. Never round up.
- **The zones** (fact 2) and **the SBLGNT signs** (fact 4).
- **The arms that need a reader as well as a form check**: C5 (retold accounts) and C15 (disputed readings) are
  reviewer reading by §10's own words; C12's run lengths are ASSUMED until calibrated; C9's shift list is lane A2's
  measured list until a Phase 0 file pins it; C3 and C4 are defaults a row may depart from only with stated evidence.

## THE ORIGINAL-LANGUAGE LAYER (owner directive OW-45, binding on this book)

The owner ordered that the campaign read the Greek words themselves: their grammar, the range of their meaning, how
they were used, and how the Bible itself uses them, so that Scripture interprets Scripture. `SP\Acts\lexical` holds
that layer for Acts, built on both Greek witnesses. You run two commands, in place; both only print:

- the runner with `SP\Acts\lexical\lexical_layer.py verse --book Acts 6.8`: every word of the verse in RP and in
  SBLGNT, with its lemma, Strong's number, parsing and gloss;
- the runner with `SP\Acts\lexical\lexical_layer.py lemma --book Acts G1096`: one word's lexicon entry and every
  place it occurs, in Acts first and then in the New Testament.

Never run `build` or `--selftest`. The output is long: have a script of yours run the command for many verses or words
at once, save the output under `{{OUT}}\work\` and print only the lines you need.

What you owe each row:
- Run `verse` on the row's first verse and on the verse after its last. Read the words that carry the edge: the main
  verb and its form, the connective, a change of subject, person or place.
- Run `lemma` before a warrant, a rival or a `device_notes` sentence leans on what a Greek word means or on its
  recurrence. Read how Scripture uses the word before you lean on a one-word gloss.
- List the Strong's numbers you looked up for the row in `strong_or_hebrew_tags_used`, all of them and no others (a bare
  number there never counts as repeated wording), and put `lexical_layer.py` in `provenance`.

Tiers (OW-18, OW-45, C10). The layer prints a tier beside each fact, and it never raises a reading's tier. Each link's own
printed tier is the authority over any summary:
- an occurrence count it prints as MEASURED is `[MEASURED]`; say which witness it counts;
- that a word stands in one named verse, in Acts or in another book, rests on the edition's own numbering: `[REPORTED]`;
- a lemma, a parsing, a gloss or an entry it prints as REPORTED is `[REPORTED]`, with the lexicon named for a gloss or an
  entry;
- an SBLGNT word's Strong's number, and any entry or gloss reached through it, is `[INFERRED]`; so is every reading YOU
  draw from usage or grammar, and a grammatical label of your own, not copied from the layer;
- what it prints as ASSUMED, UNRESOLVED or contested is written as that in words, with `[ASSUMED]` or `[UNAVAILABLE]`, or
  left out. The vocative case of 124 SBLGNT words is the layer's own assumption `[ASSUMED]`.

Form. The tier stands alone in its brackets, and the file name goes in `provenance`, never in prose. These pass:
"The verb «ἐποιησάμην» (rp:Acts.1.1) is tagged aorist middle indicative [REPORTED]." and "G1096 occurs 126 times in RP's
Acts [MEASURED]." These fail the part validator: "[REPORTED: lexical_layer.py]", "(REPORTED)", and the file named in a
sentence. The examples show the form only. Word your own differently from them and from each other, because the first
parts turned them into stock phrases; each figure in your rows comes from your own run of the command.

What the layer cannot carry (from Fable's ruling on it, binding here; the figures are Acts', MEASURED):
- **Counts in Acts.** Cite `rp occurrences`. Cite `sbl occurrences` only for a word with no `sbl contested` words: 45
  lemmas have them, and G2411 (the temple) prints an SBLGNT count of 0 beside 25 contested words, while RP counts
  25. Never conclude from counts that the two texts differ; compare the texts.
- **New Testament totals** belong to one edition and are never "the word's New Testament count". Ignore the `NT set B`
  line, its total and its zero alike. No New Testament total goes into a row (fact 7).
- **Case, gender, number, person or mood.** Before a claim rests on one, read the word in BOTH witnesses. The two
  editions parse an identical form differently at 23 word pairs, in these verses: 1:8, 2:25, 3:15, 5:4, 5:9, 7:3, 7:38, 8:7, 10:2, 11:28, 15:18, 17:11, 17:26,
  18:5, 21:33, 23:29, 24:14, 24:16, 25:24, 26:29, 26:31.
  There, cite both parsings, say they disagree and choose neither (the owner's lens rule). If one of your seams leans on
  such a word, say so in `boundary_rationale`, set `frontier_flag_considered` true, and list the verse in your final
  message under `end_review`. A different tense or voice label is only the two schemes' naming.
- **"Comparative" on a code ending in -K** is an error in the source table the layer copies: it stands on 18 RP words fused with the word for
  "and", such as «κἀκεῖθεν» (7:4) and «κἀγὼ» (10:26). None is a comparative; say it joins "and" to the next word.
- **A lemma that differs** between the witnesses is an editor's convention, never a textual difference.
- **An INFERRED link** may point you to an entry. Alone it carries no boundary and no claim about meaning. A contested
  number or an UNRESOLVED field is never the word's meaning.
- **24:7 has no word data.** RP prints its 13 words only in a separate file, which has no parsed copy, so the layer marks
  each one UNRESOLVED. A row that leans on a word there says the data is missing `[UNAVAILABLE]`; any parsing or sense you
  give for it is your own `[INFERRED]`. One word each at 5:15 and 24:5 has a parse code the layer has no key for: do not
  decode it.
- **An Abbott-Smith entry whose header reads `key K_AS_LEMMA_UNNUMBERED`** was joined to the word by spelling alone. The
  layer prints REPORTED, which covers the entry's text only: that it belongs to this word is `[INFERRED]`. Say so, or
  leave the entry out.
- **A gloss is the named lexicon's claim.** For how a word was used in its own time, LSJ is the only staged source.
  Papyri and Old Testament usage counts are UNAVAILABLE.
- **No Hebrew link printed** does not mean "no Hebrew background". A Hebrew link marked `ambiguous_by_letter` names a
  number that several Hebrew words share: say the word is not chosen, and pick none. An entry marked `aug_relation
  other_letter` belongs to a different Hebrew word. Name a Hebrew word by its Strong's number only, and never copy
  Hebrew into a row (fact 6).

Limits:
- The witnesses are still the text: splice every Greek string from them, never from the layer.
- A fact you know from general background, such as geography, custom or history, with no source named in the sentence, is
  `[ASSUMED]`.

## THE REASONS MUST BE REAL (the owner's order, 2026-12-14)

In the owner's words: "make sure those reason are real and easy to find. not thin check the box answers". Someone who was
not here must see from the row alone why the boundary stands, what nearly won, and how to tell if you were wrong. A reason
is real when it could only be about this passage.

- **Quote the seam.** `boundary_rationale` quotes the words that close the unit before and the words that open this one,
  each with its verse, and says what changes between them. Greek is spliced (see GREEK); English stands in “ ” and is
  sliced by your script from `Acts_web_clean.txt`. Do the same at the unit's end. Describing the verse before is not
  quoting it: the part validator refuses a row whose `boundary_rationale` quotes fewer than two words of the verse before
  the unit (K14). If you quote that verse in Greek and SBLGNT differs there, C7 asks for SBLGNT's reading too.
- **Name the rival.** `strongest_rejected_alternative` names the best boundary you did not take by its verse, gives the
  strongest argument for it, and then says what defeats it. There is always a nearest rival: the next change of scene or
  speaker, the next paragraph mark, or joining the unit to its neighbour. The part validator refuses one with no verse
  (K12).
- **Say the doubt.** If `confidence` is not `high`, or the boundary was close, the row says what the doubt is, why the
  rival lost, and what evidence would change the decision. The book's record of hard decisions is built from that later.
- **Say where the break really falls.** A span ends on whole verses. Where the real break falls inside a verse, say so in
  the row's prose and quote the words it falls between. Add no field for it.
- **Never reuse a sentence.** The validator refuses a reason sentence that stands in two rows (K13) and warns when only the
  verse numbers differ. If a reason would fit another passage, it is not yet a reason.
- **Do not pad.** If the evidence is thin, say so in plain words and lower the confidence.
- **Never change a row only to quiet a check.** Do not shorten a word list, drop a number or a signal, or reword a true
  statement into a vaguer one to get past a tool. **If a check looks wrong, stop and report it, and never trim a true
  entry to make a row pass.** That includes a Strong's number you looked up. Leave the row right and the check red,
  finish the rest, and name the check in your final message.
- **Look up every place and every count.** Before you write that a word, name or phrase stands at certain verses, only
  there, or so many times, look it up in the word files: `lemma` prints every place. Put its Strong's number in the
  sentence and the tool or your script in `provenance`. Give every place in the stretch you speak of, or say that you
  name only some ("at three of its nine places"). A count that holds for one form or one edition only says which. **Count a
  phrase in every form:** with accents and capitals set aside, in every case and number, with and without the article, and
  in both editions. "The word of God", as spelled in one case, stands twice in Acts; in all its forms it stands twelve
  times in RP and eleven in SBLGNT. If you mean one form only, say so. The same
  goes for a statement that the two Greek editions differ or agree at a verse: compare the two texts there first. In two
  other books a list missed a verse, and one wrong count was used to argue against a split. A script tests every such
  statement when your part lands.
- **Keep your evidence.** Any count or comparison a row leans on comes from a script of yours in `{{OUT}}\work\`, which
  names its inputs by exact path and saves its output there. Your final message says which script and output stand
  behind which rows; the orchestrator files them with the rows.

**Required disclosures are where stock wording grows.** Twelve writers work on this book without seeing each other, and
the same seven words in ten rows of the whole book is a failure (`ngram7.py`). Digits and commas do not break a run, so two
lists side by side read as one long stock phrase. Tie each paragraph mark, sign verse and closure to its passage with a
word that belongs only there, every six words or so, as in "an RP pilcrow stands at 6:8, where Stephen first acts". For
a sign verse, that word names what the verse tells ("in the verse about need"); it never says that the sign stands on it,
unless it does. About forty statements in the first eight parts got this wrong because of this paragraph. This
holds in `observed_substrate_signals` as much as in `device_notes`. Change the wording only, never the facts disclosed.
USED-RUNS. These runs already stand in four or more rows of the parts landed so far, as the tool reads
them (lower case, no digits, no punctuation). Write none of them; say the same fact in other words:
- places in rp s acts measured the
- places in rp s acts measured and
- the onset is a change of cast
- has places in rp s acts measured
- two places in rp s acts measured
- in rp s acts measured and reported
- extracted web has a paragraph start at
- acts web clean txt pmarks acts json
- question for the end review does the
- one place in rp s acts measured
- g occurs times in rp s acts
- extracted web paragraph start at on the
- extracted sblgnt s critical signs in the
- web has paragraph starts at for the
- web has a paragraph start at with
- txt to compared acts web clean txt
- to compared acts web clean txt the
- times in rp s acts measured and
- sbl txt to compared acts web clean
- rp s acts measured and reported and
- rp s acts measured and abbott smith
- pmarks acts json the mark at the
- occurs times in rp s acts measured
- inferred question for the end review does
- in rp s acts measured and abbott
- in rp and in sblgnt extracted the
- in rp and in sblgnt extracted at
- has three places in rp s acts
- g stands times in rp s acts
- g has three places in rp s
- four places in rp s acts measured
- extracted a web paragraph start stands at
- at the same two verses and extracted
- at lexical layer py lemma lists for
- at extracted rp pilcrow at on the
- at extracted question for the end review
- and lexical layer py lemma lists for
- acts sbl txt to compared with the
- acts sbl txt to compared acts web
- acts device inventory json the transition formula
End of the list of used runs.

## CHURCH TEACHING STAYS OUT (the M8 orchestrator's rule, R40 and R41, 2026-12-15; binding)

Don't state what a church, tradition or school teaches unless you quote a source saved in the project and name it. Where a reading is disputed, say what in the words is read two ways, or leave it out. A boundary rests on the text itself: its words, its structure and other Scripture.

No such source is saved for Acts, so no row says what any church, tradition or school holds, in any field and at any tier.
"Traditions differ" alone is the same claim and is left out too. The part validator warns (C15-TEACHING) when a sentence
reads like one; take the claim out and keep the question with its reason in the words of the text.

## TASK

1. Read `TOOLKIT.md`, then the strategy whole, then your part's entries in `strategy_plan_Acts.json` (`parts`,
   `parents`, `zone_dispositions`, `cal_no_onset`, `scrutiny_targets`, `device_review_items`). Then print to your own
   screen every verse of `{{RANGE}}` in RP, in SBLGNT and in WEB, whole, about 20 verses to a block so that no output is
   cut short, and read all of it before you tile. The orchestrator measures from the run's own record how much of your
   part's text was shown to you, in each of the three; a part under 99% in any of them is sent back.
2. Tile `{{RANGE}}` exactly with candidate rows: span order, no gap, no overlap, every row inside one parent, and
   `parent_collection` opening with that parent's id. A long parent of §6 is a set of rows, never one row.
3. Write each row so that it meets strategy §10, arm by arm (the part validator tests the form; the reviewers test
   the reading):
   - **C1** the rationale names the kind of onset and quotes, from RP, the words that carry it; never a negated kind.
   - **C2** a row holding a summary notice §10 C2 names records it in `notice_scope`, keyed `C:V`, with a value §10
     C2 allows; the panel notices of `cal_no_onset` close their parents and open nothing.
   - **C3** at a speech's frame, reaction or interruption verse §10 C3 names, the row names the rival verse it weighed;
     at a §2 rule-4 speech-opening pair it names the other verse of the pair.
   - **C4** a quotation's extent stays whole unless the row states the departure; quote the source RP slice §10 C4
     names.
   - **C5** a retold account carries a speech type (alone or as `secondary_unit_type`) and a `cross_reference` to the
     first telling; 9:7 and 22:9 each name the other telling.
   - **C6** an embedded letter stays whole; a row holding 23:30 discloses what SBLGNT reads there.
   - **C7** (a) name every SBLGNT sign verse in the span; (b) an RP quotation at a verse where SBLGNT differs
     discloses the SBLGNT reading (an `sbl:` token or an SBLGNT quotation).
   - **C8** the zones, exactly as fact 2 says.
   - **C9** a row whose edge falls on a §3 shift pair names both verses, with an RP and an SBLGNT slice.
   - **C10** every evidential sentence carries a tier in square brackets: `[MEASURED]`, `[EXTRACTED]`,
     `[TRANSCRIBED]`, `[REPORTED]`, `[INFERRED]`, `[ASSUMED]` or `[UNAVAILABLE]`; a mark claim is `[EXTRACTED]`, never
     `[MEASURED]`; Acts has no language zone; file names go in `provenance`, never in prose.
   - **C11** no placeholder: no TBD, no `<...>`, no `{...}`, no bare ellipsis.
   - **C12** no unquoted run of witness words (Greek or English): quote Greek in «», English in “”.
   - **C13** a mark marks its paragraph's first verse: name it at the verse where it stands, and only as the seam it is.
   - **C14** the RP layer's silence at a chapter's first verse is never evidence.
   - **C15** no row says what a church, tradition or school teaches; a disputed reading is given as what in the words
     is read two ways, or left out, and never decides a seam.
   - **Open sentence ends** (the lean quality check): when a row's last WEB verse does not end with `.`, `?` or `!`
     (closing quotation marks aside), say in `boundary_rationale`, with the word "continuation", that the sentence
     runs on past C:V (name the verse; never write "next row", which the register check flags). The book's last
     row is exempt.
4. `device_notes` ends with the line `attribution.greek` of `acts_device_inventory.json`, exactly once.
5. Write early (E-29): keep the rows in progress in `{{OUT}}\work\draft.jsonl`, rewritten after every few rows, so a
   stop loses little. The deliverable path receives only the final rows.
6. Self-check as the section below says, on private copies, then write the deliverable.

Budget: about 90 tool calls.

## OUTPUT

`{{OUT}}\{{DELIVERABLE}}`: one JSON object per line, in span order, LF only, UTF-8, exactly these 28 fields and no
other:

```
decision_id                    "{{PART}}-NNN", NNN = chunk_index_in_book, three digits
writer_decision_id             the same value as decision_id
book                           "Acts"
model_id                       "M8_fable"
chunk_index_in_book            1, 2, 3, ... in span order within your part (the orchestrator renumbers book-wide)
span                           "Acts.C.V-Acts.C.V" on the WEB face; a one-verse row is written X-X
boundary_rationale             prose: the onset evidence and the close evidence, BOTH SIDES of each edge, byte-cited,
                               each claim carrying its tier (C10)
boundary_evidence_refs         list of strings, each a ref, its disclosure in parentheses and its tier, for example
                               "rp:Acts.6.8 (onset) [EXTRACTED]"; every verse the row argues from appears here
strongest_rejected_alternative the best boundary you did NOT take, named by its verse, the strongest case for it, and what
                               defeats it, with its tier
counterevidence                what weighs against the row's own edges, stated fairly, each claim with its tier
literature_type_guess          free label
confidence                     high | medium | medium_low | low
strong_or_hebrew_tags_used     list of the Strong's numbers you looked up for this row, as the layer prints them;
                               no Hebrew or Greek letters
wj_or_red_letter_considered    boolean: whether you considered a words-of-Jesus or red-letter layer
frontier_flag_considered       true when the row carries a question for Fable's end review; then say which question
                               in device_notes
non_authorizing                true
review_status                  "pending"
parent_collection              the parent's id, then its title in parentheses
unit_type                      one of the §6 types
secondary_unit_type            a §6 type or null
writer_part                    "{{PART}}"
writer_attempt_id              "{{ATTEMPT}}"
observed_substrate_signals     list of strings: the device families of acts_device_inventory.json and the marks you
                               weighed
device_notes                   disclosures: SBLGNT readings, the sign verses of the span, the zones, contested extents,
                               rival readings; ends with attribution.greek (task 4)
language                       "G"
cross_reference                list (C5)
notice_scope                   object, "C:V" to a value §10 C2 allows
provenance                     list of the files a claim was read from, each with a few words on what it gave THIS
                               row; the same bare list in every row counts as repeated wording and turns the suite red
```

## GREEK

Every Greek string is sliced by a script of yours from `Acts_rp.txt` or `Acts_sbl.txt` through `acts_lib`, and
compared byte-exact before it is written. Never type, transliterate, normalise or repair Greek. An SBLGNT slice keeps
its signs. A string that fails the byte comparison is dropped, never fixed by hand. **Every Greek quotation carries, in
the same field, the `rp:` or `sbl:` token of the verse it was sliced from**; a `web:` token never binds Greek. The
suite's `citation_sweep` is HARD on this.

## SELF-CHECK BEFORE YOU RETURN (on private copies in `{{OUT}}\work\`)

1. `check_tiling.py <copy> --range {{RANGE}}`: it prints status ok.
2. `_validate_writer_part_acts.py <copy> --part {{PART}} --book-dir <SP\Acts>`: it must say GREEN. Read its warnings,
   and either cure each or answer it in `unresolved_uncertainty`.
3. `run_validator_suite.py <another copy>`: read `summary` in the report it writes beside the copy. Cure every HARD
   failure; the suite is HARD RED while any HARD member is RED. Report the FLAGS you left and why.
4. Your own script, on the finished file: every Greek run is a byte substring of `Acts_rp.txt` or `Acts_sbl.txt`.
5. `check_signs_and_forms_acts.py C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable <copy>`:
   read every line it prints. ON: the sign is not on that word. SOME: the verse has more signs than you name. NO SIGN: the
   verse has none. FORM and EDITION: another count results when every form, or the other edition, is counted. The tool
   compares English glosses, so some hits are false alarms: look at the verse, correct what is wrong, and say in
   `verification` how many hits you left and why. No hit is a reason to change a boundary.
6. Copy the cured copy to the deliverable path, then re-run steps 1 and 2 on a fresh copy of the deliverable, and record
   its sha256.

Report exactly what you ran and what it returned. A claimed tool run that did not happen is the worst thing you can put
in a record. The orchestrator re-runs all three tools on your deliverable. They are deterministic and prove form, not
judgment: your seams are judged by the review lanes and by Fable at the campaign's end.

## FINAL MESSAGE (JSON only)

```
{"attempt_id":"{{ATTEMPT}}","execution_id":"(the execution id named at the top of this brief)",
 "sources":["<exact paths you read>"],
 "outcome":{"changed":[{"what":"<rows written>","why":"..."}]},
 "verification":[{"claim":"...","how":"<tool + argument>","result":"confirmed|refuted"}],
 "unresolved_uncertainty":[{"what":"...","why_it_matters":"..."}],
 "row_evidence":[{"rows":["{{PART}}-001"],"script":"work\\<name>.py","output":"work\\<name>.json"}],
 "end_review":[{"verse":"C:V","why":"the two editions parse the word differently, or a question for the end review"}],
 "slips":["<any rule you broke, with the exact command and what it did; [] if none>"],
 "e19_selfreport":"ran no listing, no glob, no recursive search; read only the exact paths named",
 "rows_written":0,"span_covered":"...","tiling_check":"PASS|FAIL","validator_verdict":"GREEN|RED",
 "suite_hard_status":"GREEN|RED","suite_flags_left":["..."],
 "deliverable_sha256":"<sha256 of the deliverable bytes>","tool_calls_used":0,
 "limit":"accountable work summary; not chain of thought and not independent proof"}
```
