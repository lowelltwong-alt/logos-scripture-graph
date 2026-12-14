# T960 Bible source library: owner rights decisions (2026-12-09)

Task: T960. Drafted by Claude; every rights call below was made by Ama (owner) on
decision cards in the project thread "Collect respected Bible translations and sources".
Per the source-intake rule (logos-boundary-literature T006): AI drafts, only a human
decides source rights. Licence facts were checked on the web on 2026-12-09 and are
not legal advice.

The full survey for Ama: "Bible sources to save: translations, original texts and
manuscripts" (Claude Doc in the project).

## Decision 1 — Group A: save in the repository

- Question: "Save the Group A free texts (BSB, KJV, ASV, Greek, Latin, manuscripts) in the repo?"
- Answer: **Save all of Group A** (2026-12-09 19:14:16 UTC).
- Group A = public domain, CC0, CC BY 4.0 or CC BY-SA 4.0.
- Stored under `data/raw/library/` (22 sources). Library texts are not pipeline input.
- IGNTP Pauline archives mix CC BY and CC BY-NC-SA files. Only the CC BY files are stored;
  each manifest lists every excluded file and why. The excluded non-commercial files fall
  under Decision 2.
- Approved but not yet fetched (download host blocked from the cloud session): Westcott-Hort,
  Nestle 1904, CNTR BHP, STEPBible TAHOT/TAGNT, Swete LXX (OCR cleanup), Codex Bezae
  transcription. Listed in `data/candidate/source_catalog/bible_source_library_catalog.yaml`.

## Follow-up 2026-12-14 (T961): the remaining Group A texts

- The owner approved fetching the four approved-but-missing texts (2026-12-14 15:26 UTC,
  accepting the coordinator's recommendation "Missing Bible texts: Yes").
- Stored in `data/raw/library/`: Westcott-Hort 1881, Nestle 1904 (text public domain; XML
  markup CC BY-SA 4.0), CNTR BHP (CC BY 4.0).
- STEPBible TAHOT/TAGNT (CC BY 4.0) is kept on the owner's laptop
  (`C:\LogosExternal\bible-sources-open-private\`), not in Git. The licence allows storage,
  but STEPBible asks that copies not be reposted elsewhere and that mirrors stay up to date,
  and this repository is public. Drafted by Claude as the cautious choice; the owner can move
  it into the repository later.

## Decision 2 — Group B (non-commercial): private folder, outside Git

- Question: "Handle the non-commercial texts (Sinaiticus transcription, ETCBC, CATSS) how?"
- Answer: **Private folder, outside Git** (2026-12-09 19:14:23 UTC).
- Location: the owner's private quarantine root `C:\LogosExternal` (approval
  LOGOS-EXTERNAL-ROOT-2026-07-18; outside Git and OneDrive). Never committed, never published.
- This decision covers storage only. Embeddings, vector indexes, AI processing and any
  derived artifact of Group B text still need their own decision (see the Sinaiticus packet's
  open questions).

## Decision 3 — ESV Genesis 1:1 sample (governance repository)

- Question: "Fix the ESV Genesis 1:1 sample in the governance repo how?"
- Answer: **Keep it, add Crossway notice** (2026-12-09 19:14:49 UTC).
- Recorded caveat: Crossway's current terms state that ESV text may not be used, accessed or
  processed by any AI system. The owner chose to keep the single verse with the required
  copyright notice. Done in logos-governance-architecture.

## Pipeline boundary (design note, drafted by Claude)

Library texts are stored, not processed. `scripts/scan_raw_sources.py` skips
`data/raw/library/`, so `RAW_SOURCE_INVENTORY.md` and the USFM marker-coverage gate keep
describing only real pipeline input (WEB plus the original-language sources), and the
chunking family's pinned `usfm_marker_coverage.yaml` is unchanged. Promoting a library text
into chunking or the graph needs its own task: move it out of `library/`, re-scan, and
classify its markers (the library archives add 23 markers not yet in the registry).
`scripts/validate_source_library.py` checks the library instead.

## Group C — reference and link only

ESV, NIV, NASB, LSB, CSB, NKJV, NRSVue, NLT, THGNT, NA28, UBS5, BHS, BHQ, Rahlfs-Hanhart,
Göttingen LXX, Stuttgart Vulgate: catalogue entry and link only.
