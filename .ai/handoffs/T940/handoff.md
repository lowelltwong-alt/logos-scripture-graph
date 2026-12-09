# Task Handoff

## Task

- task_id: T940
- title: Manuscript image registry with licensed photos (open and non-commercial tiers)
- phase: phase_0
- status: complete_pending_merge

## Agent

- agent_name: claude (claude-opus-5-5)
- mode: implement
- stage: final
- updated_at: 2026-12-09T19:20:00+00:00

## Authority

Owner (Ama) asked to expand the papyrus photos with more photos of original
manuscripts. Rights decision `OWNER-IMG-20261209-001` (decision card, 2026-12-09
18:32 UTC, plus written follow-up at 18:34 UTC): copy public-domain and open-licence
photos, and also CC BY-NC photos kept segregated in their own folder.
Recorded in `data/candidate/manuscript_images/OWNER_RIGHTS_DECISION.yaml`.

## Files read

- `CLAUDE.md`, `AI_FRONT_DOOR.md`, `docs/decisions/OWNER_DECISIONS_2026-12-09.md`
- `.ai/control/primary_bible_witness_catalog.yaml`, `data/candidate/source_catalog/primary_bible_witnesses/image_rights_review.yaml`
- `data/candidate/source_catalog/biblical_codex_pointers/canonical_66/*.jsonl`, `schemas/biblical_codex_pointer.schema.json`
- `scripts/acquisition/config/witness_specs.yaml`
- governance: `docs/roadmap/logos-stewardship-architecture-buildout/revisions/biblical-evidence-demonstration-v1/` (README, SCOPE, REPOSITORY_PLACEMENT, sources/p66-source-and-rights.yaml)
- boundary-literature: `governance/SOURCE_INTAKE_REVIEW_WORKFLOW.md`

## Files changed

- `data/candidate/manuscript_images/` (README, OWNER_RIGHTS_DECISION.yaml, discovery_targets.yaml, open/, noncommercial/ with LICENCE_NOTICE.md, link_only/)
- `schemas/manuscript_image_record.schema.json`
- `scripts/manuscript_images/manuscript_image_tool.py` (discover, fetch, render)
- `scripts/validate_manuscript_image_registry.py`, registered in `scripts/validate_all.py`
- `tests/test_manuscript_image_registry.py`
- `.github/workflows/manuscript-images.yml`
- `ROADMAP_STATE.yaml`, `.ai/control/PROJECT_STATUS.md`, `.ai/control/roadmap_events.jsonl`, `.ai/control/handoff_ledger.jsonl`, `.ai/tasks/T940.task.yaml`

## Decisions made

- Image-level registry lives in scripture-graph (owner of witness identities and manuscript pointers), separate from the T481 catalog, whose external-storage rule is unchanged.
- Three tiers enforced by the validator: `open` (PD/NoC/NKC/CC0/CC BY/CC BY-SA, commercial use allowed), `noncommercial` (CC BY-NC family, files confined to that folder), `link_only` (no files).
- Files are server-rendered IIIF derivatives (longest side about 1600 px; Manchester 1200 px wide), with URL, bytes and SHA-256 recorded.
- Passages come from the institution's catalog and are labelled when they describe the object rather than the photographed side. No readings or textual claims.
- Chester Beatty rows rest on the Library's `MD_USEANDREPRODUCTIONLICENSE: Out of Copyright` field; the same record also credits "Copyright: Chester Beatty Library". Noted in each row; move them to link_only if the Library's terms say otherwise.
- The P66 Cologne photo is not duplicated; its open row points to the governance copy and expected SHA-256.

## Validation run

- command: `python scripts/validate_manuscript_image_registry.py` — OK (24 open, 6 noncommercial, 3 link_only)
- command: `python -m pytest -q tests/test_manuscript_image_registry.py` — 8 passed
- command: `python scripts/validate_all.py` — fails only on `validate_t464_multi_model_decision_docket.py` and `validate_whole_bible_candidate_workflow.py`, which also fail on unchanged `main` (see PR 214)
- command: `python -m pytest -q` (full) — 265 failed / 15 errors, none in T940 files; they come from missing local scratch files and Windows-measurement suites and are unrelated to this change
- GitHub Actions `manuscript-images` workflow fetched 26 files (20 open, 6 non-commercial) and re-validated green

## Known risks

- Chester Beatty "Out of Copyright" vs the "Copyright: Chester Beatty Library" credit line (see above).
- Michigan (P46, P53) and Cologne (P66) block automated requests; Leipzig Sinaiticus timed out. Their open rows have no file.

## Open questions

- None for this task. Possible next photos: more Chester Beatty P46 leaves (BP_II_f_11, 39, 41, 61-63 exist), the Chester Beatty part of Rahlfs 967 (BP IX and X: Ezekiel, Daniel, Esther), Leipzig Sinaiticus pages, Michigan P46/P53 by manual download.

## Next agent instruction

To add photos, follow `data/candidate/manuscript_images/README.md` ("How to add a photo"). Never place a CC BY-NC file outside `noncommercial/`.

---

## Handoff refresh: final

- agent_name: claude
- mode: 
- updated_at: 2026-12-09T19:04:06+00:00
- handoff_id: 8fc1f37c3f39c1d9
