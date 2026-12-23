# Source Text Attribution and Licensing — M8_fable lane

This lane quotes and, for some books, redistributes openly licensed source
texts: a Hebrew Bible, two editions of the Greek New Testament and an English
translation. It also quotes grammatical codes from an open data set. This
notice supplies the attribution those licenses require.

Corrected on 2026-12-21: until then this notice did not name the two Greek
editions, although New Testament books in this lane already quoted them.

It governs only the source-text material inside
`.ai/scratch/multi_model_bible_chunking/M8_fable/`. It does not change the
repository's root `LICENSE` (MIT, software only) and does not alter
`LICENSE_POLICY.md`.

## Open Scriptures Hebrew Bible (OSHB) — CC BY 4.0

- **Title:** Open Scriptures Hebrew Bible
- **Attribution:** Open Scriptures Hebrew Bible Project; text based on the
  Westminster Leningrad Codex.
- **License:** Creative Commons Attribution 4.0 International (CC BY 4.0)
- **Full license text:** [`LICENSE-CC-BY-4.0.txt`](LICENSE-CC-BY-4.0.txt)
- **License URL:** https://github.com/openscriptures/morphhb/blob/master/LICENSE.md
- **Source:** https://github.com/openscriptures/morphhb
- **Pinned commit:** `3d15126fb1ef74867fc1434be1942e837932691f`
- **Source archive sha256:** `f56c150708b5d74719ecb709c712c31eae9855bca7b111fd82ec91b5d177b4c7`
- **Cited in this lane as:** the `oshb:` reference prefix

### Indication of modification (CC BY 4.0 §3(a)(1)(B))

OSHB material in this lane is **modified**. Modifications made:

- extraction of per-book plain-text and JSON views from the upstream XML
  (`sp_durable/<Book>/<Book>_oshb.txt`, `sp_durable/<Book>/tools/verse_map_oshb.json`,
  `sp_durable/<Book>/author/_oshb_dump.txt`);
- derivation of paragraph-marker, span-feature, and crosswalk files;
- short verbatim quotation of Hebrew spans inside chunk boundary rationales.

These modifications are the research product of this lane. They are not endorsed
by, and carry no approval from, the Open Scriptures Hebrew Bible Project.

## World English Bible (WEB) — Public Domain

- **Title:** World English Bible Classic
- **License:** Public domain
- **Source:** https://ebible.org/find/details.php?id=eng-web
- **Source sha256:** `a745365f53ab95570e9c39a60a7d245ba10bbf6c863832006876b01ea8654f8e`
- **Cited in this lane as:** the `web:` reference prefix
- **Trademark notice (from the source manifest):** "World English Bible is a
  trademark of eBible.org. If modified, do not call the result World English
  Bible."

Derived and cleaned WEB views in this lane
(`sp_durable/<Book>/<Book>_web_clean.txt`, `<Book>_web.usfm`, crosswalks) are
modified extracts and are therefore **not** presented as "the World English
Bible."

## SBL Greek New Testament (SBLGNT) — CC BY 4.0

- **Title:** The Greek New Testament: SBL Edition
- **Attribution:** Copyright 2010 by the Society of Biblical Literature and
  Logos Bible Software
- **License:** Creative Commons Attribution 4.0 International (CC BY 4.0);
  license text in `greek_substrate/sblgnt_SECONDARY/LICENSE`
- **License URL:** https://creativecommons.org/licenses/by/4.0/
- **Source files and pins:** `greek_substrate/STAGING_RECEIPT.v1.json`
- **Cited in this lane as:** the `sbl:` reference prefix
- **Changes:** the per-book extracts (`sp_durable/<Book>/<Book>_sbl.txt`) put
  one verse on each line; some reading copies are set in small letters. The
  edition's critical apparatus is not redistributed here.

## Byzantine Textform (Robinson-Pierpont) — public domain (Unlicense)

- **Title:** The New Testament in the Original Greek: Byzantine Textform
- **Editors:** Maurice A. Robinson and William G. Pierpont
- **License:** released into the public domain under the Unlicense; text in
  `greek_substrate/byzantine_rp_PRIMARY/LICENSE.txt`
- **Source files and pins:** `greek_substrate/STAGING_RECEIPT.v1.json`
- **Cited in this lane as:** the `rp:` reference prefix

## MorphGNT: SBLGNT Edition — CC BY-SA 3.0 (short quotations only)

- **Title:** MorphGNT: SBLGNT Edition, version 6.12
- **Attribution:** Tauber, J. K., ed. (2017) _MorphGNT: SBLGNT Edition_.
  Version 6.12 [Data set]. https://github.com/morphgnt/sblgnt
  DOI: 10.5281/zenodo.376200
- **License:** Creative Commons Attribution-ShareAlike 3.0 (CC BY-SA 3.0), for
  the morphology and lemmatisation
- **License URL:** https://creativecommons.org/licenses/by-sa/3.0/
- **Pinned commit:** `aaed91e57c8e4a8dc9a2383e129ca5e75fe6393d`
- **What is used here:** the parsing codes of single words, quoted unchanged
  where this lane compares how two Greek editions are parsed, and in one
  Hebrews file (`lexical_review_lxb.json`) 42 single lines of the data set,
  with their lemmas. The quoted codes and lines stay under CC BY-SA 3.0. The
  data set as a whole is not in this repository.

## No restricted translations

No restricted-license translation is knowingly quoted or redistributed in this
lane. A full scan of the subtree, made before the New Testament books were
added and not repeated since, found only the `web:` and `oshb:` source
prefixes. The New Testament books add `rp:` and `sbl:`. In that scan,
NIV, ESV, NASB, NRSV, NKJV, CSB, HCSB, NLT, LEB, and NET did not appear.

## Scope of the license

CC BY 4.0 applies to the OSHB-derived and SBLGNT-derived source-text material
identified above, and CC BY-SA 3.0 to the quoted MorphGNT codes and lines.
Neither converts this lane's own research output — chunk boundaries,
rationales, reviews, receipts, and registers — into an authority of any kind.
Those remain candidate-only and non-authorizing, as recorded in
`model_manifest.yaml` and `M8_PUBLIC_TRANSPARENCY_README.md`. The upstream
source manifest likewise records that OSHB
`authorizes_chunk_boundaries: false` and `authorizes_reviewed_gold: false`.
