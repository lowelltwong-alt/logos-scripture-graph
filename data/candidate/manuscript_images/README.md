# Manuscript image registry (T940)

Photos of original biblical manuscripts (papyri, majuscule codices and other early
witnesses), each recorded with its holding institution, shelfmark, official locator
or IIIF manifest, licence evidence quoted from the institution, attribution text and
the owner's rights decision.

| Tier | What it holds | Files copied? | Gallery |
|---|---|---|---|
| `open/` | Public domain, No Copyright, No Known Copyright, CC0, CC BY, CC BY-SA | Yes, with attribution | [open/README.md](open/README.md) |
| `noncommercial/` | CC BY-NC family | Yes, **kept in this folder only**; see [LICENCE_NOTICE.md](noncommercial/LICENCE_NOTICE.md) | [noncommercial/README.md](noncommercial/README.md) |
| `link_only/` | All rights reserved, permission-only or unclear terms | Never | [link_only/README.md](link_only/README.md) |

The tiers keep non-commercial images from mixing with the rest of the repository.
The owner's decision that set these tiers is
[`OWNER_RIGHTS_DECISION.yaml`](OWNER_RIGHTS_DECISION.yaml) (`OWNER-IMG-20261209-001`).

## What a record is, and is not

A record is display and provenance evidence. It is not a transcription, a reading
of the text, a textual-critical judgment or a doctrinal claim. Passages come from the
institution's catalog and are marked when they describe the whole object rather than
the photographed side. This registry is separate from the T481 primary witness
catalog and does not change that catalog's external-storage rules.

The governance repository's byte-verified P66 Cologne photo stays where it is; the
`open/` registry links to it instead of duplicating it.

## How to add a photo

1. Find the photo in the institution's own viewer and read its licence on the object
   record or IIIF manifest. To capture that evidence, add the URL to
   [`discovery_targets.yaml`](discovery_targets.yaml) and push; the `manuscript-images`
   workflow logs each target's licence text and canvases (lines starting `DISCOVERY`).
2. Add one row to the registry of the matching tier, following
   [`schemas/manuscript_image_record.schema.json`](../../../schemas/manuscript_image_record.schema.json).
   Quote the licence evidence; leave `bytes` and `sha256` out.
3. Push. The `manuscript-images` workflow downloads the file (longest side about
   1600 px), records its size and SHA-256, validates, and commits back to the branch.
   The agent container cannot reach most image hosts, so fetching runs on GitHub.
4. Run `python scripts/manuscript_images/manuscript_image_tool.py render` to refresh
   the gallery pages, then `python scripts/validate_manuscript_image_registry.py`.

Anything whose rights are unclear goes to `link_only/` until the owner decides.
