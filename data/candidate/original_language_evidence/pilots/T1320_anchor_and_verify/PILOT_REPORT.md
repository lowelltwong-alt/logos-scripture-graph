# T1320 anchor-and-verify pilot: report

- Task: T1320. Date: 2026-12-22. Author: claude (claude-opus-5-5). Follows T1310
  (`docs/audits/T1310/M8_ORIGINAL_LANGUAGE_AUDIT.md`, sections 5, 9 and 10).
- Go-ahead: the owner answered "Ok" in the project chat to "the six-passage original-language pilot is
  still waiting for your go-ahead" (2026-12-22). The coordinator read that as the recommended option,
  "Run the pilot", not the full lift.
- Status: candidate pilot. Nothing here authorizes a chunk boundary, a reading, a lexical claim or a
  graph edge. No M8 chunk, review, disputes record, method or gate was changed. No M9 file was read.
- Every number below is MEASURED by the committed tools unless marked otherwise.

## 1. Result in one paragraph

The architecture works on all six passages. Every closed M8 chunk in them now has an exact,
reproducible original-language token range, in OSHB for Hebrew and Aramaic and in both
Robinson-Pierpont and SBLGNT for Greek. A deterministic triage sends 14 of 37 chunks for a second
look, for named reasons. All 14 planted failures are caught. Four blind readers worked from the
Hebrew, Aramaic or Greek alone, with no English and no M8 spans. At least one of them independently
placed 28 of M8's 31 seams. The three unsupported seams are listed for review. Two findings change
the plan (sections 4.1 and 4.2): WEB's Strong's tags are keyed to Hebrew verse numbers rather than
WEB's own, and the SBLGNT digital file has no Romans doxology at all. The blind readers' rate of
agreement with each other (50-100%) also means that a fixed 10% threshold for reopening a genre is
too blunt.

## 2. What was built

| Part | Files | Measure |
|---|---|---|
| Token addresses | `anchors/<Book>.<edition>.tokens.jsonl` | 5,047 tokens in the lifted ranges; per token: address `ed:Book.c.v!nn`, NFC sha256, OSHB word id, language (hbo/arc from morphology), ketiv and qere hashes. No text stored |
| WEB to MT verse crosswalk | `crosswalks/web_<Book>.oshb.verse_crosswalk.jsonl` | Whole books Gen, Ps, Dan, Joel: 4,424 WEB verses plus Psalm titles, word-precise segments |
| WEB to Greek verse crosswalk | `crosswalks/web_<Book>.{rp,sbl}.verse_crosswalk.jsonl` | Rom, Phlm; typed `web_empty_marker` and `explicitly_absent_in_edition` rows |
| RP to SBLGNT word crosswalk | `crosswalks/<Book>.rp_sbl.token_crosswalk.jsonl` | Rom: 6,805 same form, 178 different form in the same slot (pairs only inside one verse), 230 RP only, 72 SBLGNT only. Phlm: 321 / 8 / 11 / 5 |
| Lift records | `lifts/<Book>.lift_records.jsonl` | 54 records (37 chunks; Greek chunks lifted into both editions), all `lifted_unverified`, with segments, languages and the M8 rationale hash |
| Seam triage | `triage/seam_triage.jsonl` | 37 chunks: 23 clean, 14 re-examine |
| Correspondence | `correspondence/Phlm.web.correspondence.jsonl` | 30 records (25 verse level, 5 unit level), all citing original-language tokens in both editions; 13 of 25 verses are marked `variant_dependent` because RP and SBLGNT differ there |
| Second translations (added 2026-12-23) | `correspondence/Phlm.{bsb,rv1909}.correspondence.jsonl` | BSB 46 and RV1909 47 records: 25 verse, 16 edition-difference points, 5 reading units each, plus 1 extra-text record for RV1909. Attached straight to the Greek; no WEB text or record is used, and no BSB-to-RV1909 link is written (section 4.5) |
| Validators | `tools/validate_pilot.py`, `fixtures/F01-F14` | 13 artifact checks GREEN; 14/14 planted failures RED; runs in about 1.7 s |
| Blind calibration | `calibration/briefs`, `calibration/units`, `calibration/comparison.json` | 4 readers, 90 units, all tiling exactly |

How the WEB to MT crosswalk is made: OSHB marks the word where a KJV-numbered verse begins wherever
its numbering differs (`<note>KJV:...`). WEB uses KJV numbering, so these source-provided markers
give the mapping down to the word. Unmarked verses keep their label (the T544 identity rule). An
older count-based rule was run beside it as an independent check. The two agree on 4,419 of 4,424
verses. They disagree only on Ps 13, where WEB 13:5-6 share MT 13:6 and the count rule is wrong.

## 3. Triage (the 14 re-examine chunks)

| Chunk (WEB) | Reason |
|---|---|
| Gen 2:4-25 | Known crux inside 2:4 (whether 2:4a closes 1:1-2:3) |
| Ps 51:1-6 | Superscription assumed included; edge of a numbering zone |
| Dan 2:1-4 | Hebrew to Aramaic switch inside the unit (at `oshb:Dan.2.4!05`) |
| Joel 2:28-32, 3:1-3 | Each edge is a numbering-zone edge (WEB 2:28 = MT 3:1; WEB 3:1 = MT 4:1) |
| Rom 14:13-23, 14:24-26, 15:1-6 | SBLGNT prints no 14:24-26; edge of an edition-placement zone |
| Rom 15:14-21 | English sentence open at the end, not flagged as a continuation |
| Rom 16:24-25 | WEB 16:25 is an empty marker; English sentence open at the end |

The clean chunks include chunks inside a renumbered zone that do not sit on its edge (Ps 51:7-19 and
Joel 3:4-21). Gen 1:1-2:3 is clean, but its writer cited no Hebrew; an original-language reviewer is
on record for it.

## 4. Findings

### 4.1 WEB's Strong's tags follow Hebrew verse numbers, not WEB's (MEASURED)

In every renumbered zone checked, WEB carries the Strong's tags of the MT verse with the same label,
not of its own text. In WEB Gen 32:1 ("Jacob went on his way…") the tags {1121, 3212, 4725, 7725}
are the lemmas of MT 32:1, which is WEB 31:55 (Laban "returned to his place"). In WEB Ps 51:1, "Have"
is tagged H1732 "David", a word from the MT superscription. WEB Joel has 11 verses with text and no
tags, and WEB Rom 14:24-26 has none either. So WEB's Strong's layer must never be used as alignment
in a renumbered zone, and a missing tag is never evidence of missing text. This was planned as an
independent check on the crosswalk; it failed as a check and became a finding.

### 4.2 The SBLGNT digital file has no Romans doxology (MEASURED; edition fact UNVERIFIED)

The governed SBLGNT `Rom.xml` (commit c4d241a9) ends at 16:24. It prints 16:24 with critical signs
and no 16:25-27, and it has no 14:24-26 either. Its own apparatus (`sblgntapp/text/Rom.txt`) records
the doxology at 16:25-27 as the reading of WH, Tregelles and NA28, against "Ἀμήν RP". So in this
digital text the doxology is absent from SBLGNT entirely, not relocated. Whether that matches the
printed SBLGNT was not checked; it needs a look at the print edition before anyone relies on it. The
relocation detector found nothing to relocate, correctly. This matters for any M8-to-M9 comparison
in Romans 14-16.

### 4.3 Blind calibration (MEASURED on a small sample; read with the caveats)

| Passage | M8 seams | Found by at least one reader | Not found | Both readers have a seam M8 lacks | Reader-to-reader agreement |
|---|---|---|---|---|---|
| Gen 1-2 | 1 | 1 | 0 | 10 | 11/11 |
| Ps 51 | 3 | 2 | 1 (WEB 51:7 = MT 51:9) | 2 (MT 51:3, title edge; MT 51:12) | 3/4 |
| Dan 2 | 8 | 7 | 1 (2:5) | 0 | 5/8 |
| Joel 3-4 (MT) | 4 | 4 | 0 | 0 | 3/4 |
| Rom 14:23-16:24 | 11 | 10 | 1 (16:24) | 0 | 9/11 |
| Phlm | 4 | 4 | 0 | 0 | 3/6 |
| **Total** | **31** | **28 (90%)** | **3** | **12** | |

- **Seams not found.** M8's WEB Ps 51:7, Dan 2:5 and Rom 16:24 seams were placed by neither reader.
  These three go to a Hebrew or Greek reviewer. I do not claim English caused them. Rom 16:24 sits
  where WEB and RP number a separate benediction verse. Dan 2:5 follows M8's unit that holds the
  language switch.
- **Grain, not error.** The 12 seams both readers placed and M8 did not are mostly grain. M8 keeps
  Gen 1:1-2:3 as one unit, while both readers give each creation day its own. Two of the 12 are
  structural. The Ps 51 title boundary at MT 51:3 cannot be written in M8's format at all, because
  the title is unnumbered in WEB. MT 51:12 is the other.
- **Inside a verse.** One reader placed a seam inside a verse, at `rp:Rom.16.20!15`, before the grace
  formula. M8's format cannot hold that. Both Hebrew readers weighed Gen 2:4 at word 6 and Dan 2:4 at
  word 5 and kept the verse together, for stated reasons.
- **The readers disagree with each other often** (50-100% agreement). A fixed threshold such as
  "reopen a genre if 10% of M8's seams move" would therefore be driven by reader noise. The threshold
  should be set against the readers' own disagreement rate: reopen where M8 differs from *both* blind
  readers clearly more often than they differ from each other.
- **Caveats.** The sample is six passages. The readers are the same model family as M8's writers. Well
  known passages (the Genesis days) are in their training, so "blind to M8" is not "blind to
  tradition". The brief did not define the `!nn` address separator; the readers wrote `.nn`, and 180
  addresses were converted mechanically. The brief generator should state the format.

### 4.4 Other measured points

- **Aramaic.** The language comes from the OSHB morphology prefix per word, so the Dan 2:4 switch
  lands on word 5 with no hand list.
- **Ketiv and qere.** Each ketiv is one token and carries its qere as an alternate reading, by hash
  and OSHB id.
- **Missing morphology.** A token with no morphology is still a token. Tiling counts it (planted
  failure F07).
- **Explicit absence.** Absence is a record, not a missing row. WEB empty markers (Rom 16:25) and
  verses an edition does not print (SBLGNT Rom 14:24-26) are typed.

### 4.5 Second translations attach to the Greek, and they follow different editions (MEASURED; readings UNREVIEWED)

The owner approved BSB (already in the library) and Reina-Valera 1909 (downloaded 2026-12-23,
2,384,894 bytes, sha256 `25da82e2…`, stored at `data/raw/library/spa-rv1909/`). Both have the same
25-verse Philemon numbering as RP, which the builder checks before using a same-numbering crosswalk.

At each of the 16 places where RP and SBLGNT differ in Philemon, I read both translations against
both Greek readings (`correspondence/inputs/Phlm.variant_readings.observed.json`). Every reading
quotes a phrase, and the builder refuses to run if the phrase is not in the verse.

| | Follows RP | Follows SBLGNT | Neither | Not visible in a translation |
|---|---|---|---|---|
| BSB | 0 | 10 | 0 | 6 |
| RV1909 | 9 | 0 | 1 | 6 |

- **What this shows.** A translation's correspondence to "the Greek" holds only for a named edition.
  Examples: v2 "our sister" (BSB, SBLGNT ἀδελφῇ) against "la amada" (RV1909, RP ἀγαπητῇ); v20
  "in Christ" against "en el Señor"; v23 "sends" against "saludan". So 9 of 25 verses and all 5
  reading units are `variant_dependent` for each translation, and each record names the edition
  followed. (The WEB file's 13 counts every difference, spelling included, because WEB
  has no difference-point readings yet.)
- **One mixed reading.** In v7 RV1909 "tenemos gran gozo" has RP's plural verb but SBLGNT's "joy".
  That is the Textus Receptus reading, which is not a pinned edition here (UNVERIFIED against a TR
  file), so it is recorded as `neither`.
- **Text with no Greek token.** RV1909 prints the subscription "A Filemón fué enviada de Roma por
  Onésimo, siervo." inside verse 25 with no marker. Neither pinned edition has a token for it. It is
  a typed `translation_extra_text` record, not a gap in the Greek.
- **No transitive links.** BSB and RV1909 never meet through WEB or each other. Two of them pointing
  at the same Greek range does not make them equivalent, because they render different readings in
  it.
- **Strong's tags are not usable as evidence here either.** The BSB file tags "a", "of" and "to" in
  v1 as G2532 (καί) and leaves "sister" untagged. This matches finding 4.1 for WEB.

## 5. Planted failures (all caught)

F01 unresolved address · F02 Joel WEB 3:1 mapped to MT 3:1 · F03 Ps 51 without the title offset ·
F04 Dan 2:1-4 labelled Hebrew only · F05 an SBLGNT word under an RP address · F06 a Spanish record
whose only evidence is WEB · F07 a token dropped from tiling · F08 text asserted for SBLGNT Rom
14:24 · F09 overlap plus gap · F10 an invented legacy rationale · F11 M9 named in a blind brief ·
F12 edition hash drift · F13 a check that compares nothing · F14 an RP/SBLGNT "same slot" pair
across a verse line (added after Codex review on PR 254 found two such pairs at Rom 2:16-17; the
builder now pairs only inside one verse).

One limitation is stated plainly. The note-honouring half of the crosswalk check uses the same OSHB
notes the builder uses, so it catches altered or hand-made rows, not a misreading of the notes. The
independent evidence is the agreement with the count-based rule described in section 2.

## 6. Costs (MEASURED)

- **Deterministic tools.** Build about 2 s, validation about 1.7 s, 3.8 MB of artifacts (1.7 MB of
  that is whole-book crosswalks).
- **Blind readers.** About 117k tokens per Hebrew reader (4 passages, 2,094 tokens of text) and about
  70k per Greek reader (2 passages, 1,346 tokens). One full pilot pass with two readers per language
  cost about 375k tokens.
- **Projection (INFERRED).** At this rate the triage's re-examine share (14 of 37 here; expected to be
  lower outside these deliberately hard passages) and a 5% blind sample are affordable for the whole
  Bible. Lifting and triage are seconds per book.

## 7. Decisions and open items

- **Made by me.**
  - The crosswalk uses OSHB's own KJV notes, with the count rule kept as a check only.
  - The triage flags numbering only at zone edges, not inside a uniformly renumbered zone.
  - The calibration measure compares M8 against both readers and reports reader-to-reader agreement
    beside it.
- **Philemon second translations.** Done after the owner's yes on 2026-12-23 (section 4.5;
  decision record `docs/decisions/T1320_RV1909_OWNER_DECISION.md`). The 32 difference-point readings
  are my unreviewed reading and need a Greek reviewer before any use beyond this pilot.
- **For the owner.**
  1. Change the calibration threshold to a relative one (section 4.3).
  2. Approve Hebrew and Greek review of the 3 unsupported seams and the 14 re-examine chunks.
     Alternatively, approve the full lift with this triage.
  3. Check the printed SBLGNT for Romans 16 (section 4.2).
