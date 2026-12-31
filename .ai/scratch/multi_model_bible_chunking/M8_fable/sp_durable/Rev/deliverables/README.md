# Revelation: atlas candidate rows, dimensions record and low-confidence sidecar

Close-gate item 22 for the book of Revelation (Greek: Robinson-Pierpont primary, SBLGNT secondary, WEB English).
Everything here is a **candidate**: it authorizes nothing, promotes nothing, and changes no row. Merging into the
shared atlas feed is the owner's act.

Every number below comes from the tools named here, and re-running them reproduces it. None was counted by hand.

## Files

| File | What it is |
|---|---|
| `book_params.v1.json` | every book-specific name, path, digest, pattern and vocabulary; the scripts hold none |
| `gen_atlas_rows.py` | builds the two atlas files from pinned inputs; `--check` prints `DETERMINISTIC: MATCH` |
| `atlas_candidate_feed_rows.jsonl` | 50 rows in the 16 fields of the shared feed |
| `Rev_atlas_dimensions.v1.jsonl` | 1 header, 95 unit records, 772 open-question records, 280 linkage records |
| `check_atlas_rows.py` | checker with a tamper self-test; writes `atlas_rows_check.v1.json`. It shares no code with the generators, but the same builder wrote it |
| `atlas_rows_check.v1.json` | the check record: 24 checks, 16 tampers, both generators' own checks |
| `gen_sidecars.py` | builds the sidecar and its derivation record; `--check` prints `MATCH` as its last line |
| `Rev_sidecar_derivation.v1.jsonl` | for each sidecar row, where each field came from and at what tier |
| `../sidecar_src_rev.jsonl` | 50 sidecar rows, keyed by `writer_decision_id` |

Run order: `gen_atlas_rows.py`, then `gen_sidecars.py`, then `check_atlas_rows.py`. Each takes `--params` (default
`book_params.v1.json` beside the script), `--book-root` (inputs; default the parent of the script's directory) and
`--out-root` (outputs; default the same). No tool reads a clock, draws a random number or scans a directory. Every
input digest is a constant in the parameter file and is verified; the parameter file's own digest is written into the
header record and the check record, so a changed parameter file changes the output bytes. Packets are opened only by
paths read from the frozen manifest of landed outputs, and each is verified against the manifest's digest.

**Another book:** write a new parameter file of the same shape and run the same three scripts. Nothing is ported.

## What is measured

- **Selection.** 95 final rows; 50 are graded `medium_low` (45) or `low` (5). Those 50 are the feed rows and the
  sidecar rows. `candidate_hold_state` is each row's own field (null on all 50). `review_packet_final_state` is the
  final audit's verdict on that row (`CONFIRM` on all 50, REPORTED) mapped through `final_state_map` to
  `accepted_candidate`. A verdict the map does not hold is refused, not assumed.
- **Contested between the blind lanes.** Each part had two pairs of blind lanes, each pair one Opus and one Fable lane:
  L1 with L1F (literary form) and L2O with L2 (original language). All 95 units were reviewed by both lanes of both
  pairs. A unit is contested when, in either pair, one lane lodged a `DEFECT` finding on it and the other did not:
  42 of 95 units (27 of the 50 feed units). Opus and Fable are two models of one provider's family. Their agreement
  is corroboration, not cross-provider evidence.
- **Severities landed.** None of the 614 lane findings carries a severity field. Kind (`DEFECT`, `CONCERN`) and tier
  (`byte`, `row`, `tier`, `wording`) stand in for severity, together with each finding's disposition in the ruling
  that controls the unit. The final audit names that ruling for each row (REPORTED). Across units the dispositions
  are: correction 389, dismissed 106, for_fable_end_review 118. On 53 units at least one `DEFECT` landed. A finding
  on a pre-fix-up unit that a fix-up split is counted on both halves.
- **Device evidence on both faces of the seam.** At each onset there are two faces. The left face counts if the
  closing verse of the unit before carries a device from the inventory, or if a Robinson-Pierpont paragraph starts at
  the seam. The right face counts if the unit's first verse carries a device. Inventory families whose name ends
  `_control` are left out as controls, not devices. WEB paragraph starts are recorded but not counted. Counts: 52 onsets carry evidence on
  both faces, 42 do not, and 1 is the book's edge. Presence is not strength.
- **Answerable from the witnesses.** Each unit gets one of three values. `a_witness_limit_is_stated` (9 units): an
  open question naming the unit says the witnesses cannot settle it. `seam_evidence_present_in_the_witness_layers`
  (48). `left_out` (38): nothing here derives an answer, so the rating is left out rather than guessed.
- **Numbering.** Row spans use the WEB face. WEB and RP agree in all 404 verses. SBLGNT also numbers 12:18, a clause
  that WEB and RP print at the head of 13:1. Its words are counted under 13:1. One unit holds a verse in that zone:
  `Rev.13.1-Rev.13.4`. The checker re-derives verse counts and primary-witness word counts by aligning RP with the row
  face verse by verse.
- **Renumbering.** Parts W3 and W5 were renumbered by fix-up after the lanes read them. The generator carries the
  lanes' unit ids to the final ids through each fix-up's own id map. The checker carries them independently, by span
  overlap between the pre-fix-up rows file and the final rows. The two methods agree: every check passes.

## What is judged, and kept apart

The `judged` block of each unit record holds a hardness rating, assigned by a stated rule over the measured fields:
34 high, 47 medium, 14 low. It is labelled `JUDGED_BY_RULE` and says that no one re-read the passage to produce it.
It does not travel in the feed. **No risk rating is derived.** No packet rates risk for a unit, and the record says
so in `risk_rating_left_out`.

## Open questions and blast radius

There are 772 open-question records:

- 298 routed end-review items;
- 303 entries that the landed review packets (and the final audit) list as unresolved;
- 171 entries that the 22 controlling rulings list as unresolved.

For the last two kinds the record says only that the author raised the entry as unresolved. Whether a later round
settled it is not derived here. A question names a unit by its id, or by a finding id resolved to that finding's
unit. 60 questions name a unit only the second way, and the record keeps those apart.

Each record carries a blast-radius class, assigned by rule: `campaign_wide` 103, `one_book` 502, `several_units` 46,
`one_unit` 121. A question with any convention word is never filed narrower than `one_book`, and neither is a routed
item that names no unit (17 such items). The 90 routed items filed `one_unit` each name exactly one unit and carry no
convention word, by the generator's word list or by the checker's own.

## Linkages and divergent treatment

280 pairs of units are named together, by a review item on one unit that names the other, by an open question, or by
a controlling-ruling entry naming at most 6 units. A linkage asserts co-mention only, and the checker re-opens every
source at its locator. Harvest is by unit id and finding id. A cross-reference written only as chapter and verse is
not harvested.

220 linked pairs differ in recorded confidence or unit type. Each carries a statement, assigned by rule:

- 170 `real_distinction`: the difference stands after a controlling-ruling entry or routed item that names both;
- 18 `real_distinction`: the two units are of different recorded kinds and are graded alike;
- 28 `real_distinction`: the grades differ, no source naming both uses a word of divergence, and the final audit
  confirmed each row (REPORTED);
- **4 `possible_inconsistency_unruled`**: a source naming both uses a word of divergence, and no ruling of six units
  or fewer names both. The pairs are `Rev.6.1-Rev.6.2` with `Rev.7.9-Rev.7.12`, `Rev.6.1-Rev.6.2` with
  `Rev.8.2-Rev.8.5`, `Rev.9.1-Rev.9.12` with `Rev.11.7-Rev.11.13`, and `Rev.9.13-Rev.9.21` with
  `Rev.11.7-Rev.11.13`. These are candidates for the end review, not findings: the rule matches a word, it does not
  read the passages.

## Prose in the feed and sidecar

`why_low_confidence` is the row's own sentences, transcribed. A sentence is dropped if it carries a Greek or
critical-sign codepoint, a quotation mark, an internal code or process talk. At most two sentences come from the
row's device notes and one from its recorded alternative. 149 sentences were kept. All 50 values are unique, and none
needed a composed fallback. `why_frontier_review_needed` is the first other usable sentence of the recorded
alternative (40 rows) or of the boundary rationale (10 rows). `possible_downstream_risk` is composed from measured
dependency facts. Sentences are split at full stops and semicolons, so a few begin mid-clause.

## Limits

- The shared feed was not a pinned input and was not read. Its 16 field names and the reviewer and action vocabulary
  are constants carried in the form of the closed book's tool. The owner should compare them with the shared feed
  before merging.
- Blast-radius classes, statements and hardness are rule output over word matches. A rule can misfile.
- Contested-between-lanes compares whether each lane lodged a `DEFECT` on the unit. It does not compare what the
  defects say.
- Routed items' `decision_ids` are taken as final ids. A verse-containment test (`work/verify.json` in the build OUT)
  found 0 routed items whose verses fall outside their named units.
- The checker shares no code with the generators, but one builder on one model family wrote all of them. It is not
  an independent review. A Fable execution must still check this atlas for completeness against the packets and for
  unsupported linkage (gate item 22, fifth point).
- No witness text is carried in any file here.
- Nothing from any other book is carried: no finding, sentence, id, count or rating. The closed book's tools were a
  template of form only.
