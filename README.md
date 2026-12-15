# Logos Scripture Graph Repository

A reproducible data pipeline that turns public-domain Bible source files into
structured, provenance-tracked records for search and retrieval-augmented generation (RAG).

## What it does

Most RAG systems split text by token count or by verse, which cuts sentences, poems and
arguments in half. This project asks a harder question: where does a unit of meaning
actually start and stop, and can that decision be recorded, reviewed and reproduced?

- **Deterministic ingest.** One command parses the committed World English Bible USFM
  archive into 31,103 verse-level passages, 677,686 word tokens with Strong's numbers,
  1,130 footnotes and 283 section headings. The raw archive is checksummed and never edited.
- **Meaning-aware chunking.** The chunker groups verses into narrative, poetic and
  discourse units instead of fixed windows, and each chunk records the policy version
  and source range that produced it.
- **Multi-model review with a paper trail.** Several AI models chunk the same book
  independently, a different model reviews the result, and disagreements are logged
  as decisions. Nothing is promoted to "reviewed" without a recorded human gate.
- **Validation as the contract.** JSON Schemas, about 2,000 tests and a validation suite
  run in CI on every pull request. A change that breaks provenance, licensing or schema
  rules fails the build.

Status: the ingest, schemas and baseline chunker run end to end today. The whole-Bible
chunking campaign is in progress (more than half of the 66 books closed in the current pass) and its
output is a research candidate, not a finished dataset. See
[`docs/bible-chunking-campaign/README.md`](docs/bible-chunking-campaign/README.md).

## Quickstart

Requires Python 3.11 or newer. The only dependencies are `pytest`, `pyyaml` and `jsonschema`.

```bash
git clone https://github.com/lowelltwong-alt/logos-scripture-graph
cd logos-scripture-graph
pip install -e ".[validate,test]"

# 1. Build the canonical records from the raw archive (about 30 seconds)
python pipelines/ingest/usfm_importer.py --canonical-66-filter

# 2. Chunk the text into meaning units
python pipelines/chunking/chunker.py \
  --passages data/canonical/scripture/passages/passages.jsonl \
  --witnesses data/canonical/translations/eng-web/translation_witnesses.jsonl \
  --out build/chunks.jsonl

# 3. Run the tests (about 5 minutes)
python -m pytest -q
```

Step 2 writes one JSON object per chunk. A shortened example:

```json
{
  "id": "chunk--eng-web--chunk-policy-v0.1.0--narrative--Gen.1.1--Gen.2.17--00001",
  "type": "RetrievalChunk",
  "chunk_kind": "narrative_unit",
  "genre": "narrative",
  "source_text_id": "eng-web",
  "osis_start": "Gen.1.1",
  "osis_end": "Gen.2.17",
  "text": "In the beginning, God created the heavens and the earth. ..."
}
```

A few test files depend on archived research inputs that are not in the repository, or
on native Windows. A plain `python -m pytest` leaves those out and says so in its header.
`python scripts/run_profiled_pytest.py` runs the strict release profile with every test.

## How the repository is organized

| Path | Contents |
|------|----------|
| `data/raw/` | Immutable source archives with checksummed manifests |
| `pipelines/` | Ingest, chunking and validation pipelines |
| `schemas/` | JSON Schemas for every record type |
| `config/` | Chunking policy, source registry and agent routing |
| `eval/` | Chunking gold sets and scorecards |
| `tests/`, `scripts/` | Test suite and validators that CI runs |
| `.ai/` | Task ledger, handoffs and decision records for AI-assisted work |
| `docs/` | Architecture, chunking design and decision records |

## Project context

This repository is the governed semantic substrate for a Bible knowledge graph, concordance, chunking system, and retrieval layer.

It is intentionally **not** the agent runtime. The future agent/orchestration harness should live in a separate runtime repo and call this repository through explicit contracts, generated artifacts, and validated releases.

For a ministry- and employer-facing explanation of the entire project family, present
capabilities, technical depth, M7/M8 research lanes, release maturity, and the path from
local read-only MCP to a future remote server, start with
[`docs/architecture/PUBLIC_PROJECT_OVERVIEW.md`](docs/architecture/PUBLIC_PROJECT_OVERVIEW.md).

> **Project context:** this repo is the **data-plane substrate** of the
> [logos-governance-architecture](https://github.com/lowelltwong-alt/logos-governance-architecture)
> project — the deterministic, machine-readable implementation of its scripture /
> translation / boundary-source / graph layers. See
> [`.ai/control/PROJECT_CONTEXT.md`](.ai/control/PROJECT_CONTEXT.md). Coupling is by
> contract (validated release artifacts), not submodule.

GitHub coordination is tracked by paired issues:

- upstream governance parent: [logos-governance-architecture#54](https://github.com/lowelltwong-alt/logos-governance-architecture/issues/54)
- downstream data-plane child: [logos-scripture-graph#7](https://github.com/lowelltwong-alt/logos-scripture-graph/issues/7)

The deterministic local contract is
[`config/governance/repository_link_contract.yaml`](config/governance/repository_link_contract.yaml).
This repo consumes upstream governance meaning; it does not silently redefine it.

This repo also enforces a local mirror of the upstream governance dependency map at
[`.ai/control/governance_dependency_map_mirror.yaml`](.ai/control/governance_dependency_map_mirror.yaml).
The upstream governance dependency map remains the source of truth at
`logos-governance-architecture/governance/GOVERNANCE_DEPENDENCY_MAP.yaml`; this repo only mirrors
and validates the child-repo obligations.

## Start here (table of contents)

Every human or AI contributor must follow this read order:

| # | File | Purpose |
|---|------|---------|
| 1 | [`AI_FRONT_DOOR.md`](AI_FRONT_DOOR.md) | Entry point, modes, validation gates |
| 2 | [`docs/architecture/PUBLIC_PROJECT_OVERVIEW.md`](docs/architecture/PUBLIC_PROJECT_OVERVIEW.md) | Public mission, capability, maturity, branch, and MCP overview |
| 3 | [`AI_TABLE_OF_CONTENTS.md`](AI_TABLE_OF_CONTENTS.md) | Repo map, project-family hierarchy, and validation surfaces |
| 4 | [`.ai/control/MASTER_CONTEXT.md`](.ai/control/MASTER_CONTEXT.md) | **Human-gated** architecture theory & decisions (AI read-only) |
| 5 | [`.ai/control/PROJECT_CONTEXT.md`](.ai/control/PROJECT_CONTEXT.md) | Cross-repo role, link type, and upstream/downstream boundary |
| 6 | [`.ai/control/PROJECT_STATUS.md`](.ai/control/PROJECT_STATUS.md) | Current phase, blockers, active handoffs |
| 6b | [`.ai/control/RAW_SOURCE_INVENTORY.md`](.ai/control/RAW_SOURCE_INVENTORY.md) | **The actual raw documents to be processed** (generated). Mandatory before ingest/chunking work. |
| 7 | [`ROADMAP.md`](ROADMAP.md) | Phase plan |
| 8 | [`ROADMAP_STATE.yaml`](ROADMAP_STATE.yaml) | Machine-readable task state |
| 9 | [`HANDOFF_PROTOCOL.md`](HANDOFF_PROTOCOL.md) | Deterministic agent handoffs |
| 10 | [`docs/chunking/CHUNKING_DESIGN.md`](docs/chunking/CHUNKING_DESIGN.md) | Chunking architecture |

M9 research: [project status and review limitations](docs/architecture/M9_BIBLE_CHUNKING_RESEARCH.md) · [canonical-order book index](docs/architecture/M9_BOOK_INDEX.md). As of 2026-11-25, 63/66 books (1,720 chunks) are reviewed local research candidates, with three remaining and zero scholar-ready. The latest accepted book is Revelation (14 Greek anchor chunks and 14 separate WEB units). Local acceptance does not authorize production retrieval, public source release or canonical promotion. The research overview also tracks partial review for 1 Chronicles, 2 Chronicles, and Ezra. [Philemon](docs/architecture/M9_BIBLE_CHUNKING_RESEARCH.md#philemon-decision-trail-milestone), [Obadiah](docs/architecture/M9_BIBLE_CHUNKING_RESEARCH.md#obadiah-decision-trail-milestone) and [2 John](docs/architecture/M9_BIBLE_CHUNKING_RESEARCH.md#2-john-decision-trail-milestone) passed local decision-trail checks on 2026-12-14.

**Validation (CI green/red):**

```bash
python scripts/validate_all.py && python -m pytest -q
```

Gates include `validate_control_plane.py` (master context lock + routing).
They also include `validate_repository_link_contract.py`, which fails closed if
the cross-repo governance contract, docs, or agent-hostile policy drift.
They include `validate_governance_dependency_map_mirror.py`, which fails closed if
the local mirror of the upstream governance dependency map drifts.

If pytest hangs locally, use:

```bash
python scripts/run_pytest_guarded.py
```

It records timeout hints in `.pytest_cache/` so the next run can isolate likely
timeout tests first and split segments instead of hanging the whole suite again.

## Contributing

`main` is protected: all changes land via Pull Request (passing the `validate` check
+ CODEOWNER review). See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the PR workflow,
agent-swarm/token guidance, and capability-based model routing
([`config/agents/model_routing.yaml`](config/agents/model_routing.yaml) +
[`.ai/control/MODEL_ROSTER.md`](.ai/control/MODEL_ROSTER.md)).

## Bible chunking campaign (in progress)

An unfinished, candidate-only research campaign is chunking the whole Bible into units of meaning, with every
decision recorded. It is a testing run that feeds a later final project; it is not reviewed, canonical, or
theologically authoritative. Current status (books closed, the book in progress), where low-confidence and
high-risk items are registered, model disclosure, and how to file corrections are in
[`docs/bible-chunking-campaign/README.md`](docs/bible-chunking-campaign/README.md).

## Raw source drop location

Put downloaded Bible/source files only under:

```text
data/raw/
```

For the World English Bible Classic USFM archive, use:

```text
data/raw/bible/eng-web/usfm/eng-web_usfm.zip
```

Do not edit files in `data/raw/` manually after drop. Treat them as immutable source artifacts.

## Core build order

```text
raw source files
  -> source manifests
  -> canonical passage registry
  -> translation witnesses
  -> boundary witnesses
  -> retrieval chunks
  -> context packets
  -> graph edges / claims
  -> indexes / release artifacts
```

## Design doctrine

See [`.ai/control/MASTER_CONTEXT.md`](.ai/control/MASTER_CONTEXT.md) for authoritative principles. Summary:

- Source texts are canonical evidence; chunks are derived artifacts.
- Verse references are address units, not always meaning units.
- Chunking must preserve sentence, paragraph, poetic, discourse, and literary units.
- Hebrew/Greek alignment is required for mature scholarship but does not block the English WEB MVP.
- Every non-trivial claim needs provenance, confidence, source, license, and trust-zone metadata.
- Roadmap and handoff state are deterministic control files, not loose notes.
- **Master context changes require human review** — agents propose, humans promote.

## Agent context directories

```text
.ai/control/MASTER_CONTEXT.md     ← human-gated (AI read-only)
.ai/control/PROJECT_STATUS.md     ← updated each task
.ai/handoffs/T###/handoff.md      ← task state packets
.ai/context/agent_work/           ← agent session notes (non-authoritative)
.ai/context/recommendations/      ← master context change proposals
```
