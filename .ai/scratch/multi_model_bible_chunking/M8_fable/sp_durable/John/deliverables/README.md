# John: atlas candidate rows, dimensions record and low-confidence sidecar

Close-gate item 22 for the Gospel of John (Greek: Robinson-Pierpont primary, SBLGNT secondary, WEB as the English
face). Everything here is a **candidate**: it authorizes nothing, promotes nothing, and changes no row. Merging into
the shared atlas feed is the owner's act.

Every number below is produced by the tools named and is reproduced by re-running them. None was counted by hand.

## Files

| File | What it is |
|---|---|
| `book_params.v1.json` | every book-specific name, path, digest and pattern; the three scripts hold none |
| `gen_atlas_rows.py` | builds the two atlas files from pinned inputs; `--check` prints `DETERMINISTIC: MATCH` |
| `atlas_candidate_feed_rows.jsonl` | 35 rows in the 16 fields of the shared feed |
| `John_atlas_dimensions.v1.jsonl` | 1 header, 153 unit records, 282 open-question records, 387 linkage records |
| `gen_sidecars.py` | builds the sidecar and its derivation record; `--check` prints `MATCH` as its last line |
| `John_sidecar_derivation.v1.jsonl` | for each sidecar row, where each field came from and at what tier |
| `../sidecar_src_john.jsonl` | 35 sidecar rows, keyed by `writer_decision_id` |
| `check_atlas_rows.py` | independent checker with tamper self-test; writes `atlas_rows_check.v1.json` |
| `atlas_rows_check.v1.json` | the check record: 28 checks, 18 tampers, both generators' own checks |

Run order: `gen_atlas_rows.py`, then `gen_sidecars.py`, then `check_atlas_rows.py`. Each takes `--params` (default
`book_params.v1.json` beside the script), `--book-root` (inputs; default the parent of the script's directory) and
`--out-root` (outputs; default the same). No tool reads a clock, draws a random number or scans a directory. Every
input digest is a constant in the parameter file and is verified before use. A later book supplies its own parameter
file; the scripts are not edited.

## What is measured

- **Selection.** 153 final rows; 35 are graded `medium_low` (33) or `low` (2). Those 35 are the feed rows and the
  sidecar rows. No John row is held: every row's own `candidate_hold_state` is null and its `review_status` is
  `candidate_review_complete`, which the parameter map turns into `review_packet_final_state` `accepted_candidate`.
  The final audit (REPORTED) returned 6 rows; none of the 6 is a feed row.
- **Contested between the blind lanes.** Three blind lanes (CR, LF, OL) reviewed all 153 rows. For 79 units the
  lanes' verdicts are not all the same (18 of them feed rows). Each unit record carries the split by lane count. All
  lanes ran on one model family, so a split is not a majority verdict and agreement is one voice (OW-19).
- **Severities landed.** Per unit, counts of high, medium and low from the blind lanes' challenges and the final
  audit's findings (book totals: 0 high, 59 medium, 271 low). The later review rounds use another scale
  (blocker, major, minor, note); their findings are counted per unit under that scale and never mapped onto this one.
- **Device evidence on both faces of the seam.** Left face: an RP paragraph start at the onset verse, or a counted
  inventory device at the last verse of the unit before. Right face: a counted device at the unit's first verse. 36
  onsets carry evidence on both faces, 116 do not, 1 is the book's edge. WEB paragraph starts are recorded at each seam
  and not counted. Presence is not strength; the book strategy rules that a pilcrow informs and never decides.
- **Answerable from the witnesses.** `a_witness_limit_is_stated` (22 units), `seam_evidence_present_in_the_witness_layers`
  (32), `left_out` (99): nothing here derives an answer, so the rating is left out rather than guessed.
- **Numbering and witness zones.** WEB and RP print the same 879 verses at the same refs, so no conversion applies.
  4 units hold a verse the witnesses do not print alike: `John.5.1-John.5.9` holds 5:4, which SBLGNT does not print,
  and three units tile 7:53-8:11, which SBLGNT prints inside double brackets. The checker re-derives both zones from
  the SBLGNT lines themselves.

## What is judged, and kept apart

The `judged` block of each unit record holds a hardness rating assigned by a stated rule over the measured fields
(31 high, 79 medium, 43 low). It is labelled `JUDGED_BY_RULE` and says that no one re-read the passage to produce it.
It does not travel in the feed. **No risk rating is derived**: no packet rates risk for a unit, and the record says so.

## Open questions and blast radius

282 open-question records: the 44 routed end-review items, 217 open entries of landed packets (the 48 blind-lane
finals, the four wave reviews, the confirm round and the final audit, including its one escalation), and 21 of the
five controlling rulings. For the last two kinds the record says only that the author raised the entry as open;
whether a later round settled it is not derived here. 17 `unresolved_uncertainty_bearing` entries (notes on whether an
earlier uncertainty still bears) are counted in the header and not carried as questions.

Blast-radius classes, assigned by rule: `campaign_wide` 28, `one_book` 209, `several_units` 24, `one_unit` 21. A
question with any convention word (including a corpus-wide order code and the word disposition), or a routed item
whose id names no unit, is never filed narrower than `one_book`. All 44 routed items are `one_book` (43) or
`campaign_wide` (1); the 21 `one_unit` questions are packet or ruling entries that name one unit and no convention word.

## Linkages and divergent treatment

387 pairs of units are named together by a blind-lane item, a final-audit row, a later-round finding, an open question
or a controlling ruling. A linkage asserts co-mention only, and every source is re-opened by the checker. Harvest is by
unit id, reading a list `W8-001,002` and a range `W1-001..W1-004` as the ids they abbreviate; a cross-reference written
only as chapter and verse is not harvested.

295 linked pairs differ in recorded confidence or unit type. Each carries a statement, assigned by rule:

- 67 `real_distinction`, the difference stands after a controlling ruling or routed item that names both units;
- 70 `real_distinction`, the two units are of different recorded kinds and are graded alike;
- 143 `real_distinction`, grades differ and no source naming both uses a word of divergence (the final audit's
  verdicts on both rows are recorded beside it, REPORTED);
- **15 `possible_inconsistency_unruled`**: a source naming both uses a word of divergence and no ruling of six units
  or fewer names both. They lie at W1-002/W1-003, W2-006 to W2-008, W2-018/W2-019, six pairs among W4-001 to W4-007,
  W5-006/W5-007, W6-018/W6-019, W8-009/W8-011 and W9-004 to W9-006. These are candidates for the end review, not
  findings: the rule matches a word, it does not read the passages.

## Prose in the feed and sidecar

`why_low_confidence` is the row's own sentences, transcribed. A sentence is dropped if it carries a Greek-block or
critical-sign character, a double quotation mark, an internal code or process talk. At most two sentences come from
the row's device notes and one from its recorded alternative. All 35 are unique; none needed a composed fallback.
`why_frontier_review_needed` is the first other usable sentence of the recorded alternative (30 rows) or of the
boundary rationale (5 rows). `possible_downstream_risk` is composed from measured dependency facts. Sentences are split
at full stops and semicolons, so some begin mid-clause and in lower case.

## Limits

- The shared feed file was not a pinned input and was not read. Its 16 field names and the reviewer and action
  vocabulary are held as constants taken from the form of the earlier book's tool; compare them before merging.
- Blast-radius classes, statements and hardness are rule output over word matches. A rule can misfile.
- The checker shares no code with the generators, but one builder on one model family wrote all three. It is not an
  independent review.
- No witness text is carried in any output file.
- Nothing from any other book is carried: no finding, sentence, id, count or rating. Daniel's tools were templates of
  form only.
