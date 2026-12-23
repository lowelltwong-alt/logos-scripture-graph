# T1310 handoff for other M8 sessions (safe for orchestrators; carries no boundaries)

Paste the block for your session. Neither block contains an M8 or M9 boundary decision, so it may be
read by an orchestrator. Do not paste it into a blind writer's or reviewer's brief; turn what applies
into that lane's own rules instead.

## A. For the "general coding session M8" (desktop)

```text
T1310 audit of M8's original-language grounding, 2026-12-16 (claude, report only, nothing changed).
Report: docs/audits/T1310/M8_ORIGINAL_LANGUAGE_AUDIT.md (branch claude/project-thread-qlnma0 until merged).

FINDINGS (measured on main, 55 books, 5,150 chunks)
- Writers quote Hebrew/Greek or cite an original-language ref in 4,540/5,150 chunks (88%). 610 have none
  (Gen 61, Exod 102, Lev 104, 1Sam 106, 2Sam 51, Prov 161, Ps 22, Job 3).
- Old-ladder books: a blind original-language primary reviewer covered 2,148/2,353 packets (91%);
  gaps Deut 118, Judg 77, Josh 10.
- 0/5,150 chunks carry an original-language span; every span is a WEB verse range in WEB numbering;
  0 spans fall inside a verse. Coverage and the only mechanical boundary check are WEB-English.
- Greek primary is RP2018 (OW-31), chosen partly because verse existence matches WEB; SBLGNT is
  secondary; no Greek morphology is staged; the SBLGNT apparatus is staged but unparsed.
- Hebrew: OSHB/WLC 4.20 complete with morphology (306,785 words); ketiv/qere only, no apparatus.
  WEB<->MT verse maps exist only as per-book scripts.
- Alignment records: 28, all Philemon, inferred and unreviewed.
- MASTER_CONTEXT ranks source language after English sentence and genre; ADR-0006 (original-language
  boundary precedence) was promised and never written.

DECISIONS MADE: none that change English M8. The audit is report only.
RECOMMENDATION (pending owner approval): "anchor and verify" - add an edition-pinned original-language
token layer, lift closed M8 chunks onto it mechanically, verify only flagged seams plus a blind
calibration sample, and attach translations by correspondence records. No re-chunk of the Bible.

OPEN FOR THE OWNER: approve the 6-passage pilot; ADR-0006 and a MASTER_CONTEXT edit; keep RP primary and
add SBLGNT anchoring; per-file yes for BSB (promote), Reina-Valera 1909, Macula Hebrew/Greek, and local
processing of STEPBible TAHOT/TAGNT; the calibration threshold.

WHAT TO DO NOW IN ENGLISH M8
- Finish Revelation, Matthew, Mark, Luke and Acts under LEAN_BOOK_PROCESS.v1 exactly as approved.
  Do not change method, gates, sources or the RP/SBLGNT roles mid-book.
- Keep committing each book's WEB<->original-language verse map (or the build script) with its close;
  the anchor work will consolidate them.
- Where a writer or reviewer finds that the real unit seam falls inside a verse, say so in prose in the
  row as today (the format cannot hold it yet). Do not invent a sub-verse span field.
- Do not read any M9 folder, PR, status page or comparison. Do not read STEPBible or the Sinaiticus
  transcription into a blind lane without an owner decision.
- Please tell the owner where your working tree and any extra sources you staged live; the audit could
  not find them in the approved laptop folders.

WHAT NOT TO CHANGE
- Closed books' chunks, reviews, disputes or receipts. The anchor layer is new files only.
- MASTER_CONTEXT.md (human-gated).
```

## B. For the cloud chunking lanes (lane B, Hebrews, and any later lane)

```text
From the T1310 original-language audit (2026-12-16). Nothing changes for your current book.
1. Finish your book under LEAN_BOOK_PROCESS.v1 as approved. No method or gate change.
2. Commit the book's WEB<->Hebrew/Greek verse map or its build script with the close.
3. If a true unit seam falls inside a verse, say so in the row's prose; don't add a new field.
4. A later "anchor and verify" lane may read your closed book. It writes new files only and never
   edits your chunks, reviews or disputes. It does not start on a book until that book is closed.
5. Unchanged: never read M9 or comparison data; blind lanes stay blind.
```
