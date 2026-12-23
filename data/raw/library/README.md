# Bible source library (T960)

Owner-approved Bible texts and manuscript transcriptions, **stored for future use**.
They are **not pipeline input**: M8/M9 chunking still reads only `data/raw/bible/eng-web/`.
Promoting a library text into any pipeline needs its own task and a fresh raw-source check.

Rules (same as the rest of `data/raw/`):

- Raw files are immutable. Do not edit, re-zip or normalise them.
- Each source directory holds exactly `source_manifest.yaml` and one archive under `raw/`.
- Only **Group A** licences live here: public domain, CC0, CC BY 4.0, CC BY-SA 4.0.
  Non-commercial (Group B) sources are kept outside Git in the owner's private folder
  (`C:\LogosExternal`). Reference-only (Group C) sources are catalogued without text in
  `data/candidate/source_catalog/bible_source_library_catalog.yaml`.
- `scripts/validate_source_library.py` checks every manifest, checksum and licence.
- Owner decisions: `docs/decisions/T960_SOURCE_LIBRARY_OWNER_DECISIONS.md`.

## Contents

| Directory | Text | Licence |
|---|---|---|
| `eng-bsb` | Berean Standard Bible | Public domain (2023) |
| `eng-kjv1769` | King James Version, 1769 text (with Strong's tags) | Public domain (UK Crown patent caveat) |
| `eng-asv1901` | American Standard Version | Public domain |
| `eng-ylt1898` | Young's Literal Translation | Public domain |
| `eng-darby1890` | Darby Translation | Public domain |
| `eng-dra1899` | Douay-Rheims 1899 (Catholic, with deuterocanon) | Public domain |
| `eng-geneva1599` | Geneva Bible | Public domain |
| `eng-lsv2020` | Literal Standard Version | CC BY-SA 4.0 (share-alike) |
| `eng-brenton-lxx1851` | Brenton English Septuagint | Public domain |
| `spa-rv1909` | Santa Biblia, Reina-Valera 1909 (Spanish; T1320, owner yes 2026-12-23) | Public domain |
| `grc-byz-rp2018` | Robinson-Pierpont Byzantine Textform 2018 | Public domain |
| `grc-tr-boyd` | Textus Receptus (Elzevir/Scrivener/Stephanus variants), Boyd annotations | Public domain |
| `grc-tischendorf8` | Tischendorf 8th edition | Public domain |
| `grc-lxx-brenton` | Greek Septuagint with Apocrypha (Brenton) | Public domain |
| `lat-vulgate-clementine` | Clementine Vulgate | Public domain |
| `grc-westcott-hort1881` | Westcott-Hort 1881 (T961) | Public domain |
| `grc-nestle1904` | Nestle 1904 with morphology and XML (T961) | Text public domain; markup CC BY-SA 4.0 |
| `grc-cntr-bhp` | CNTR Bunning Heuristic Prototype, early manuscripts to AD 400 (T961) | CC BY 4.0 |
| `igntp-john-greek` | IGNTP transcriptions of John (254 manuscripts incl. papyri, 01, 02, 03, 05) | CC BY 4.0 |
| `igntp-philemon-greek` | IGNTP transcriptions of Philemon | CC BY 4.0 |
| `igntp-{romans,1cor,galatians,ephesians,philippians,colossians}-greek` | IGNTP transcriptions of Paul's letters, CC BY files only | CC BY 4.0 (licence-filtered; NC files excluded and listed) |
