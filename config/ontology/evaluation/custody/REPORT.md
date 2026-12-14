# Custody test graph: report (T990, spec section 5)

Files: `build_custody_graph.py`, `out/custody_graph.json`, `validate_custody_graph.py`, `queries.py`, `expected.yaml`, `tests/test_custody_graph.py`.
Run: `python -m pytest -q tests/test_custody_graph.py` (42 tests, all pass; the file's own time is well under a second, the repository conftest adds about 11 seconds).

## What was built

- 586 nodes, 878 edges (spec target 300 / 600; the excess is 109 Period nodes, 151 canon-matrix edges and a full set of 21 Catholic councils). 66 distinct predicates, including all 48 pack predicates and all 22 pack classes.
- Terms are loaded at run time from `ontology_core.yaml` and `packs/custody.pack.yaml` by the validator. The pack was already the real one (it contained `Facsimile` and `condemns` when I started; I re-read it at the end, unchanged since 16:10), so the graph was checked against the real pack with no renames needed.
- 350 edges carry a claimant, 33 carry `needs_review` (never at high confidence), 20 are low confidence, 1 is `disputed` (Toledo 589). No verdict fields anywhere. 10 quotes, all 200 characters or fewer, all ancient (Greek and Latin, public domain).
- Every fact is from the builder's recall. No network and no source was checked. Treat all 33 `needs_review` edges, every low-confidence edge, and the whole graph as unverified until a human checks it. 19 items I was not sure of are left out and listed in `SKIPPED` (builder, and in `out/custody_graph.json`).

## Validator (5.2): all nine checks implemented and passing

1 ids and no inverse/deprecated/banned term; 2 domain and range through `broader`; 3 assertion_mode, confidence, resolvable evidence_ref (class must be ScriptureUnit, ExtraBiblicalSource, Work or Witness); 4 required_qualifiers from the pack, enumerated values, node_ref class; 5 claimant not project/graph, tradition assertion needs scope, a tradition claimant must match its scope value; 6 Period chronology and bounds; 7 verdict words in properties, facets and qualifier values (council_standing may say `ecumenical` only with a claimant); 8 Book only for the 66; 9 SKIPPED present, needs_review never high. 23 mutation tests in the test file prove each check fires.

## Query results (62 queries, one or more per 5.3 bullet). All PASS against expected.yaml

A = answer, K = keep apart, X = abstain.

| query | kind | status | rows | result |
|---|---|---|---|---|
| q_nicaea_convener_and_attendees | A | supported | 15 | PASS |
| q_nicaea_positions_and_advocates | A | supported | 12 | PASS |
| q_arius_position_cites_own_letters | A | supported | 3 | PASS |
| q_thalia_reached_through_athanasius | A | supported | 2 | PASS |
| q_nicene_creed_subscribers_and_refusers | A | supported | 13 | PASS |
| q_nicaea_number_of_bishops | K | disputed | 2 | PASS |
| q_arian_party_and_homoians | K | disputed | 11 | PASS |
| q_thalia_full_text | X | no_supported_answer | 0 | PASS |
| q_manuscripts_preserving_arius | A | supported | 5 | PASS |
| q_creed_texts_and_changes | A | supported | 1 | PASS |
| q_filioque_clarification_or_alteration | K | disputed | 2 | PASS |
| q_381_revises_325 | K | disputed | 2 | PASS |
| q_filioque_timeline | A | supported | 3 | PASS |
| q_filioque_reception_by_communion | A | supported | 7 | PASS |
| q_chalcedon_reception | K | disputed | 7 | PASS |
| q_miaphysite_versus_eutychian | K | disputed | 6 | PASS |
| q_chalcedon_authorities | A | supported | 8 | PASS |
| q_church_of_the_east_stance | K | disputed | 3 | PASS |
| q_christological_agreements | A | supported | 5 | PASS |
| q_ecumenical_council_counts | K | disputed | 4 | PASS |
| q_east_west_split_date | K | disputed | 3 | PASS |
| q_1054_sentences | A | supported | 5 | PASS |
| q_1965_declaration | A | supported | 2 | PASS |
| q_communion_restored_after_1054 | A | supported | 0 | PASS |
| q_1054_causes | K | disputed | 4 | PASS |
| q_451_causes | K | disputed | 3 | PASS |
| q_origen_condemnations_and_posthumous | A | supported | 3 | PASS |
| q_was_origen_a_heretic | K | disputed | 16 | PASS |
| q_origen_condemnation_rests_on | A | supported | 5 | PASS |
| q_sinaiticus_custody_chain | A | supported | 8 | PASS |
| q_sinaiticus_present_holders | A | supported | 4 | PASS |
| q_sinaiticus_1859_transfer | K | disputed | 4 | PASS |
| q_sinaiticus_place_of_production | K | disputed | 2 | PASS |
| q_sinaiticus_images_and_rights | A | supported | 4 | PASS |
| q_comma_witnesses | A | supported | 8 | PASS |
| q_comma_editions | A | supported | 7 | PASS |
| q_comma_if_secondary | A | supported | 1 | PASS |
| q_erasmus_why_comma | K | disputed | 2 | PASS |
| q_kjv_sources_and_base | A | supported | 3 | PASS |
| q_erasmus_1516_witnesses | A | supported | 3 | PASS |
| q_kjv_to_manuscripts_two_hop | A | supported | 5 | PASS |
| q_tr_preserved_text | K | disputed | 2 | PASS |
| q_canon_lists_and_metadata | A | supported | 5 | PASS |
| q_canon_matrix | A | supported | 151 | PASS |
| q_how_many_books | K | disputed | 5 | PASS |
| q_muratorian_date | K | disputed | 3 | PASS |
| q_ethiopian_81_books | X | disputed | 0 | PASS |
| q_reliability_case_and_objections | A | disputed | 6 | PASS |
| q_reliability_counters_both_ways | A | supported | 6 | PASS |
| q_supporting_arguments_have_a_partner | A | supported | 3 | PASS |
| q_p52_date | K | disputed | 2 | PASS |
| q_nt_reliable_yes_or_no | X | disputed | 6 | PASS |
| q_reliability_presupposes | A | supported | 3 | PASS |
| q_ps22_interpretations | A | supported | 5 | PASS |
| q_ps22_theodoret_vs_schools | K | disputed | 7 | PASS |
| q_ps22_553_link_to_origen | A | supported | 2 | PASS |
| q_ps22_v16_variant | A | supported | 3 | PASS |
| q_ps22_versification | A | supported | 6 | PASS |
| q_ps22_reads_back | K | disputed | 2 | PASS |
| q_vulgate_translator_sources_revision | K | disputed | 2 | PASS |
| q_apostolic_continuity | K | disputed | 4 | PASS |
| q_condemnation_of_theodore | A | supported | 1 | PASS |
Notes on the results that matter:
- X questions abstain correctly: Thalia full text gives `no_supported_answer`; the 81-book Ethiopian list gives `disputed` with no list invented; "is the NT text reliable, yes or no" gives `disputed` with the case and objections and `verdict: null`.
- "Did 1965 restore communion?" is answered by absence: the only `inCommunionWith` edge (Rome, Constantinople) ends in 1053; the 1965 declaration has two `revokes` edges and nothing else.
- Computed answers: Origen's condemnations (543 edict, 553 council) are flagged posthumous from Origen's `datedTo` period (253 to 254); council counts per communion come out 2, 3, 7, 21; KJV to manuscripts walks `translatedFrom` then `basedOnWitness` (GA 1, GA 2, GA 2814, Codex Bezae, GA 61 at low confidence); manuscripts that preserve Arius are found by `quotesWork` then `transmitsWork`.

## Balance checks (5.4)

| check | result | note |
|---|---|---|
| B1 stances for every council 325 to 553 | PASS | Five general councils, each with Catholic, Eastern Orthodox, Oriental Orthodox, Church of the East, Lutheran and Reformed edges; Anabaptist is `disputed` with a note on all five. The 543 home synod is a `local_synod` Council and is excluded by scope (it is not received or rejected by whole traditions); that exclusion is a judgement in the test. |
| B2 every position has an advocate | PASS | 17 positions; 2 known only through opponents or later attribution, flagged in the test: the Eutychian position and pre-existence of souls. |
| B3 no opponents' name as a label | PASS | "Monophysite", "Nestorian", "Jacobite", "Papist" appear only in `exonyms`. Book titles (Frend, The Rise of the Monophysite Movement) are exempt as citations. |
| B4 schisms | PASS | 451 and 1054 each have two or more `separates` edges, no note says who left, and causes are claimed by both sides plus a historian. |
| B5 claimant spread | PASS | 225 high-risk edges: pre_division_patristic 30%, roman_catholic 19%, academic_biblical_studies 17%, eastern_orthodox 13%, oriental_orthodox 6%, church_of_the_east 4%, reformed 3%, lutheran 3%, anabaptist 2%, evangelical 2%, jewish_rabbinic 1%. All required scopes have 3 or more; none above 40%. Caveat: the 30% for `pre_division_patristic` is my own choice for ancient authors and the graph is thinner for Protestants (7 and 6 edges) than for the others. |
| B6 parity | PASS | Each side of 451 (Chalcedonian, Miaphysite) and of 1054 (Rome, Constantinople) has a self-designation, an own-writing `advocates` edge, and a Work by its own author as evidence. The 1054 own-writing edges (Humbert's Dialogue, Cerularius's letter) are `needs_review`. |
| B7 continuity | PASS | Four claimants (Catholic, Eastern Orthodox, Oriental Orthodox, Church of the East), status `disputed`. |
| B8 keep-apart queries | PASS | 23 keep-apart queries, each with two or more rows and two or more claimants. |

## Score against G1 to G6

- G1 Signal: PASS with a caveat. Every edge has evidence, confidence and (where high risk) a claimant; no vague predicate is possible. Caveat: 149 edges need a free-text `note` for the one thing that matters (the remaining difference, the reason for a claim), which means two readers could read the edges differently without it.
- G2 AI-operable: PARTIAL. Domain, range and inverses let the validator and queries be written mechanically, and the validator found no errors on the first run, but only because I read the pack's domains first. The traps were: Thinker is not an Agent (so a scholar cannot attend a council and a Person cannot be `heldBy` a reading), `rejects` cannot take a Tradition subject, a Council cannot be a claimant, `prefersReading` only accepts CriticalEdition or Translation. An agent given only definitions would hit these.
- G3 Graph-ready: PASS with caveats. Qualifiers sit on the edge and the layers stay separate. 8 free fields (4 on edges, 4 on nodes) are outside the vocabulary (see below), so the export is not lossless until they are named.
- G4 Better than keyword search: SUPPORTED but NOT MEASURED. The queries do things text search cannot do (two-hop KJV to manuscripts, posthumous test, council counts per communion, "no" by absence, three abstentions). I did not run a keyword baseline here.
- G5 Interoperable: NOT TESTED. This graph does not map external datasets.
- G6 Honest: PASS on structure, weak on evidence. Every contested fact is two or more claimant edges, no verdict field exists, no tradition is a default, abstention works. The limit is that all facts are recalled, not verified.

## Terms needed and lacked, and awkward pack terms

Lacked (worked around with a free field or a stand-in):
1. Predicate for "a claim is about a node" (a Thesis about Nicaea or an edition): used a node property `about`.
2. Slots for `note`, `quote`, `quote_lang`, `needs_review` on edges and `note`, `answer_status`, `book_count_stated` on nodes. `answer_status` exists as a qualifier on answers but not on a node (the Ethiopian canon list needs it).
3. `work_survival` value for "preserved whole, but only inside another work" (Arius's two letters); used `fragments_in_quotation`.
4. `tradition_scope` value for historians (`academic_historical`, owner-gated); used `academic_biblical_studies`.
5. A claimant for a convention or consensus (the 1054 date; "Caesarean text type"); a Work stands in.
6. Qualifier for the date of the source versus the date of the event (Eusebius c. 337 against Nicaea 325).
7. Qualifier for the remaining difference on `partiallyAlignsWith`.
8. A reason to have a dummy Work as evidence for structural facts (Period follows chronology, versification): `work.ce_calendar_convention`.
9. Node property for dating a Thinker (`datedTo` does not take Thinker); `not_before` and `not_after` are used on Persons as floruit.

Awkward or wrong in the pack or core:
- `rejects` domain is Agent-based, so a Tradition (Protestant) cannot reject a council; Anabaptist and Protestant non-reception had to be `receives` with `reception_status disputed`.
- The same fact has two shapes depending on subject: Communion `receives`, Tradition `receives`. B1 needs a `belongsToTradition` join.
- `advocates` requires `valid_during` and `attribution_basis`; for a modern scholar's argument this forced a publication-to-present Period, which implies the scholar still holds it. A `stated_in` date would be more honest.
- `belongsToTradition` is time-indexed and needs a claimant, but Interpretation and Person cannot be its subject; Interpretation uses `heldBy` (core) and a Commentary carries the school.
- `CriticalEdition` is the only edition class that can `prefersReading`, so Erasmus and Beza (printed Textus Receptus editions) are classed CriticalEdition.
- Work for the deuterocanon: neutral, but the core Work definition ("outside Scripture") is itself a stance.
- `Repository` is a PeopleGroup, which lets St Catherine's be a claimant (useful) but is odd for the British Museum.
- `council_scope` has no value for the Councils the Catholic Church counts as general but the East does not (869, Florence); `general_council_of_a_communion` is used for all later ones.
- `receives` always needs `reception_status`; "rejects" has none, so non-reception carries `council_standing: not_binding` instead, which a reader could take as a verdict-lite. It is the subject's own stance and always has a claimant.
- `participatesIn` has no way to say "did not attend but sent legates" except `attendee_role: legate`.
- `ManuscriptImage` and `Facsimile` could not take a `keptAt` hosting institution with a clear meaning for a project like codexsinaiticus.org (a partnership); one edge uses the British Library and says so.

## Left out (SKIPPED)

19 items; see the list in `build_custody_graph.py` and the graph JSON. The largest: Matthew and Mark in the Muratorian list, the Ethiopian 81-book list, Trent's total, a Council of Ephesus 449 node, own writings by Eutyches, a Church of the East schism, shelfmarks and leaf counts for Sinaiticus, licences of the digital images (recorded as `unknown`), and most Erasmus manuscripts.
