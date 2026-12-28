# Response to the Codex review of T990 / PR 232 (revision 4076b522)

Date: 2026-12-15. Task T990. Review packet: `T990-PR232-review-4076b522.md` and its evidence, scholarship and
spiritual-realm companions (held by the owner; companion SHA-256 values matched the packet's integrity table).

## How the review was checked

1. **Replay.** The packet's single Python replay was run unchanged from the repository root at 4076b522. Its 276
   output lines matched the captured output byte for byte. Every High finding reproduced.
2. **Independent read.** A separate Fable reviewer read the packet and the code at 4076b522 without our
   conclusions. It agreed with H1 to H6 (H3 partly) and found issues Codex missed (listed below).
3. **Fixes in three rounds.** Each round was checked by Fable with fresh adversarial mutations. The rounds are
   commits 1b56a26e, 566693ea and the round-3 commit. Fable's attack scripts were re-run as acceptance tests.
4. **Regression suite.** `tests/test_codex_regressions.py` covers each attack on both a fresh id and the named
   fixture. It also has positive controls: LDS and Bultmann positions recorded with their own claimant, legitimate
   abstention, and a legitimate `baseline_ref`.

Owner decisions OD-1 to OD-6 are unchanged. `owner_confirmed_bodies` is still empty and the five fixture bodies
are still pending. No change to `data/raw`, `ontology_core.yaml`, `predicate_registry.yaml` or `MASTER_CONTEXT.md`.

## High findings

| ID | Status | What changed |
|---|---|---|
| H1 manufactured support | Closed | **Validator, check 34.** A creed or Scripture node is a claimant only on structural edges, or on its own text through `self_attestation_predicates` with evidence equal to itself.<br>**Checks 29 and 40.** A candidate never carries `normative_position`, and a claimant must be bound to the row: it is the subject, the evidence, or the author or issuer of the evidence. `attribution_basis` alone no longer binds.<br>**Answer layer.** One answer policy (`answer_policy.py`) serves every query. `supported` needs a confirmed body speaking about the baseline itself, or structural rows. Fact-only answers from unverified sources are `recorded_unverified`. A verified quotation of someone's own words is `attributed` and never reads as endorsement. |
| H2 pending bodies as credentials | Closed | **Creedal state** has four values: confirmed, pending_owner_confirmation, pending_evidence_gap and not_creedal. Only confirmed counts. Pending standing is reported as a metric.<br>**Standing rules.**<br>- Every standing value, `heterodox` included, needs a listed body.<br>- The subject must be the claimant.<br>- `rejects` cannot carry `orthodox_*`, and `receives` cannot carry `heterodox`.<br>- `orthodox_*` needs `review_status: reviewed`.<br>- Backdating is rejected.<br>**Scope.** Membership unlocks a scope only if it is not a candidate, is not adapter or project-record sourced, overlaps in time, and the body is owner-listed or the membership is reviewed. |
| H3 identity | Closed for the English versification | **Canon.** Book ids and labels are pinned to the 66-book canon list. Verse and chapter coordinates are bounded by the held verse index, and `liesWithin` must match the prefix.<br>**Creed.** The 381 creed is pinned by recension, language, `filioque: false`, dates, label and citation. No `note` is allowed on creed or Scripture nodes.<br>**Divine persons.** Their labels are reserved, and equivalence edges to them are rejected.<br>**Marker.** A legitimate `baseline_ref` now validates. |
| H4 builder inference in a church's mouth | Closed | **Removed edges.** The three church-voiced rejections are gone. The absence of a dated act is now a recorded gap, so nothing is fabricated.<br>**Kept positions.** The LDS and Bultmann positions remain, each with its own claimant and text.<br>**Corrections.** Dei Filius is dated 1870. The 1989 and 1990 Eastern and Oriental Orthodox commission texts no longer serve as either church's standing act. |
| H5 evidence not bound to bytes | Closed | **`checked_quotes`.** Each entry carries evidence, archive member, verse `ref`, quote and `quote_sha256`. The validator re-reads the held archive read-only.<br>**`assertion_sha256`.** It binds subject, predicate, object, claimant and locator.<br>**Evidence rules.** Every piece of evidence on a checked edge must be held. On a claimed edge, the claimant must be the evidence or its author.<br>**Copies and images.** A held copy needs its manifest, and an image needs `image_rights`. |
| H6 order and time sensitivity | Closed | **Canon matrix.** It is keyed per edge and reports conflicts.<br>**Communion question.** It asks about the requested year, separates an explicit denial from no evidence, excludes candidates, and answers "claimed" rather than "yes" unless the result is supported.<br>**Other fixes.** The earliest witness is returned as a range. No claimant is synthesized. A dispute comes only from incompatible assertions.<br>**Permutation test.** Reversed order and three seeded shuffles give identical answers. |

## Medium and low findings

- **M1, stable keys.** Partly addressed. Edges now carry `assertion_sha256` and checked quotes are content-bound. Changing the core identifier patterns needs the owner gate, so the fixture ids remain aliases.
- **M2, Thinker and Person as roles.** Agreed, but this is a core change behind the owner gate. Deferred.
- **M3, closed shapes.** Done:
  - shape gate (stage 0);
  - acyclic strict orders and derivations;
  - Council removed from the standing claimant classes, so the pack matches the core claimant type;
  - `attribution_basis` rejected where a predicate does not declare it.
- **M4, root keys and free values.** Done:
  - the graph root is closed;
  - facet values are bound to their axes;
  - `answer_status` is computed only and is an error when stored;
  - verdict prefixes and phrases are checked with word boundaries and negation allowances.
- **M5, pack split.** Agreed. Deferred until an independent specialist pack arrives.
- **M6, prior-work completeness.** Done for the artifact inventory: removing any of PW01 to PW34 now fails, and stale `decision_pending` keys were removed. The field-level difference report against predecessor repos is deferred.
- **M7, retrieval benchmark.** Not rerun. Deferred.
- **L1, counts.** Old counts in the REPORT and ADR-0013 are labelled historical. The SourceCopy example now uses `hostedBy`, not `keptAt`.
- **L2, naming.** Deferred to the specialist work.

## Historical corrections (review section 5)

All of these are recalled and marked `needs_review` until a held copy is checked.

- **Nicaea.** Eusebius's figure is "more than 250", a lower bound only. The node is renamed `thesis.nicaea_more_than_250_bishops`. The figure 318 stays a separate attributed tradition.
- **Sinaiticus.**
  - 1859: removal by Tischendorf.
  - 1862: presentation to the Tsar; the Foreign Ministry held it until 1869.
  - 1869: transfer to the Imperial Public Library.
  - The 1883 and 1911 lots are separate nodes.
- **Athanasius, Festal Letter 39.** `count_scope` records that 22 is the Old Testament grouping, not a canon total.
- **1973 declaration.** It covers only the Coptic Orthodox Church. No family-wide Oriental Orthodox act is held, and that is recorded as a gap.
- **Origen, 553.** The fifteen anathemas are issued by a separately named pre-council gathering. The council issues the fourteen.
- **381 reception edges.**
  - Catholic and Eastern Orthodox reception is evidenced by Chalcedon (451), which recites the creed.
  - The Oriental Orthodox edge no longer cites the creed as evidence of its own reception, which was circular. Its state is `pending_evidence_gap`.

## Where we disagree with the review, and why

1. **"Put the comparison on an Argument with the analyst as claimant" (H4).** In this fixture the analyst is the
   builder. A builder is not a claimant (`NOT_A_CLAIMANT`), and OD-4 requires a named scholar. We removed the
   inferred acts and recorded the absence as a gap instead.
2. **"A displayable supported attribution" (H1).** We use a separate `attributed` status, not `supported`, so that
   a verified quotation of, for example, Doctrine and Covenants can never read as support.
3. **"Pending ... never a positive credential" (H2).** We agree on credit. But treating pending as nothing would
   erase OD-6's pending list and the recorded dissent. Pending is therefore its own visible state with zero
   privileges.
4. **"Fictional positive test in an isolated simulation."** Plain test-local fixtures do this. A simulation layer
   adds surface and no protection.
5. **SQLite or RDF named-graph persistence.** This shows feasibility only. It is not a T990 deliverable, and no
   store is chosen.
6. **"Keep the baseline independent of data a pack can supply."** We agree in principle. Moving the baseline out of
   `custody.pack.yaml` is an owner-gated ADR change, not a silent refactor, so it is proposed and not done. The
   same applies to core disjointness axioms, Thinker/Person roles and the identifier patterns.
7. **Overstatements.** In the H2 cases the aggregate answer stayed `disputed`; the harm was the row-level flag. A
   pack-level creed swap was already caught by `tests/test_baseline_guard.py`. Neither changes the fix.

## What the review missed (found by Fable and fixed)

- Negative standing (`heterodox`) had no creedal gate, so a non-creedal body could brand a Nicene position heterodox.
- The creed-reception edges that confer creedal status had wrong evidence and dates (Catholic from 1014, Oriental
  Orthodox from 1990 via an Eastern and Oriental Orthodox commission text).
- Unclaimed "fact" rows produced `supported`, for example an unclaimed false issuer of the 381 creed.
- A held Bible verse could stand as checked evidence for someone's doctrine.
- `attribution_basis` was a blanket escape from claimant binding.

## Open items for the owner

- **OD-6 source check.** The Lutheran, Reformed and Catholic reception edges point at the no-Filioque 381 node.
  Their notes say these bodies use the Western text with the Filioque, which is modelled as a separate edge to
  `creed.latin_with_filioque`. When each confession is checked, the owner decides whether receiving the 381 creed
  in its Western form passes the creedal test. This was not decided here.
- **Unbound rows.** About 66 existing rows are flagged `attribution_unbound` and capped at `tradition_only`. Most
  are a `tradition.*` claimant speaking for its own communion. Re-claiming them to the communion, or repairing
  their sources, is a later data pass.
- **Known limits.**
  - Verse bounds are checked only against the English (WEB) index. Hebrew, LXX and Vulgate numbering get book and
    integer checks only.
  - `checked_quotes` is declared as a string container, because a structured value type needs a core-checker
    change.

## Suggested next steps

Then the specialist work, in the review's order:
1. mention and scheme support;
2. Psalm 82 and angelic ranks (spiritual companion);
3. an archaeologist's stratigraphy;
4. a corrected scribal hand;
5. a held-out retrieval comparison.

Each should be its own pack, with reviewers qualified for that field.
