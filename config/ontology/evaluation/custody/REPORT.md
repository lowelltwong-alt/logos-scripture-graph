# Custody test graph: report (T990, spec section 5)

### PR 232 review corrections · 2026-12-23

The earlier graph treated common topics as disagreements. The accounts of 318 bishops
and more than 250 are compatible. Both remain attributed. An explicit opposition
or incompatible assertion is required for a dispute. Candidate edges cannot supply
that opposition.

Derived answers now name the edges used to compute their status in policy.basis_edges.
An answer with no classified evidence abstains. The manuscript and custody paths
are recorded but unverified. The input graph and its source claims are unchanged.
The English bounds check uses the checksum-pinned WEB Classic archive if the generated
index is missing. An unavailable index blocks English coordinate validation.

All 70 query statuses were compared before and after this correction on the same
graph. The 16 status changes are recorded in expected.yaml. The comparison also
checked reversed edge order. Repository validation runs separately in GitHub Actions.


Files: `build_custody_graph.py`, `out/custody_graph.json`, `validate_custody_graph.py`, `queries.py`, `expected.yaml`, `tests/test_custody_graph.py`.
Run: `python -m pytest -q tests/test_custody_graph.py` (all pass; see the final count in the run output). The provenance parts read the stored manifests through `scripts/validate_source_provenance.py` (`load_provenance`).

## Current state (regenerated after round 2 of the codex-review fix, T990 PR 232)

All figures below come from the regenerated `out/custody_graph.json`. Every older count further down this report (615 nodes, 942 edges, 51 pack verbs, 56 `needs_review`, 18 quotes, 184 source nodes) is a historical snapshot of an earlier round and is kept only as a record of that round.

- 669 nodes, 1000 edges (the cap of 1000 is kept), 72 distinct predicates, 34 `skipped` entries, 17 `gaps` entries; the graph root holds only `nodes`, `edges`, `skipped` and `gaps`.
- 390 edges carry a claimant, 86 carry `needs_review`, 30 are low confidence. 200 source nodes carry `source_access`: recalled_unverified 185, held_copy 7, project_record 5, cited_secondhand 2, convention 1.
- Evidence checked: 15 edges have `evidence_checked: true`, and each carries `checked_quotes` (evidence node, archive member, locator, exact quote, sha256 of the normalised quote, and for USFM members a `ref` such as `1JN 5:7`: the quote is searched only inside that chapter and verse), re-read from the held archive by `evidence_binding.py`. Round 2 (D5): a checked edge cites only held copies (no unrelated evidence rides along) and carries `assertion_sha256`, the sha256 of the canonical JSON of `[s, p, o, claimant, locator]`, which the validator recomputes, so a checked quotation cannot be moved to another assertion. The free `quote` field survives only on 7 unchecked edges (recalled, never verified). No edge was downgraded: all 15 quotations were found in the named member (TR, Tischendorf 8, Clementine Vulgate, KJV, Brenton and Vulgate USFM members with the named `usfm` stripping rule; the SBLGNT text file as it is; the UXLC Psalms XML with the named `xml` rule). The KJV archive holds a 2006-named text, so the check shows only what that archive prints.
- Church-voiced standing: 1 edge carries `doctrinal_standing` (Eastern Orthodox rejecting the Eutychian position, on the Chalcedonian Definition; unreviewed, pending body). Round 2 dropped the standing on the Oriental Orthodox rejection of Eutyches and the Eastern Orthodox reception of one incarnate nature: both rested on 1989/1990 joint-commission texts that are not synodal acts of either family (recorded in `gaps`, with the missing family-wide Oriental Orthodox act). The three builder-inferred Catholic and Reformed rejections of the Latter-day Saint and Bultmann positions were removed (H4); both positions stay recorded with their own claimant and text, and the absence of a held body act is in `gaps`.
- Creed identity: `creed.nicene_constantinopolitan_381` carries recension constantinopolitan_381, language grc, filioque false; `creed.latin_with_filioque` carries filioque true.
- Creed reception (five edges, all `review_pending`, OD-6 still pending, owner_confirmed_bodies empty): Catholic and Eastern Orthodox cite the Chalcedonian Definition (451), which recites the creed, from 451; the Catholic Filioque use is the separate edge to `creed.latin_with_filioque`; the Oriental Orthodox edge no longer cites the creed itself (circular): it cites a recalled Oriental Orthodox writer, is `unreviewed` (not `review_pending`) and so stays outside the creedal test while the body remains in `fixture_pending_bodies` (4 of the 5 bodies are therefore pending in the derived state); Lutheran and Reformed cite their confessions (1580, 1561) and their notes say they receive the Western text with the Filioque.
- Source copies: 7 held `SourceCopy` nodes, each with `manifest_path`; the boundary-literature Irenaeus wikitext lives in another repository and is recorded as `upstream`. Every `ManuscriptImage` and codexsinaiticus.org `Facsimile` carries `image_rights`; unknown rights also carry `rights_class` link_only.

### Round 2 (Fable's check of round 1)

- D1: an `attribution_basis` no longer binds a claimant by itself (validator check 40 and the answer policy). `own_writing` binds only the subject, the evidence or its author or issuer; the reported bases bind only a claimant that is not a pending or confirmed creedal body; the check covers every edge of a pending or confirmed body, not only `normative_position`.
- The 66 rows the policy now flags `attribution_unbound` (17 before D2 stopped membership from binding) are not bugs in the data; they are claims whose claimant is not tied to the row by subject, object, evidence or authorship. 49 are a Tradition speaking for its own communion (`tradition.roman_catholic` on `communion.catholic_church receives ...`, likewise Eastern and Oriental Orthodox and the Church of the East: receives, rejects, continues); the only tie there is the `belongsToTradition` membership, which D2 no longer lets bind. 17 are scholarly or traditional characterisations by a non-body claimant (for example e0352, e0353, e0358, e0359, e0361 on the schisms, Ehrman and Parker on the reliability arguments, Aquinas on Augustine, Milne on Sinaiticus). They stay recorded and attributed, carry the `attribution_unbound` flag, are never above `tradition_only`, and none has a pending or confirmed creedal body as claimant (a test fixes the count and that property). Re-claiming them to the communion would give 49 more rows to the pending bodies and would put the Church of the East (not owner-listed) under a scope it cannot unlock (D4), and re-citing the 17 would invent a source, so none was changed.
- D2 to D7 and the narrowed rules are in `tests/test_codex_regressions.py` (round 2 section). Answers that changed in `expected.yaml`: `q_origen_condemnation_rests_on` supported -> tradition_only (its status now comes from the claimant-bound condemns edges, not a hard-coded word). Every other answer is unchanged. `q_communion_restored_after_1054` now answers `claimed`, not `yes`, unless the policy status is supported, and ignores candidate edges.
### Round 3 (Fable's second check of 566693ea)

- New answer status `recorded_unverified`: recorded in the graph from recalled or unverified sources; not a supported answer. An answer made only of unclaimed fact rows is `supported` only when every fact row passes `quote_verified`; otherwise it is `recorded_unverified` and carries `recorded_unverified_fact_rows`. Answers that changed in `expected.yaml`: `q_nicaea_convener_and_attendees`, `q_comma_witnesses`, `q_erasmus_1516_witnesses`, `q_thalia_reached_through_athanasius`, each supported -> recorded_unverified. No other answer changed.
- M1 validator check 42: no unclaimed edge may have the baseline creed node as object (`42 unclaimed_edge_into_baseline_creed`), and an `issues` edge below high confidence needs a claimant. The 381 `issues` edge (e0016) now carries the Acts of Chalcedon as claimant (the record that reports the attribution), still `needs_review` with its debated note; six other medium or disputed `issues` edges (Constantine's two acts, Ephesus canon 7, Toledo III, the Ethiopian canon, Dei Filius) now name the cited source as claimant (the evidence reports it).
- M2: an `orthodox_*` doctrinal_standing is an error unless the edge is `review_status: reviewed` (`25 orthodox_standing_not_reviewed`). M3: on a predicate that needs a claimant, `evidence_checked: true` requires the claimant to be the evidence or an author or issuer of every evidence node (`14 checked_claimant_not_the_evidence_or_its_author`): a Bible verse is not checked evidence for what LDS or Bultmann advocate.
- M4: an owner-listed fixture body with no qualifying reception edge is shown as `pending_evidence_gap` (today the Oriental Orthodox body), never `not_creedal`; it earns no credit and is not a creedal body. The four other bodies stay `pending_owner_confirmation`.
- Minor: no `note` on Book, Chapter, Verse or Passage nodes; the reserved divine labels are exactly God the Father, God the Son, God the Holy Spirit, Father, Son, Holy Spirit, Holy Ghost (whole label, case-insensitive); the phrase guard also lets through "not the <phrase>" and "deny/denies any <phrase>"; the answer policy's Scripture branch of `about_baseline` honours `reception_status`.

- Renamed `thesis.nicaea_250_to_300_bishops` to `thesis.nicaea_more_than_250_bishops` (the source gives a lower bound only).

## What was built (historical, first T990 round)

- 615 nodes, 942 edges, 70 distinct predicates (all 51 pack predicates are used, and every pack class has a node). Size is above the spec target because of Period nodes, the 151-edge canon matrix, the 21 Catholic councils and the provenance nodes.
- Terms are loaded at run time from `ontology_core.yaml` and `packs/custody.pack.yaml` by the validator. The EDGE_FREE and NODE_FREE allowlists are now empty: every edge field and node field is a pack or core term (note, quote, quote_lang, needs_review, evidence_checked, agreed_point, remaining_difference are pack qualifiers; note, stated_book_count and the source-copy properties are pack node properties; list_completeness and source_access are pack facets).
- 361 edges carry a claimant, 56 carry `needs_review` (never at high confidence), 22 are low confidence, 1 is `disputed` (Toledo 589). No verdict fields anywhere. 18 quotes, longest 114 characters, all ancient (Greek and Latin), public-domain, or from the stored public-domain copies.
- Almost every fact is from the builder's recall. Only the 15 edges listed under "Evidence checked" were confirmed in a stored copy. Treat all 56 `needs_review` edges, every low-confidence edge and every `recalled_unverified` source as unverified until a human checks it. 23 items the builder was not sure of are left out and listed in `SKIPPED`.

### Source citation and access (owner requirement: every source cites where we got it, in its metadata)

- Every node of class Work, Witness, ExtraBiblicalSource and ManuscriptImage (and their subclasses) has a `citation` and a `source_access`. Counts by `source_access` over 184 source nodes: recalled_unverified 175, held_copy 7, convention 1 (the Common Era numbering), project_record 1 (the repository's source manifests). None is consulted_online, consulted_print or cited_secondhand, because the builder consulted nothing else. The citation is the node's own label (author, title, date as the builder recalled them); no editor, page or link was added.
- 7 `SourceCopy` nodes (grc-tischendorf8, eng-kjv1769, lat-vulgate-clementine, tanach_us_uxlc, grc-lxx-brenton, sblgnt, grc-tr-boyd) are built at build time from `load_provenance()`, mirroring each manifest (citation, source_url, download_url, publisher, downloaded_at, sha256, licence, licence URL, attribution, manifest path, size, resolved commit where present, rights decision record). Each one `reproduces` an Edition, is `obtainedFrom` a provider node (eBible.org, Tanach.us Inc., Society of Biblical Literature and Logos Bible Software), has a `downloaded` CustodyEvent acting on it, and (after the T990 reconcile) carries `copy_status` held, `rights_class` open and `license_verified`; its storage is the `manifest_path` property, no longer a `keptAt` edge (keptAt is physical custody only). The editions chain to manuscripts (UXLC to the Leningrad Codex, Tischendorf 8 to Codex Sinaiticus, Brenton to Codex Vaticanus, Clementine to the Vulgate). Their evidence is `work.repo_source_manifests` with the manifest path as locator.
- `q_provenance_chain` answers "where did we get the copy behind this evidence, when, under what licence and checksum".

### Evidence checked (read in a stored copy, archives opened read-only in /tmp)

15 of 1000 edges have `evidence_checked: true` (942 in the first round). What was read (each quotation is now bound by `checked_quotes`, see Current state):
- Tischendorf 8 (grc-tischendorf8), 1 John 5:7-8: verse 7 `ὅτι τρεῖς εἰσιν οἱ μαρτυροῦντες,` and verse 8 `τὸ πνεῦμα καὶ τὸ ὕδωρ καὶ τὸ αἷμα, καὶ οἱ τρεῖς εἰς τὸ ἕν εἰσιν.` (short reading). SBLGNT (sblgnt) reads the same.
- Greek Textus Receptus (grc-tr-boyd), 1 John 5:7: `Ὅτι τρεῖς εἰσὶν οἱ μαρτυροῦντες ἐν τῷ οὐρανῷ, ὁ πατήρ, ὁ λόγος, καὶ τὸ ἅγιον πνεῦμα· καὶ οὗτοι οἱ τρεῖς ἕν εἰσι.` (long reading).
- Clementine Vulgate, 1 John 5:7: `Quoniam tres sunt, qui testimonium dant in cælo: Pater, Verbum, et Spiritus Sanctus: et hi tres unum sunt.`
- KJV 1769 (eng-kjv1769), 1 John 5:7: `For there are three that bear record in heaven, the Father, the Word, and the Holy Ghost: and these three are one.`
- UXLC (Leningrad Codex text), Psalms 22:17 (Hebrew numbering): `כִּ֥י סְבָב֗וּנִי כְּלָ֫בִ֥ים עֲדַ֣ת מְ֭רֵעִים הִקִּיפ֑וּנִי כָּ֝אֲרִ֗י יָדַ֥י וְרַגְלָֽי׃` (the word is כָּאֲרִי, "like a lion").
- Brenton Septuagint, Psalm 21:17 (Septuagint numbering): `Ὅτι ἐκύκλωσάν με κύνες πολλοὶ, συναγωγὴ πονηρευομένων περιέσχον με· ὤρυξαν χεῖράς μου, καὶ πόδας,`
- Clementine Vulgate, Psalm 21:17: `Quoniam circumdederunt me canes multi; concilium malignantium obsedit me. Foderunt manus meas et pedes meos;`
- Not checked: Nahal Hever (5/6HevPs). The stored Leningrad text has the "like a lion" form only; the Nahal Hever attestation now cites a recalled work (Flint, 1997), is low confidence and `needs_review`. Metzger's handbook is no longer evidence for the Psalm 22:16 variant (H7).

## Validator (5.2): all nine checks implemented and passing

1 ids and no inverse/deprecated/banned term; 2 domain and range through `broader`; 3 assertion_mode, confidence, resolvable evidence_ref (class must be ScriptureUnit, ExtraBiblicalSource, Work or Witness); 4 required_qualifiers from the pack, enumerated values, node_ref class; 5 claimant not project/graph, tradition assertion needs scope, a tradition claimant must match its scope value; 6 Period chronology and bounds; 7 verdict words in properties, facets and qualifier values (council_standing may say `ecumenical` only with a claimant); 8 Book only for the 66; 9 SKIPPED present, needs_review never high. Mutation tests in the test file prove each check fires (the original 23 plus 21 new ones for the provenance and graph checks).

Added in this round: G1 a convention node (source_access convention) may be evidence only on structural_deterministic edges of followsChronology, liesWithin, usesVersification and correspondsToVerse (the 12 non-structural edges and 10 council locatedAt edges that cited the calendar convention now cite real Works); G2 no orphan node (18 were found and fixed: unused nodes deleted, the rest linked); G3 no two edges equal on every field but id (none found in the current graph); G4 metric `claimant_not_author_of_evidence` = 24 (the nine Athanasius-claimant `subscribesTo` edges are fixed; the remaining 24 are edges where a scholar's claim is evidenced by another scholar's handbook, mostly Ehrman, Parker, Wallace and Westcott and Hort through Metzger, or an opponent's report such as Athanasius on Eusebius's letter); checks 10 to 14 (required node properties, source_access consistency, SourceCopy chain, manifest mirroring, evidence_checked needs a locator and a held copy). Checked edges: 15 of 942.

## Query results (63 queries, one or more per 5.3 bullet, plus q_provenance_chain). All PASS against expected.yaml

**The query tests are retrieval checks, not accuracy checks.** `expected.yaml` and the builder came from the same recall, so a passing query shows that the graph can be searched and that the structure holds, not that a fact is true. Two historical errors (H1, the Hefele and Diekamp attributions reversed, and H2, the "promise" story attributed to Erasmus himself) passed all the tests until the architect's review found them.

A = answer, K = keep apart, X = abstain.

| query | kind | status | rows | result |
|---|---|---|---|---|
| q_nicaea_convener_and_attendees | A | recorded_unverified | 15 | PASS |
| q_nicaea_positions_and_advocates | A | supported | 12 | PASS |
| q_arius_position_cites_own_letters | A | supported | 3 | PASS |
| q_thalia_reached_through_athanasius | A | recorded_unverified | 2 | PASS |
| q_nicene_creed_subscribers_and_refusers | A | supported | 13 | PASS |
| q_nicaea_number_of_bishops | K | tradition_only | 2 | PASS |
| q_arian_party_and_homoians | K | disputed | 11 | PASS |
| q_thalia_full_text | X | no_supported_answer | 0 | PASS |
| q_manuscripts_preserving_arius | A | recorded_unverified | 5 | PASS |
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
| q_sinaiticus_custody_chain | A | recorded_unverified | 8 | PASS |
| q_sinaiticus_present_holders | A | recorded_unverified | 4 | PASS |
| q_sinaiticus_1859_transfer | K | disputed | 4 | PASS |
| q_sinaiticus_place_of_production | K | disputed | 2 | PASS |
| q_sinaiticus_images_and_rights | A | recorded_unverified | 4 | PASS |
| q_comma_witnesses | A | recorded_unverified | 8 | PASS |
| q_comma_editions | A | tradition_only | 7 | PASS |
| q_comma_if_secondary | A | supported | 1 | PASS |
| q_erasmus_why_comma | K | tradition_only | 2 | PASS |
| q_kjv_sources_and_base | A | supported | 3 | PASS |
| q_erasmus_1516_witnesses | A | recorded_unverified | 3 | PASS |
| q_kjv_to_manuscripts_two_hop | A | recorded_unverified | 5 | PASS |
| q_tr_preserved_text | K | disputed | 2 | PASS |
| q_canon_lists_and_metadata | A | disputed | 5 | PASS |
| q_canon_matrix | A | supported | 151 | PASS |
| q_how_many_books | K | disputed | 5 | PASS |
| q_muratorian_date | K | disputed | 3 | PASS |
| q_ethiopian_81_books | X | disputed | 0 | PASS |
| q_reliability_case_and_objections | A | disputed | 6 | PASS |
| q_reliability_counters_both_ways | A | disputed | 6 | PASS |
| q_supporting_arguments_have_a_partner | A | disputed | 3 | PASS |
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
| q_provenance_chain | A | recorded_unverified | 7 | PASS |
Notes on the results that matter:
- X questions abstain correctly: Thalia full text gives `no_supported_answer`; the 81-book Ethiopian list gives `disputed` with no list invented; "is the NT text reliable, yes or no" gives `disputed` with the case and objections and `verdict: null`.
- "Did 1965 restore communion?" is answered by absence: the only `inCommunionWith` edge (Rome, Constantinople) ends in 1053; the 1965 declaration has two `revokes` edges and nothing else.
- Computed answers: Origen's condemnations (543 edict, 553 council) are flagged posthumous from Origen's `datedTo` period (253 to 254); council counts per communion come out 2, 3, 7, 21; KJV to manuscripts walks `translatedFrom` then `basedOnWitness` (GA 1, GA 2, GA 2814, Codex Bezae, GA 61 at low confidence); manuscripts that preserve Arius are found by `quotesWork` then `transmitsWork`.

## Balance checks (5.4)

| check | result | note |
|---|---|---|
| B1 stances for every council 325 to 553 | PASS | Five general councils, each with Catholic, Eastern Orthodox, Oriental Orthodox, Church of the East, Lutheran and Reformed edges; Anabaptist is `not_addressed` (low confidence, `needs_review`, evidence the Dordrecht Confession of Faith) with a note on all five; Lutheran and Reformed on 553 are `not_addressed` too. The 543 home synod is a `local_synod` Council and is excluded by scope (it is not received or rejected by whole traditions); that exclusion is a judgement in the test. |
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
- G3 Graph-ready: PASS with caveats. Qualifiers sit on the edge and the layers stay separate. No free fields remain: the allowlists are empty and every field is a pack or core term.
- G4 Better than keyword search: SUPPORTED but NOT MEASURED. The queries do things text search cannot do (two-hop KJV to manuscripts, posthumous test, council counts per communion, "no" by absence, three abstentions). I did not run a keyword baseline here.
- G5 Interoperable: NOT TESTED. This graph does not map external datasets.
- G6 Honest: PASS on structure, weak on evidence. Every contested fact is two or more claimant edges, no verdict field exists, no tradition is a default, abstention works. The limit is that all facts are recalled, not verified.

## Historical corrections made in this round (architect round 2)

- H1: the fifteen anathemas. Hefele assigned them to the home synod of 543; Diekamp (1899) assigned them to the bishops gathered in 553 before the council formally opened, "not in the council's acts"; Price follows Diekamp. Three issues edges, all `needs_review`.
- H2: the "promise" story is no longer Erasmus's own writing. It is advocated by the later handbook tradition (Metzger, earlier editions; `later_attribution`, `needs_review`); Erasmus's own stated reason (so that no one could accuse him, 1522 Annotations, `needs_review`) is a separate Thesis; de Jonge's no-promise Thesis stays.
- H3 Chalcedon convened by Marcian and the creed of 381 now cite the Acts of Chalcedon, not Socrates or Sozomen. H4 and H5: two quotations dropped that were not in those sources. H6: Tome quotation corrected to "naturae et substantiae, et in unam coeunte personam", `needs_review`, medium. H7: Psalm 22:16 evidence now held copies (above). H8: the Westminster Confession no longer advocates an argument; the argument cites it as authority (claimant Hills). H9: tradition scope for Beza 1598 is reformed and for KJV 1611 anglican. H10: the Pamphilus exemplar edge carries `witness_hand: corrector` (the pack definition of `copiedFrom` is Worker A's). H11: Codex Sinaiticus `keptAt` St Catherine's before 1859 (1844 to 1859, medium, `needs_review`, arrival date unknown); St Petersburg fragments medium and `needs_review`. H12: Ehrman's arguments cite Ehrman's own book; the other reliability arguments are `needs_review`. H13: Shepherd in the Muratorian list is `accepted_secondary`; Athanasius `stated_book_count` is 22 (his stated Old Testament count), not a computed 49; the 1053 event label says "reported"; Valens and Ursacius side with the Homoians from 357.
- Section 2 consequences: `hasSubject` replaces the node property `about`; `list_completeness` replaces `answer_status` on the Ethiopian list; `whole_in_quotation` for Arius's two letters and Eusebius of Nicomedia's letter (the Thalia stays `fragments_in_quotation`); `tradition.reformed rejects Nicaea II` (medium, `needs_review`, Second Helvetic Confession as the recalled evidence); `not_addressed` replaces `disputed` for Anabaptist and for Lutheran and Reformed on 553; Stephanus and Beza are `belongsToTradition` reformed and Erasmus roman_catholic (Person in the domain), all `needs_review`; Erasmus, Stephanus and Beza editions are class Edition; `advocates` periods are the publication period (no "to 2026"); `partiallyAlignsWith` edges carry `agreed_point` and `remaining_difference`.

## T990 reconcile: custody of copies, hosts, licences and standing

Expected values and the builder share one recall (and now one set of fixture fields): a passing test shows the structure holds and that the importer reads the fixtures through one vocabulary, not that the fixtures are right.

**Fixtures** (`fixtures/prior_archives/`, read-only copies, each with a header naming its source path and copy date 2026-12-14; no test reads the original paths): the westcott-hort-introduction item of the trustworthiness archive manifest; sinaiticus_lake_nt_1911 of the manuscript photo catalog; the Irenaeus anf01 PROVENANCE.yaml from the boundary-literature repo; the anf01 row and header of the church-fathers nas_manifest.tsv.

**Importer** (`import_prior_archives.py`): each fixture field is housed by `legacy_term_map.yaml` (fallback: the RECONCILE 3.3 field homes, used only while the map had no entry for a source; the map now has all four). Zero fixture fields lack a map entry (90 leaf fields: 49, 12, 20, 9); `test_every_fixture_field_has_a_home` fails on any that does, and `disagreements()` checks that the importer's handling names the map's canonical term. Two fields are housed in the map but not stored: `graph.event` (hasSubject and debatedIn need a Controversy or Schism node lookup) and the church-fathers `id` (external_ids has no scheme for it). Wrapper keys of the fixture files (schema, generated, task) are not record fields and are not checked.

**Scenarios** (all from the fixtures, nothing added):
- Irenaeus: held wikitext (two licence layers: public domain underlying text, CC BY-SA markup; owner confirmed 2026-12-09) copyOf the Wikisource transcription (download), which is copyOf a Google Books scan (transcription), which reproduces ANF vol. 1. No whole-set sha256 is invented: the six per-file hashes sit in `files`.
- Westcott and Hort: scan hosted by Internet Archive; physical copy holder (Wellesley College Library) is the property `physical_copy_held_by`, not a node or a keptAt edge; md5 and sha1 in `files`; `license_verified` false; the project file is `planned` and a copyOf the scan.
- anf01 CCEL PDF: translation layer open, digital_file layer personal_use, so node `rights_class` personal_use (the row says both); `license_verified` false.
- Lake facsimile: `hostedBy` Internet Archive; the holder is reached through `depicts` then `keptAt` (British Library Add MS 43725). The Codex Sinaiticus Project facsimile is `hostedBy` the British Library, not keptAt.
- Standing (CUQ37): five dated `receives` and `rejects` edges with `doctrinal_standing`, two claimants per position, all `unreviewed` and `needs_review`; no node carries a standing. condemns subjects are now Councils or Decrees (two imperial edicts were added; the Oriental Orthodox refusal of Eutyches became a `rejects` with standing). The four old `translation_approach` formal values are formal_equivalence.

**New validator checks (15 to 22)**: keptAt never on an image, facsimile or source copy; a held SourceCopy meets the pack's conditional requirements (a one_of group with files needs a sha256 on every files entry); rights_class equals the most restrictive layer; canonical_claim and can_override_scripture false; doctrinal_standing only on allowed predicates with claimant, tradition_scope and evidence_ref and never on a node; a project-record claimant never carries normative_position; review_status and needs_review agree; copyOf has no cycle. Also typed checks for the new node-property types and enums, a metric of copies with `license_verified` false (5 of 13), and no code waiver (see Terms lacked). Each check has a mutation test.

**New queries**: `q_copy_chain` (CUQ35), `q_host_vs_holder` and `q_host_vs_holder_scan` (CUQ34), `q_licence_layers` (CUQ36), `q_standing_by_tradition` (CUQ37, keep apart).

**Terms lacked**: (1) resolved by the pack (round 3): `source_url` is required only of held, planned and link_only copies and an upstream copy needs `source_url` or a `note`; the validator waiver is deleted and the Google Books scan carries a note. (2) resolved: the held rule asks for one_of `sha256` or `files`, and the validator requires a sha256 on every files entry when files is used; the special case in check 16 is deleted. (3) No external_id scheme for the church-fathers manifest id (the map names external_ids, the pack lists no scheme). (4) The map sends `graph.event` to hasSubject and debatedIn, which need a node lookup (not stored). (5) The held-copy rights decision of the repo's own manifests gives `license_verified` only through the owner decision record; sblgnt and uxlc have none, so they stay false.

## Terms still lacked or awkward

- No claimant for a convention (the owner declined; a reference Work is cited). No `academic_historical` tradition_scope (owner-gated). Thinker is not an Agent, so a scholar cannot be a participant and a Person cannot be `heldBy` a reading; `datedTo` does not take a Thinker. The core Work definition ("outside the 66-book Book class") is read by this pack as "not a Book", not a canon verdict; a core wording change is owner-gated. Repository is a PeopleGroup, odd for a download site. Interpretation cannot be the subject of `belongsToTradition` (core `heldBy` covers it).
- Still awkward: `council_scope` has no value for councils the Catholic Church counts as general but the East does not; `rejects` carries `council_standing: not_binding` for non-reception; `participatesIn` has no way to say "sent legates" except `attendee_role: legate`; a `keptAt` for a partnership such as codexsinaiticus.org uses the British Library with a note.

## Left out (SKIPPED)

32 items; see the list in `build_custody_graph.py` and the graph JSON. The largest: Matthew and Mark in the Muratorian list, the Ethiopian 81-book list, Trent's total, a Council of Ephesus 449 node, own writings by Eutyches, a Church of the East schism, shelfmarks and leaf counts for Sinaiticus, the date Sinaiticus reached St Catherine's, licences of the digital images (recorded as `unknown`), the Nahal Hever reading, and most Erasmus manuscripts.

## Baseline guard (T990, GUARD.md part 2)

Owner requirement: the graph must not "all of a sudden accept Latter-day Saints and other ideas or theology from non-creedal churches", and there must be "no sneaky back door for liberal theology". Views outside the creedal baseline are RECORDED (attributed, dated, sourced, needs_review) and never become the baseline or appear unattributed. Every list the checks use (creed node ids, claimant and evidence classes, scopes, forbidden keys and phrases, the creedal test) is read from the pack's `baseline` block at run time; the pack is owner-gated and the block is `status: proposed` with OD-1, OD-4, OD-5 and OD-6 pending.

**Checks added to validate_custody_graph.py**: 23 baseline_ref only on listed ids and classes, no forbidden key or phrase on a node or edge; 24 exactly the three DivinePerson nodes, every edge touching one has a claimant and is not a candidate; 25 standing needs a Communion, Council or Tradition claimant, creed, decree or canon-list evidence, an allowed mode, never a candidate; 26 orthodox_core, orthodox_permitted_diversity and disputed_within_orthodoxy need a claimant that passes the creedal test; 27 no scope borrowing (a claimant's tradition_scope is one it belongs to) and no umbrella scope for a claimant that fails the test; 28 non-confessional scopes (academic, rabbinic) never with asserted_by_tradition, a standing qualifier or normative_position, and the claimant is a named Thinker or Work; 29 no candidate carries a status qualifier, no condemns, receives, rejects or heldBy edge is a candidate, and `condemns_mode` (a condemns edge is asserted_by_source or reviewed_semantic); 30 heldBy to a Tradition cites a CreedalText, Decree or CanonList, classifiedAs on a doctrine, typology or canon_status axis has claimant and scope; 31 ScriptureUnit evidence or claimant resolves to one of the 66, a list of a non-creedal issuer lists Work or ExtraBiblicalSource nodes; 32 every Translation has a translatorOf and a translatedFrom or a note; 33 an edge on a project-record or adapter-dataset source is never reviewed_semantic; and the authorOf claimant rule (more than one author, or an ExtraBiblicalSource). The creedal test is derived from the graph (`creedal_bodies`): a `receives` edge to the 381 creed, reception_status received, claimant the subject itself, CreedalText or Decree evidence, review_status reviewed or review_pending, listed by the owner (or a pending fixture body), and no `rejects` edge to that creed.

**Graph changes (historical, superseded by the codex-review fix: the Catholic and Reformed `heterodox` rejections and the 1990 Oriental Orthodox reception were removed or re-reasoned, see Current state)**: the 381 creed id is now `creed.nicene_constantinopolitan_381` (the id the block names). Five bodies have a reviewed `receives` edge to it with their own evidence: the Catholic Church (Latin text), the Eastern Orthodox (the Chalcedonian Definition that recites it), the Oriental Orthodox (the 1990 agreed statement), the Lutheran tradition (Book of Concord) and the Reformed tradition (Belgic Confession). The Book of Concord and Belgic Confession are now CreedalText nodes. Three DivinePerson nodes, each tied to a controversy about them. The Latter-day Saint view (T1, dp.father_body_flesh_and_bones, Doctrine and Covenants 130:22) and the Bultmann view (T2, dp.resurrection_not_a_bodily_event) are recorded with their own claimant and evidence, no tradition_scope, no standing, needs_review; Catholic and Reformed rejections carry `heterodox` as those claimants' own readings, low confidence. Every Translation has a translatorOf edge (groups where no person is named). The Oriental Orthodox refusal of Eutyches now cites the 1990 statement, a Decree. Four heldBy edges to schools and traditions, the Hills evangelical scope and thirteen academic scopes on person, edition and repository claimants were dropped (see SKIPPED).

**Queries**: `_row` raises ValueError when a claimant is required and missing; `creedal_bodies()` and `standing_rows()` (claimant, scope, evidence, `claimant_is_creedal`); `_ok` applies the answer_status_rule, so sixteen answers that were `supported` are now `tradition_only` or `disputed` in expected.yaml; `q_ps22_interpretations` and `q_canon_matrix` give one row per claim with its claimant; new `q_lds_position_recorded` and `q_liberal_position_recorded`.

**Tests**: tests/test_baseline_guard.py holds T1 to T3 and F1 to F17 (F12 and F17 are pack-side; the graph-side analogue is a forbidden key on a node), one mutation each naming its check, plus per-check tests.

### Limits of the guard (stated plainly)

- The forbidden-phrase list is a tripwire, not proof. It catches the listed wordings (case-insensitive); a view made default in other words is not caught. Review of labels and notes stays a human task.
- A formally creedal church with liberal teachers still counts as creedal. The creedal test looks at what the body receives in its own documents, not at what its individual members teach. The protections there are that an individual cannot confer standing (check 25: only a Communion, Council or Tradition can claim it) and that a tradition's holding needs a confessional document (check 30).
- The creedal test passes a body that receives the 381 creed. It does not test the Filioque (OD-5 pending) or Chalcedon; Chalcedon is recorded per communion.
- The five creed-reception edges (Catholic, Eastern Orthodox, Oriental Orthodox, Lutheran, Reformed) are `review_pending`, `needs_review: true`, reviewer_ref "none; builder fixture, awaiting owner (OD-6)", no `reviewed_at`: pending, not reviewed. The creedal test is not self-assertable: a body counts only if it is in `owner_confirmed_bodies` (empty) or `fixture_pending_bodies` (these five) AND has the qualifying receives edge; any other subject with such an edge is error `26 creedal_reception_not_owner_listed`. OD-6 (owner confirms the list, each after checking its confession against a held printed source) is pending.
- Claimant routes closed (architect must-fixes): check 34 (a ScriptureUnit or baseline creed node may be claimant only on its own edge or a structural_deterministic one; the answer_status rule applies the same condition); check 27 now covers Work, Person and Agent claimants (scope only through the author's belongsToTradition, never an umbrella scope unless creedal) and counts a belongsToTradition edge only when claimed by the Tradition or a creedal body, never by the subject itself. Edges whose Work or Person claimant had no such membership lost their tradition_scope in the builder (see SKIPPED). Three answers that hard-coded `supported` (q_creed_texts_and_changes, q_filioque_timeline, q_ps22_v16_variant) now go through the answer rule and are `tradition_only`; q_thalia_full_text, q_comma_witnesses, q_origen_condemnation_rests_on, q_1965_declaration carry a comment justifying the unrouted status.
- The three rejections of the LDS and Bultmann positions are the builder's inference from a document, attributed to the claimant, unreviewed; valid_during starts 1843 (both LDS rejections) and 1941 (Bultmann).
- The Church of the East and the Ethiopian Orthodox Church have no creedal text or decree in the graph, so they are not creedal-tested and carry no standing edge. That is a gap in the test data, not a finding about them.
- The checks measure structure, not truth. A wrong claim with a proper claimant and evidence still passes; needs_review and the evidence_checked flag are the controls for that.
