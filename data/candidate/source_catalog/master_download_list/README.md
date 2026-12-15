# Logos master download list

A living list of everything the Logos project wants to keep a local copy of. Claude, Codex, Grok and the owner all add to it.

## Goal

Keep a complete, legally obtained local library of the evidence for the Bible and its faithful transmission and interpretation, so it survives offline on the NAS and can feed the Logos Scripture graph. For every important witness the list aims to hold **both**:

1. **Page images** (photos and facsimiles) of the manuscripts, papyri, codices and early printed Bibles, so the original can always be checked, and
2. **Machine-readable text** that a computer can read without OCR (TEI/XML, USFM/USX, OSIS, plain text, tagged and morphological data), paired with those images wherever it exists.

In scope:
- Greek New Testament and Septuagint manuscripts and papyri; Hebrew Bible manuscripts (Leningrad, Aleppo, Dead Sea Scrolls, Cairo Genizah); ancient versions (Latin, Syriac, Coptic, Gothic, Armenian, Ethiopic and others).
- Early printed and historic Bibles (Gutenberg, Complutensian, Erasmus, Tyndale, Luther, Geneva, KJV 1611 and others) and respected modern translations (copyrighted ones as links only).
- Critical editions and the history of textual criticism.
- The church fathers and theologians: their treatises, **letters to each other**, and especially **commentaries and homilies on Scripture**. The fathers quote Scripture so heavily that much of the New Testament could be rebuilt from their citations, so the list marks how heavily each source quotes Scripture and includes citation indexes (Biblindex / Biblia Patristica, IGNTP patristic data).
- Lexicons, grammars, concordances and reference works; creeds, councils and confessions; Jewish and classical background; open Bible datasets.

Out of scope: anything only available through piracy, mirrors, scraping that breaks a site's terms, or getting around a login, paywall or block.

## Rules for sources

- Official sources only: the holding library or museum, the publisher, archive.org, HathiTrust, Gallica, e-codices, CCEL, GitHub repos of the project that made the data, and similar.
- Use each site's own download button or published API. If a site forbids copying or says permission is needed, the status is **Needs permission** and nothing is downloaded.
- Record the licence or terms in the site's own words. Rights classes: Open / public domain; Open (share-alike); Non-commercial / personal use; Personal use only; Needs permission; Copyrighted (link only). Only the owner decides rights for any use beyond private study.
- Nothing from the NAS enters a Logos repo without the source-intake workflow.

## Columns

ID · Title · Category · Format group (Images / Images + text / Machine-readable text / Reference) · Format · Format detail · Quotes Scripture (for fathers, commentaries, letters) · Where to get it (official source) · Landing page · Holder · Licence / terms · Rights class · Status group · Status detail · NAS destination · Paired image/text · Priority (P0 highest) · Listed in · Notes.

Status groups: Downloaded · Downloaded? (verify) · Downloading / partial · Queued (automatic) · Manual (Grok / by hand) · Needs permission · Link only / buy · Listed, not yet downloaded · Not yet listed (gap).

## How to add an item

Add one row to `master_download_list.csv` with a new unique ID (prefix `new.`), fill every column you can, set Status to `Not yet listed (gap)` or the real status, and put your name or tool in "Listed in". If it has a matching image or text witness, add a row to `image_text_pairs.csv` too.

## Where downloaded files go

NAS archive root `01-Projects\Logos\staging\logos-archive\`:
`10_open\` for open items, `20_restricted\` for personal-use and non-commercial items, `30_links\` for link-only items. Hand downloads go to `20_restricted\manuscript_images\manual\<item ID>\` with a `SOURCE.txt` (page URL, date, button used, terms quote). Claude files and tags them from there.

## Files

- `master_download_list.csv` - the master list (open in Excel).
- An Excel copy with summary, gaps, pairs and to-do tabs is kept with the owner's local copy (generated from this CSV).
- `image_text_pairs.csv` - image witnesses paired with their machine-readable text.
- `GROK_PROMPT.md` and `CODEX_PROMPT.md` - ready-to-paste prompts.

Statuses were taken on 2026-12-15 from the download threads' last reports. Items marked "Downloaded? (verify)" were in a run that finished but whose per-item log isn't readable from here.
