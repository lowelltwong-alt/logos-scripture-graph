# M8 original-language grounding and multilingual alignment audit

- Task: T1310 (research, report only). Date: 2026-12-16. Author: claude (claude-opus-5-5).
- Asked by: Lowell (owner), project thread "Audit M8 original-language grounding".
- Changes nothing: no chunk, method, gate, validator or source commitment was edited.
- Numbers marked MEASURED come from `docs/audits/T1310/measure_m8_ol_coverage.py`, whose output is
  `coverage.v1.json` in this folder, measured on `main` at 37d945f6 (2026-12-16). Later merges (for
  example Habakkuk to Malachi, PR #248) change the counts, so `--check` is expected to differ after them. Others name the file they were read from.
  INFERRED means my reasoning from those facts. ASSUMED means not checked.
- Independence: I read no M9 boundary decision, M9 chunk file or M9 book index. M9 appears below only
  through the owner's own summary and as an interoperability target. Nothing in this report should be
  placed in the context of a blind M8 or M9 writer, reviewer or ruling role except the "Handoff" and
  "What the lanes need to know" sections, which carry no boundaries.

## 1. Short answer

M8 is more original-language grounded than its file format shows, but its *data model* is English-first.

- **What is strong.** From Psalms onward, M8 writers read the Hebrew (OSHB/WLC) or Greek
  (Robinson-Pierpont, with SBLGNT disclosure) beside WEB and argue every seam from quoted original-language
  forms. 4,540 of 5,150 chunks (88%) quote Hebrew or Greek or cite an original-language reference
  (MEASURED). In the 17 earliest books, where writers often argued from English, a blind
  *original-language primary reviewer* still examined 2,148 of 2,353 review packets (91%) and
  challenged 837 of them (MEASURED). Every chunk records a rejected alternative (5,150/5,150, MEASURED).
- **What is missing.** No chunk has an original-language span. Every span is a range of **WEB verses
  in WEB numbering** (0 of 5,150 chunks carry an original-language span field; 0 spans fall inside a
  verse; MEASURED). Coverage is tiled and checked on WEB verses, and the only mechanical boundary check
  is an English sentence-end heuristic (`checks/lean_quality_check.py`). There are no correspondence
  records outside a 25-verse Philemon pilot. So the system cannot today navigate from a Hebrew or Greek
  word to a chunk, cannot express a boundary inside a verse (Gen 2:4, Dan 2:4), and cannot add a
  second translation except by going through WEB.
- **The root cause is upstream of M8.** `MASTER_CONTEXT.md` (human-gated) ranks the boundary hierarchy
  `book → source/license → USFM structure → sentence → literary genre → source-language → token budget`
  and says Hebrew/Greek "may override English convenience after review (future ADR-0006)". ADR-0006 was
  never written. M8 behaved better than that hierarchy, but the hierarchy is why the schema never grew
  an original-language span.

**Recommendation (option D, "anchor and verify").** Do not re-chunk the Bible. Build a thin,
edition-pinned original-language **anchor layer** (token addresses for OSHB/WLC and for both
Robinson-Pierpont and SBLGNT, with explicit versification schemes), mechanically **lift** every M8
chunk onto it, then **verify** only the seams the evidence flags, plus a **blind calibration sample**
that measures how much English shaped M8's boundaries and decides whether any genre needs fresh
original-language reconstruction. Translations, WEB included, attach to the anchor layer through
correspondence records; WEB stops being the hub. English M8 finishes unchanged.

## 2. What M8 has (sources)

Possessing a source is listed separately from using it in a decision.

| Source | Edition / pin | Books | Morphology | Where | Used in M8 decisions? |
|---|---|---|---|---|---|
| OSHB (Open Scriptures Hebrew Bible) | morphhb commit 3d15126f, WLC 4.20 text | 39/39 | yes: 306,785/306,785 words carry morph and lemma attributes; 4,948 words carry Aramaic morph codes (Dan, Ezra, Jer 10:11, Gen 31:47) (MEASURED) | `data/raw/original_language/hebrew/`, view under `data/candidate/.../openscriptures_oshb` | **Yes, primary Hebrew/Aramaic witness**: quoted in every Hebrew book from Psalms on; paragraph marks (petuha/setuma) disclosed per seam |
| UXLC (Unicode/XML Leningrad Codex) | 2.5 build 27.6 | 39/39 | no | same | Possessed; not cited in chunk records (MEASURED: 0 `uxlc:` refs) |
| Robinson-Pierpont Byzantine Textform | RP2018 text, byztxt tag v3.3.2 | 27/27 (+ separate PA and Acts 24 files) | no | `M8_fable/greek_substrate/byzantine_rp_PRIMARY` | **Yes, primary Greek witness** (owner decision OW-31, 2026-09-29) |
| SBLGNT v1.2 | Faithlife commit c4d241a9 | 27/27 | no (MorphGNT not staged) | raw + `greek_substrate/sblgnt_SECONDARY` | **Secondary**: disclosed where it differs from RP (`sbl:` refs in John, 1Cor, Rom etc.) |
| SBLGNT apparatus | same commit | 27/27 | n/a | `greek_substrate/sblgnt_apparatus` | Staged and hash-verified; **no tool parses it**; chunk notes say "no apparatus staged" for variant content |
| UGNT | commit 6377ea89 | 27/27 | yes | raw + view | Possessed; not used in chunk records |
| CNTR Statistical Restoration | commit 4be18e67 | NT (one TSV) | yes | raw + view | Possessed; not used in chunk records |
| Swete LXX (First1KGreek) | commit 8ee111eb | Dan, Ezek, Zech only | no | `greek_substrate/swete_lxx_REFERENCE_ONLY` | Reference only, CC BY-SA isolation terms |
| T960 library (Tischendorf 8, WH 1881, Nestle 1904, TR, CNTR BHP, Brenton LXX, Vulgate, 9 English translations incl. BSB) | per manifest | various | some | `data/raw/library/` | **Stored, not pipeline input.** Not used |
| IGNTP Greek manuscript transcriptions (CC BY subset) | per manifest | 1Cor, Col, Eph, Gal, John, Phlm, Phil, Rom | n/a | `data/raw/library/igntp-*` | Not used (0 chunk references, MEASURED) |
| WEB Classic | eBible USFM zip sha a745365f | 66 + deuterocanon | Strong's tags only | `data/raw/bible/eng-web` | **Address system and tiling unit for every chunk** |
| Macula Hebrew / Greek (syntax trees) | — | — | — | `data/raw/lexicon/macula-*` holds only `.gitkeep` | **Missing** |

**On the owner's laptop, outside Git (read this session, read-only):**

| Source | Licence | Location | Status |
|---|---|---|---|
| STEPBible TAHOT (Hebrew OT) and TAGNT (Greek NT), commit 5de0a47f | CC BY 4.0, but STEPBible asks that copies not be reposted, so it stays outside the public repo (T961) | `C:\LogosExternal\bible-sources-open-private` (sha256 876e37e7… matches its manifest, MEASURED) | **Not used by M8 yet. The single most useful source for this work** (see §7) |
| Codex Sinaiticus transcription v1.05 | CC BY-NC-SA 3.0 | `C:\LogosExternal\bible-sources-noncommercial` | Storage only; any AI processing needs a separate owner decision (T960 rules) |
| IGNTP full archives (Rom, Gal, Eph, Phil) incl. NC files | mixed | same | Storage only, same rule |

I did not find the desktop M8 session's working tree (the one finishing Revelation and the Gospels) in
the three approved folders; `03_World_View\logos-scripture-graph-repo` is an old checkout with no chunks.
Its sources are the same governed ones as above unless it staged others; ask it to confirm (see Handoff).

**What is absent everywhere:** any Hebrew critical apparatus (BHS/BHQ are copyrighted), Dead Sea
Scrolls transcriptions, a full LXX in the pipeline, Aleppo Codex text, NA28/UBS5 apparatus, Spanish or
any non-English translation, word-level alignments, and any physical manuscript examined directly.
Having WLC means one manuscript (Leningrad B19a) as edited; it does not mean the Masoretic tradition,
let alone Qumran or the versions, has been examined.

## 3. Coverage table

Status: **complete** = present for all 66 books and used; **partial**; **missing**; **unverified** =
present but never checked against anything independent.

| Layer | Status | Measure |
|---|---|---|
| Hebrew/Aramaic operational text (OSHB/WLC) | complete | 39/39 books, 23,213 verses, 306,785 words (MEASURED) |
| Hebrew morphology | complete in source, partial in use | 100% of words tagged; morphology or tag layer used in 1,589 chunks, all OT, chiefly Esth, Job, Ps, Prov, Ezek, Dan and the Minor Prophets (MEASURED flag `strong_or_hebrew_tags_used`) |
| Greek operational text | complete | RP 27/27, SBLGNT 27/27, UGNT 27/27, CNTR 27 |
| Greek morphology for the primary witness | **missing** | RP and SBLGNT staged without morphology; NT grammatical labels are the writer's reading, tier INFERRED (method v8 §18); 0 NT chunks flag a morphology layer (MEASURED) |
| Syntax / clause trees (Hebrew, Greek) | **missing** | Macula folders empty |
| Hebrew textual variants | partial | ketiv/qere only (1,260 qere markers in OSHB, cited where relevant, e.g. Ezekiel, Daniel); no apparatus, no DSS, no LXX comparison outside three books |
| Greek textual variants | partial, unverified | RP↔SBLGNT↔WEB verse-existence crosswalk for all 27 books (7,924 verses unflagged, 36 exceptions, `greek_substrate/README.md`); six variant zones held, not decided; SBLGNT apparatus unparsed; IGNTP unused |
| Versification crosswalks | partial | Greek: one governed crosswalk (all 27 books). Hebrew: **per-book scripts** inside `sp_durable/<Book>/` (e.g. Hos, Joel, Ezek, Ps, Dan); no repository-wide WEB↔MT crosswalk |
| Chunks (English reading units) | 55/66 on `main` (5,150 chunks); +6 in open PRs #248 (Hab–Mal) and #251 (Heb); 5 on the desktop track (Rev, Matt, Mark, Luke, Acts) | MEASURED for `main` |
| Original-language citation in the writer's record | 88% | 4,540/5,150 (MEASURED). 610 chunks have none: Gen 61, Exod 102, Lev 104, 1Sam 106, 2Sam 51, Prov 161, Ps 22, Job 3 |
| Independent original-language review | 91% in the 17 old-ladder books | 2,148/2,353 packets (MEASURED); gaps Deut 118, Judg 77, Josh 10. Books reviewed under `sp_durable/` or the lean process: one blind full-read reviewer per book; whether that reviewer read the original language per row was **not measured** in this pass |
| Explicit original-language span per chunk | **missing** | 0/5,150 (MEASURED) |
| Sub-verse boundaries | **missing** | 0/5,150 spans inside a verse (MEASURED); Daniel 2:1-4 is labelled `mixed` language at row level because the Hebrew→Aramaic switch inside 2:4 cannot be represented |
| Separate original-language reading units | **missing** | none exist |
| Correspondence / alignment records | **missing** (pilot only) | 28 verse-level records, all Philemon, `inferred`, `low` confidence, `unreviewed` (MEASURED). Schema `alignment_record.v2` exists and already supports one-to-one, one-to-many, many-to-one, many-to-many, null and unresolved |
| Second translation | **missing** | nothing ingested beyond WEB as pipeline input |
| Decision trail (rationale, rejected alternative, confidence, reviewers, disputes) | complete for M8 chunk boundaries | 100% rejected alternative; lean books add `disputes.json` |

## 4. Answers to the ten audit questions

1. **Exact sources.** §2. Hebrew/Aramaic: OSHB (WLC 4.20) primary, UXLC possessed. Greek: RP2018 primary,
   SBLGNT v1.2 secondary, UGNT and CNTR possessed, Swete LXX reference for three books.
2. **Editions, morphology, apparatus.** OSHB morphology complete; UGNT and CNTR morphology possessed but
   unused; no morphology for RP or SBLGNT; SBLGNT apparatus staged but unread by tools; no Hebrew apparatus.
3. **Complete across 66 books?** Texts yes. Chunks 55/66 on `main` today, 66/66 once the open PRs and the
   desktop track land. Original-language spans 0/66.
4. **Do the original languages determine boundaries?** It changed over time (INFERRED from the records):
   - Earliest books (Gen–2Sam era, plus parts of Prov and Ps): writers argued mainly from WEB text; the
     original language entered as an independent reviewer who could challenge (and did, 837 times), so
     those boundaries were *English-proposed and Hebrew-tested*.
   - From Psalms/Ecclesiastes onward and in every lean book: the writer reads WEB and the Hebrew/Greek
     side by side in a working file ordered by WEB verses, cites the original-language seam evidence and
     discloses the received paragraph marks. Here the original language is a genuine **decision input**,
     and the method bans translation punctuation and headings from driving a boundary (tier-4 rule).
   - In every book, though, the boundary *positions* are restricted to WEB verse edges, coverage is
     checked on WEB verses, and an English sentence-end heuristic is the only mechanical boundary check.
     So English constrains *where a boundary can be written* even when the original language decides
     *which* of those positions is right.
   - Greek: RP was chosen as primary partly because its verse existence matches WEB one-to-one (OW-31
     wording). That is a convenience criterion, not a text-critical one. It is a legitimate owner choice,
     but it should be stated as such and it means M8 (RP) and M9 (SBLGNT) do not share a Greek base text.
5. **Explicit original-language span per chunk?** No (0/5,150). It can be derived for most chunks
   through the verse crosswalks, but that derivation exists only per book in scripts, and fails wherever
   a unit boundary falls inside a verse.
6. **English and original-language units represented separately?** No. There is one unit, addressed in WEB.
7. **Navigation both ways?** English→original language: by verse, through per-book maps (Hebrew) or the
   governed Greek crosswalk. Original language→English: not represented. No token-level links.
8. **Another translation without re-chunking?** Not properly today. The only route would be
   translation→WEB→original language, which is exactly the transitive equivalence the owner forbids.
   With the anchor layer in §5, yes: a translation needs correspondence records, not a re-chunk.
9. **Variants, annotation gaps, versification preserved?** Partly. Ketiv/qere and RP/SBLGNT verse-existence
   differences are disclosed; versification differences are handled per book; the six NT variant zones are
   held, not decided. Missing morphology is *not* confused with missing text in the Greek tools
   (WEB empty verse markers are detected; `greek_substrate/README.md`), but there is no general rule or
   validator for that distinction across the Hebrew books.
10. **Missing, incomplete, inferred or unverified evidence.** Greek morphology (inferred labels), syntax
    trees, Hebrew apparatus, LXX/DSS/versions, word alignment, a governed Hebrew crosswalk, separate
    original-language units, and an independent check of the 610 English-argued chunks outside the
    old-ladder review coverage (Prov 161, Ps 22, Job 3) and of the unreviewed Deut/Judg/Josh packets.

## 5. Options evaluated

Scores are my judgment (INFERRED): ++ strong, + good, 0 neutral, − weak, −− poor.

| Criterion | A. Fresh OL reconstruction | B. Reverse alignment | C. Verified reuse | **D. Anchor and verify (recommended)** |
|---|---|---|---|---|
| Biblical faithfulness | + | 0 | + | ++ |
| Original-language accuracy | ++ | − (inherits English cuts) | + | ++ (sub-verse seams reopened) |
| Literary and discourse integrity | + (but loses 5,150 argued decisions) | 0 | + | ++ |
| Preserving legitimate ambiguity | + | − (forces one mapping) | + | ++ (competing hypotheses are records) |
| Academic defensibility | + | −− ("translation-derived") | + | ++ (bias measured, not assumed) |
| Independence from translation bias | ++ | −− | 0 | + to ++ (blind calibration sample) |
| Future multilingual expansion | + | − (WEB stays the hub) | 0 (needs a model) | ++ (translations attach to the anchor) |
| Auditability, reproducibility | + | 0 | + | ++ (every lift and verdict is a record) |
| Computational / token efficiency | −− (a second full campaign, ~1 year at current pace) | ++ | + | + |
| Preserving completed work | −− | + | ++ | ++ |

- **A** answers the bias worry by brute force and throws away the most expensive asset M8 has: thousands
  of argued, reviewed decisions with rejected alternatives. It is also the slowest path to any
  multilingual function, and it would itself need a data model it does not specify.
- **B** is cheap but bakes the English cut positions into the original-language layer and labels them
  as grounded. That is the outcome to avoid.
- **C** is right in spirit but does not say *what structure* the reused work lands in, or *how much*
  re-examination is enough.
- **D** is C plus a concrete architecture and an evidence-driven stopping rule: measure translation
  influence on a blind sample, and reconstruct only where the measurement says to.

### The recommended architecture (D)

Five layers, each its own record type, never merged:

1. **Witness and edition layer.** Pinned editions as they exist (OSHB/WLC 4.20, UXLC 2.5, RP2018,
   SBLGNT 1.2, later others). Manuscripts and transcriptions stay separate objects; an edition is never
   described as if it were its manuscripts. Already largely in place (`source_manifest.yaml`,
   `witness.schema.json`).
2. **Anchor layer (new).** Stable token addresses per edition, e.g. `oshb:Gen.2.4!7` (book, MT chapter,
   verse, word, with prefix and suffix segments) and `rp:Rom.16.25!1`. Every versification scheme in use
   (MT, WEB/English, RP, SBLGNT, LXX later) is a named scheme with an explicit crosswalk. A
   **cross-edition token crosswalk** (RP↔SBLGNT, built from TAGNT's per-word edition membership, and
   OSHB↔UXLC) lets M8 (RP) and M9 (SBLGNT) be compared word by word. Missing morphology is a property
   of a token, never the absence of the token.
3. **Original-language reading units (new).** Each unit is a token range (possibly noncontiguous) in a
   named edition, with its decision trail. M8's existing chunks enter here by *lifting*: a deterministic
   tool maps each WEB-verse span to the token range it covers and writes a lift record
   (`lift_status: lifted_unverified`, with the crosswalk used). Units can begin or end inside a verse.
4. **Translation reading units.** WEB's M8 chunks stay exactly as they are, as WEB's own literary units.
   Any future translation keeps its own units.
5. **Correspondence records.** One record links a translation unit (or verse, clause or word) to an
   original-language range, using the existing `alignment_record.v2` types plus fields for partial,
   reordered, noncontiguous, explicitly absent, competing hypotheses, variant-dependent and
   language-switch cases. Every record names its evidence, method, confidence, reviewer and the edition
   it is valid for. **No translation-to-translation equivalence is ever inferred**: a Spanish record must
   cite original-language evidence directly; sharing a WEB unit proves nothing.

**Verify step.** After lifting, a deterministic triage puts every seam in one bucket:
- *Clean*: verse-edge seam, no versification divergence, original-language evidence cited by writer or
  reviewer, no open dispute → kept, receipt written.
- *Re-examine*: seam inside a versification-divergence zone, a language switch, a known sub-verse crux, a
  variant zone, an edition placement difference (e.g. Rom 16:25-27 printed at 14:24-26 in RP), an
  unflagged open English sentence end (41 known on `main`), or a chunk whose writer cited no original
  language and which had no original-language reviewer.
- *Calibration*: a stratified random sample (about 5% of seams, every genre) re-chunked **blind** from
  the original language only, with no WEB in view and no M8 or M9 boundaries. The disagreement rate per
  genre is the measured translation influence. If a genre exceeds a threshold the owner sets in advance
  (I suggest 10% of seams moved for substantive reasons), that genre is reopened in full by fresh
  original-language reconstruction (option A, but only where the evidence asks for it).

## 6. What can safely be reused, and what needs redoing

**Reuse as is:**
- All governed source archives, manifests, hashes and licences; the Greek substrate and its tools; the
  per-book Hebrew verse maps (as inputs to one governed crosswalk); the `alignment_record.v2` schema; the
  Philemon pilot as a test fixture.
- Every M8 chunk as a **WEB translation unit**, unchanged, with its rationale, rejected alternative,
  reviews and disputes.
- Every M8 chunk as a **candidate original-language unit** after lifting, where the triage marks it clean.
- The original-language reviewer verdicts in the old-ladder books, as evidence attached to the lifted units.

**Redo or do for the first time:**
- A governed WEB↔MT crosswalk for all 39 books (consolidating the per-book scripts) and an RP↔SBLGNT
  token crosswalk.
- Original-language review of the seams of the 610 chunks with no original-language citation where no
  original-language reviewer is on record (at least Prov 161, Ps 22, Job 3; confirm Gen–2Sam coverage
  per seam), and of the 205 old-ladder packets without one (Deut, Judg, Josh).
- Every re-examine seam (estimated 10–15% of about 5,900 seams across 66 books; INFERRED from the
  number of versification zones, language switches, variant zones and open ends, to be measured by the
  triage tool before work starts).
- The calibration sample, and any genre it reopens.
- Never manufacture history: where a legacy decision has no recorded original-language reasoning, the
  lift record says `UNAVAILABLE` and the verify step supplies a fresh, dated judgment instead.

## 7. Additional source, licensing and technical needs

Each download still needs the owner's per-file yes (standing M8 rule).

| Need | Proposed source | Licence (verify at staging) | Why |
|---|---|---|---|
| Cross-edition Greek word crosswalk, Greek morphology, early variants | STEPBible TAGNT (already on the laptop) | CC BY 4.0, keep outside the public repo per T961; derived token IDs and alignment records may be committed if they carry no text | Per-word membership in Byz/NA27/NA28/TR/SBL/Tregelles/WH/Tyndale, variants before AD 500 used by translators. Note its Byz column is RP 2005, not RP2018: diff before trusting |
| Hebrew word segmentation, morphology, Leningrad-vs-other-MSS notes | STEPBible TAHOT (on the laptop) | same | Second, independent Hebrew tagging to cross-check OSHB |
| Clause and phrase structure | Macula Hebrew and Macula Greek (Clear Bible) | believed CC BY 4.0 (ASSUMED) | Clause boundaries for sub-verse seams; Greek side is based on SBLGNT and Nestle 1904, not RP |
| SBLGNT morphology | MorphGNT | believed CC BY-SA (ASSUMED; share-alike affects derivatives) | Only if TAGNT is not enough |
| Second English translation | BSB (already in `data/raw/library`, public domain) | public domain | Pilot of a second translation; promote from library to pipeline input |
| Spanish | Reina-Valera 1909 (eBible.org) | public domain (ASSUMED) | Pilot of a non-English translation |
| Hebrew apparatus, DSS, LXX | none open at scholarly quality | BHS/BHQ copyrighted | Record as a known gap; Swete/Brenton LXX only as reference |

Technical: an anchor-layer schema (`source_token_address`, `versification_scheme`, `reading_unit.ol`,
`correspondence_record`) and an ADR-0006 that sets original-language boundary precedence. The
`MASTER_CONTEXT.md` boundary hierarchy needs an owner edit, because it is human-gated.

## 8. Specialist and subagent workflow

Existing M8 roles that carry over: writer (Fable), blind original-language primary reviewer, blind
literary-form reviewer, ruling role (boss), confirm checker distinct from the author, deterministic
validator suites, disputes record. New capabilities:

| Role | Model tier | Blind to | Job |
|---|---|---|---|
| Crosswalk engineer (tools only) | Sonnet-class + code | n/a | Build anchor layer, crosswalks, lift tool, triage tool; planted-failure fixtures |
| Original-language unit writer | Fable | WEB text, M8 and M9 boundaries (calibration); M9 always | Blind calibration units from Hebrew/Aramaic or Greek only |
| Hebrew/Aramaic reviewer | Opus-class | other reviews | Re-examine seams; Aramaic named as a competence |
| Greek reviewer | Opus-class | other reviews | same, with RP and SBLGNT both in view |
| Text-critical reviewer | Opus-class | other reviews | Variant zones, edition placement, ketiv/qere, versification; never chooses a reading |
| Discourse/literary reviewer | Opus or Fable | other reviews | Genre-level unit integrity |
| Alignment specialist (per target language) | Opus-class, plus a human speaker when available | other alignments of the same unit | Writes correspondence records from the original language, never via WEB |
| Appeals and fresh adjudicator | Fable, a session that has not seen the dispute | first-round identities | Material disagreements only |
| Final verifier | different model from the author | — | Checks the final bytes and the records |
| Meta-reviewer | Opus-class | — | Samples 10% of verdicts per role and grades the specialists themselves |

Token efficiency: deterministic tools do lifting, triage and every structural check; models read only
re-examine seams and the calibration sample; clean seams get a receipt, not a review.

## 9. Pilot (before any scaling)

Six passages, each chosen to break one assumption. All are in books already closed on `main` except
where noted, so no blind lane is affected.

| # | Passage | Tests |
|---|---|---|
| 1 | Gen 1:1–2:25 | Sub-verse seam (2:4a/2:4b); English-argued legacy chunk; old-ladder OL review evidence |
| 2 | Ps 51 (WEB 1–19 = MT 3–21; superscription = MT 1–2) | Versification offset; superscription as text |
| 3 | Dan 2:1–49 | Hebrew→Aramaic switch inside 2:4; ketiv/qere |
| 4 | Joel 2:28–3:21 (= MT 3:1–4:21) | Chapter-number divergence |
| 5 | Rom 14:23–16:27 | Edition placement (doxology at 14:24-26 in RP and WEB, 16:25-27 in SBLGNT); RP↔SBLGNT token crosswalk |
| 6 | Philemon (whole) | End-to-end: WEB + BSB + Reina-Valera 1909 correspondence, each from the Greek; IGNTP as witness objects |

Pilot outputs: anchor records, lift records, triage buckets, two blind calibration units per passage,
correspondence records for three translations in passage 6, the validator suite with every planted
failure below caught, and a short report with measured costs. Success: every planted failure fails,
every lift is reproducible, and the owner can navigate each passage word→unit→translation and back.

## 10. Automatic validation and planted failures

Every check prints how many items it compared and fails on zero (lesson from M8's own ledger).

Validators: anchor addresses resolve in the pinned edition; edition sha matches the manifest; each
original-language unit set tiles its edition's tokens exactly once (or declares gaps); every lift record
names its crosswalk and reproduces byte-identically; every correspondence record cites original-language
evidence and an edition; no record infers equivalence between two translations; a token with no
morphology stays a token; explicitly absent text is a record, not a missing row; language of each token
range matches its morphology prefix; every decision has rationale, rejected alternative, confidence,
reviewer identity and brief hash; M9 contamination scan of every blind brief and packet.

Planted failures (each must fail):
1. A correspondence record pointing at `oshb:Gen.2.4!40` (no such word).
2. Joel WEB 3:1 mapped to MT 3:1 instead of MT 4:1.
3. Ps 51 lifted without the two-verse superscription offset.
4. Dan 2:4 unit labelled Hebrew only.
5. Rom 16:25-27 SBLGNT tokens cited under an RP address.
6. A Spanish record whose only evidence is a WEB unit (transitive equivalence).
7. A token with missing morphology dropped from tiling (annotation gap treated as missing text).
8. Acts 8:37 represented as text in an edition that prints no such verse.
9. One token covered by two units, one uncovered.
10. A legacy decision given an invented rationale where the record is empty (must say UNAVAILABLE).
11. A blind brief containing a hashed M9 span set.
12. An edition file whose sha differs from its manifest.
13. A check that compares zero items and reports GREEN.

## 11. Effort and effect on the current campaign

Estimates, INFERRED from M8's measured pace (lean books: a few days for small books, about a week for
large ones) and from the counts above.

- **Pilot:** about 1–2 weeks of agent time, one lane, touching only new files under
  `data/candidate/original_language_evidence/` and `docs/`.
- **Full anchor-and-verify:** tools and crosswalks 1–2 weeks; lifting all 66 books is mechanical (days);
  verification of re-examine seams and the calibration sample about 6–10 weeks as a third lane; any genre
  reopened by calibration adds roughly a lean-book cycle per book reopened.
- **Effect on English M8: none required.** Lane B's last five books (PR #248), Hebrews (PR #251) and the
  desktop track (Rev, Matt, Mark, Luke, Acts) finish under the lean process exactly as approved. The
  anchor work reads closed books only and writes new files only. Run it as a separate lane; do not start
  verification of a book until that book has closed.

## 12. Assumptions I challenge

1. **"Original-language grounded" needs a choice of text, not just a language.** M8's NT primary is
   Robinson-Pierpont, M9's is SBLGNT. A boundary can be right in one edition and meaningless in the other
   (Rom 16:25-27). Anchor to editions explicitly and keep both; comparison must go through a token
   crosswalk, never through verse numbers alone.
2. **Reconstruction is not the same as independence.** A fresh campaign by the same model family, with
   the same method, is not independent of M8 in the way that matters. Measured disagreement on a blind
   sample is the defensible evidence of bias; a second full campaign is not.
3. **Unit counts are not comparable.** M9's 1,789 units and M8's projected 5,900 or so chunks (5,150 measured on `main` plus 11 books in progress) are different
   granularities, not better or worse coverage. Compare seams (does a boundary fall here, and on what
   evidence), not counts.
4. **Word-level alignment of every translation to the original is a very large job.** Start with
   unit- and verse-level correspondence, add clause level where units split verses, and add word level
   only where a question needs it or an open alignment exists to verify.
5. **WEB's Strong's tags are not alignment.** They are a translation-side hint (as the T439 manifest
   already says) and must not be promoted.
6. **A legitimate English unit can differ from the original-language unit.** That is a correspondence
   fact to record, not an error to fix in WEB.

## 13. Interoperability with M9 without convergence

Both campaigns write original-language units against the same anchor addresses (M9's SBLGNT units
directly, M8's RP units through the token crosswalk). A comparison lane runs only after **both** have
frozen the books compared, reads both, and records agreement, disagreement and the evidence each side
cites, without editing either. Nothing from that comparison goes into a blind brief for any later book.

## 14. Owner decisions needed

1. Approve the pilot (§9) as the next step. Recommended.
2. Approve drafting ADR-0006 (original-language boundary precedence) and a proposed edit to the
   `MASTER_CONTEXT.md` boundary hierarchy, for the owner to accept or reject.
3. Confirm that M8 keeps RP2018 as its Greek primary and *adds* SBLGNT token anchoring alongside, rather
   than switching. Recommended: keep, add.
4. Per-file yes for: promoting BSB from library to pipeline input; Reina-Valera 1909; Macula Hebrew and
   Greek; and permission to process STEPBible TAHOT/TAGNT locally for derived token IDs.
5. The calibration threshold that reopens a genre (suggested 10% of seams moved for substantive reasons).
