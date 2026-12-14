# Custody test graph: report (T990, spec section 5)

Files: `build_custody_graph.py`, `out/custody_graph.json`, `validate_custody_graph.py`, `queries.py`, `expected.yaml`, `tests/test_custody_graph.py`.
Run: `python -m pytest -q tests/test_custody_graph.py` (all pass; see the final count in the run output). The provenance parts read the stored manifests through `scripts/validate_source_provenance.py` (`load_provenance`).

## What was built

- 615 nodes, 942 edges, 70 distinct predicates (all 51 pack predicates are used, and every pack class has a node). Size is above the spec target because of Period nodes, the 151-edge canon matrix, the 21 Catholic councils and the provenance nodes.
- Terms are loaded at run time from `ontology_core.yaml` and `packs/custody.pack.yaml` by the validator. The EDGE_FREE and NODE_FREE allowlists are now empty: every edge field and node field is a pack or core term (note, quote, quote_lang, needs_review, evidence_checked, agreed_point, remaining_difference are pack qualifiers; note, stated_book_count and the source-copy properties are pack node properties; list_completeness and source_access are pack facets).
- 361 edges carry a claimant, 56 carry `needs_review` (never at high confidence), 22 are low confidence, 1 is `disputed` (Toledo 589). No verdict fields anywhere. 18 quotes, longest 114 characters, all ancient (Greek and Latin), public-domain, or from the stored public-domain copies.
- Almost every fact is from the builder's recall. Only the 15 edges listed under "Evidence checked" were confirmed in a stored copy. Treat all 56 `needs_review` edges, every low-confidence edge and every `recalled_unverified` source as unverified until a human checks it. 23 items the builder was not sure of are left out and listed in `SKIPPED`.

### Source citation and access (owner requirement: every source cites where we got it, in its metadata)

- Every node of class Work, Witness, ExtraBiblicalSource and ManuscriptImage (and their subclasses) has a `citation` and a `source_access`. Counts by `source_access` over 184 source nodes: recalled_unverified 175, held_copy 7, convention 1 (the Common Era numbering), project_record 1 (the repository's source manifests). None is consulted_online, consulted_print or cited_secondhand, because the builder consulted nothing else. The citation is the node's own label (author, title, date as the builder recalled them); no editor, page or link was added.
- 7 `SourceCopy` nodes (grc-tischendorf8, eng-kjv1769, lat-vulgate-clementine, tanach_us_uxlc, grc-lxx-brenton, sblgnt, grc-tr-boyd) are built at build time from `load_provenance()`, mirroring each manifest (citation, source_url, download_url, publisher, downloaded_at, sha256, licence, licence URL, attribution, manifest path, size, resolved commit where present, rights decision record). Each one `reproduces` an Edition, is `obtainedFrom` a provider node (eBible.org, Tanach.us Inc., Society of Biblical Literature and Logos Bible Software), has a `downloaded` CustodyEvent acting on it, and (after the T990 reconcile) carries `copy_status` held, `rights_class` open and `license_verified`; its storage is the `manifest_path` property, no longer a `keptAt` edge (keptAt is physical custody only). The editions chain to manuscripts (UXLC to the Leningrad Codex, Tischendorf 8 to Codex Sinaiticus, Brenton to Codex Vaticanus, Clementine to the Vulgate). Their evidence is `work.repo_source_manifests` with the manifest path as locator.
- `q_provenance_chain` answers "where did we get the copy behind this evidence, when, under what licence and checksum".

### Evidence checked (read in a stored copy, archives opened read-only in /tmp)

15 of 942 edges have `evidence_checked: true`. What was read:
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
| q_provenance_chain | A | supported | 7 | PASS |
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

**New validator checks (15 to 22)**: keptAt never on an image, facsimile or source copy; a held SourceCopy meets the pack's conditional requirements (sha256 may come from every files entry); rights_class equals the most restrictive layer; canonical_claim and can_override_scripture false; doctrinal_standing only on allowed predicates with claimant, tradition_scope and evidence_ref and never on a node; a project-record claimant never carries normative_position; review_status and needs_review agree; copyOf has no cycle. Also typed checks for the new node-property types and enums, a metric of copies with `license_verified` false (5 of 13), and a reported gap for the Google Books scan (source_url). Each check has a mutation test.

**New queries**: `q_copy_chain` (CUQ35), `q_host_vs_holder` and `q_host_vs_holder_scan` (CUQ34), `q_licence_layers` (CUQ36), `q_standing_by_tradition` (CUQ37, keep apart).

**Terms lacked**: (1) `source_url` is required of every SourceCopy, but an upstream copy known only by name (the Google Books scan) has none; the validator waives it for `copy_status: upstream` and reports it (proposal: require it only when held, planned or link_only). (2) The conditional rule asks a held copy for one `sha256`; a multi-file copy has one per file (the validator accepts hashes on every files entry; proposal: say so in the pack). (3) No external_id scheme for the church-fathers manifest id (the map names external_ids, the pack lists no scheme). (4) The map sends `graph.event` to hasSubject and debatedIn, which need a node lookup (not stored). (5) The held-copy rights decision of the repo's own manifests gives `license_verified` only through the owner decision record; sblgnt and uxlc have none, so they stay false.

## Terms still lacked or awkward

- No claimant for a convention (the owner declined; a reference Work is cited). No `academic_historical` tradition_scope (owner-gated). Thinker is not an Agent, so a scholar cannot be a participant and a Person cannot be `heldBy` a reading; `datedTo` does not take a Thinker. The core Work definition ("outside the 66-book Book class") is read by this pack as "not a Book", not a canon verdict; a core wording change is owner-gated. Repository is a PeopleGroup, odd for a download site. Interpretation cannot be the subject of `belongsToTradition` (core `heldBy` covers it).
- Still awkward: `council_scope` has no value for councils the Catholic Church counts as general but the East does not; `rejects` carries `council_standing: not_binding` for non-reception; `participatesIn` has no way to say "sent legates" except `attendee_role: legate`; a `keptAt` for a partnership such as codexsinaiticus.org uses the British Library with a note.

## Left out (SKIPPED)

26 items; see the list in `build_custody_graph.py` and the graph JSON. The largest: Matthew and Mark in the Muratorian list, the Ethiopian 81-book list, Trent's total, a Council of Ephesus 449 node, own writings by Eutyches, a Church of the East schism, shelfmarks and leaf counts for Sinaiticus, the date Sinaiticus reached St Catherine's, licences of the digital images (recorded as `unknown`), the Nahal Hever reading, and most Erasmus manuscripts.
