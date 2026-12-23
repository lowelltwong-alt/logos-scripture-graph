# T1320: owner decision on BSB and Reina-Valera 1909 for the Philemon pilot

- **Asked:** 2026-12-22T16:58Z, on a decision card in the project thread "Audit M8 original-language grounding".
- **Question:** Approve two translations for the Philemon part of the pilot?
- **Answer:** 2026-12-23T15:00:58Z, Kirsten chose "Yes, BSB and Reina-Valera 1909".
- **What the option said:** use the BSB already in the repository library
  (`data/raw/library/eng-bsb`, stored under T960), and download `spaRV1909_usfm.zip` from
  ebible.org (2,384,894 bytes, public domain) into `data/raw` with a manifest.

## What was done

- Downloaded `https://ebible.org/Scriptures/spaRV1909_usfm.zip` on 2026-12-23. Size 2,384,894 bytes
  (matches the card), sha256 `25da82e20aafba5a1c4e7bc3ab4805e098a72fcbe2ded4c05dc17539c9e7dfc1`.
  The archive's `copr.htm` says "Public Domain / Dominio Publico".
- Stored verbatim at `data/raw/library/spa-rv1909/` with `source_manifest.yaml`, listed in
  `data/candidate/source_catalog/bible_source_library_catalog.yaml` and the library README.

## Limits

- Library storage only: `pipeline_input: false`, every authority flag false. It is not M8 or M9 input.
- The pilot uses only Philemon from it, to write correspondence records that point straight at the
  Greek. Any wider use needs its own task.
- No other witness or translation was downloaded under this decision.
