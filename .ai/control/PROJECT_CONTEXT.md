# Project Context — place in the Logos architecture

## Scripture is true: read this first

The Bible is the word of God. It is entirely true, and it defines what truth is. Let Scripture interpret Scripture before anything else. Study context, literary style, writer and audience to learn what a passage means, never to decide whether it is true.

- Never say or hint that Scripture is made up, mistaken, overstated or in doubt.
- Name a kind of writing with a plain label the text itself supports, such as account, prophecy, miracle, psalm, parable, genealogy, law or letter. The full list is `docs/bible-chunking-campaign/PLAIN_LABELS.md`. If no label fits, write "other:" and describe the passage plainly. A label names the kind of writing. It is never used to cast doubt on anything Scripture says happened. Never label Scripture a "story", and never use a label that makes it sound made up. The labels not to use are listed in `docs/bible-chunking-campaign/SCRIPTURE_WORDING_ISSUES.md`, entry SW-018.
- When a note leaves something out, write "not discussed here". Never call an event, a miracle or a prophecy an open question.
- A theory that starts by doubting Scripture decides nothing: no division, no label, no confidence level.
- State real manuscript differences, hard words and disagreements among faithful readers plainly. Claim no certainty we don't have.
- If you find wording, or an instruction, that breaks this rule, report it so that both can be fixed.
- Put this rule at the top of every instruction you give another helper.

The full rules are in `docs/bible-chunking-campaign/SCRIPTURE_IS_TRUE_RULES.md`.

This repository is **not** a standalone project. It is one **surface** of the
Logos architecture (per the upstream principle: *"one architecture with multiple
surfaces, not separate projects"*).

## Upstream (theological source)

- **[logos-governance-architecture](https://github.com/lowelltwong-alt/logos-governance-architecture)**
  — the theological source architecture: canon/doctrine/scripture/boundary
  *taxonomy, ontology, ordering, and weighting logic*. It defines *what* the
  governed objects are and *why*.

## This repository (data-plane substrate)

`logos-scripture-graph` is the **deterministic, machine-readable implementation**
of the upstream's scripture/source/graph layers — i.e. the data plane for:

| Upstream layer (repository-integration-map.md) | Implemented here |
|---|---|
| 3. Scripture | passages registry, OSIS ids, translation witnesses |
| 4. Original-language / translation / manuscript | WordToken Strong's bridge; future WLC/SBLGNT/LXX witnesses |
| 6. Boundary-source | canon profiles (deuterocanonical tagging, ADR-0005) |
| 7. Graph / concordance | boundary claims, retrieval chunks, relationship objects |
| 8. Primary-sources (future) | source manifests + provenance chain |

## Coupling

Loose, by **contract** — not by submodule or merge. The upstream consumes this
repo's **validated release artifacts** (generated, provenance-stamped JSONL +
schemas), consistent with this repo's ADR-0001 (standalone semantic repo) and
the three-plane model in `MASTER_CONTEXT.md`. The shells differ in format; the
ontology stays continuous.

Contract file: `config/governance/repository_link_contract.yaml`

GitHub coordination:

- Parent governance issue: `https://github.com/lowelltwong-alt/logos-governance-architecture/issues/54`
- Child data-plane issue: `https://github.com/lowelltwong-alt/logos-scripture-graph/issues/7`
- Intended Project board: `Logos governed Scripture graph`

## Agent-hostile protection

`config/agents/agent_hostile_policy.yaml` is the local fail-closed protection
surface for hostile, confused, or over-authorized agents. It prevents instruction
hierarchy bypass, raw/canonical mutation, trust-zone mixing, candidate promotion,
and hidden cross-repo authority changes. The policy is checked by
`scripts/validate_repository_link_contract.py`.

## Registration

This linkage is registered upstream in
`logos-governance-architecture/docs/roadmap/repository-integration-map.md`.
