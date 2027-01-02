# Jeremiah book strategy (M8_fable, m8-mesh-r3) — fable-authored, Phase 1

- Owner gate: ruled 2026-08-28 in chat ("continue" — all recommendations adopted, Q1-Q5 + R1-R4;
  the Isa continue-against-recommendations pattern). Gate report preserved at
  sp_durable/Jer/freeze/CYCLE_STATE.md §OWNER GATE REPORT 2026-08-28.
- Substrate: WEB (T421 canonical USFM) + OSHB/WLC (T430 lane), staged and byte-verified at
  sp_durable/Jer/ (Phase 0 complete, smoke-proven; live SP rebuilt per session).
- Status: candidate-only, NON-AUTHORIZING research. No theology, no canon/authorship positions beyond what the book itself says (the words of Jeremiah, 1:1-3; Baruch wrote them on a scroll at his word, 36:4, 36:32),
  no preferred readings. The ERROR_PATTERN_LEDGER forward-application law was re-derived from the
  ledger at brief-authoring time (E-01..E-18 + B8-RECORD; this document and the briefs carry the
  ledger-named behaviors).

## §1 Objective and shape

Tile all 1,364 WEB verses of Jeremiah into adversarially reviewed candidate chunk rows under the
ruled at-scale HYBRID (Q2 = the Isa option C, unchanged in shape):

1. Whole-book writer wave: 20 sonnet part-writers over tier-1-seam-aligned parts (§9), gated by
   the 10-member Tier-0 validator suite (writer-facing; nfd HARD per E-01, cap_sweep HARD per
   E-02 — the R4 upgrades are CONFIRMED by the ruling).
2. FULL dual-blind primaries — LF (sonnet) + OL (opus) — over ALL rows, part-batched sessions.
3. r3-scoped peer round (challenged rows + ~10% supported sample), per-batch boss rulings.
4. Author wave consuming peer remedies as work orders (trust + spot-check n<=5 per part);
   validator suite re-run replaces the rev re-review for mechanical classes.
5. ONE book-level spot wave with dedicated lanes: cross-part-seam, offset-zone,
   second-generation checklist (E-17 vindicated), and the B-8 LF-SUPPORT AUDIT LANE BY DEFAULT
   (ledger law: no ledger sentence may call LF supports verified for books lacking the lane).
6. ONE postcheck (validator suite + one model postcheck agent), then book-close assembly.
7. Every remedy consolidation MUST emit an explicit corpus_wide_orders list beside the per-row
   docket, each order carried to execution as its OWN sweep (E-18).
8. Durable part-cursor appended to SP/Jer/freeze/CYCLE_STATE.md at every session boundary,
   mirrored to sp_durable/Jer/.

Budget (ruled Q5): ~45M subagent tokens ± 20% at full Isa depth; per-session soft cap ~7M with a
MANDATORY owner check-in before crossing 8M; the standing owner budget law governs — over-budget
is acceptable when NECESSARY, the bar is zero WASTED tokens; flag projections early.

## §2 Device matrix (byte-swept; MT-keyed except as stated; consume jer_device_inventory.json, don't re-derive)

### §2a Prophetic frame spine (tier-1) — literary_form_decision_matrix

The word-event formula system is the book's primary macro-seam device — THREE shapes, never
blended (all counts are verse counts, MT keys):

- `vayehi debar-YHWH` — 21 vv, 20 verse-initial (the ONE non-initial is 42:7, after the
  ten-days wait). Narrative word-event onsets (incl. 43:8 in Tahpanhes).
- `ha-davar asher hayah el-Yirmeyahu` — 11 vv: 7:1, 11:1, 18:1, 21:1, 30:1, 32:1, 34:1, 34:8,
  35:1, 40:1, 44:1. The prose-sermon superscription shape; these are the frame-opening spine.
  25:1 is NOT a member: its bytes read `asher hayah AL-Yirmeyahu` (ayin-lamed, "concerning") —
  a one-site AL-variant davar header, its own count object (E-03-instance correction
  2026-08-28, byte-verified against verse_map_oshb; the byte-derived inventory JSON was
  always right; the prose list here and in TOOLKIT.md had substituted 25:1 for 34:8).
- `asher hayah debar-YHWH el-Yirmeyahu` — 4 vv: 14:1 (drought), 46:1 (nations rubric),
  47:1 (Philistines), 49:34 (Elam). The OAN/topical header shape.

Supporting tier-1 signals: koh-amar onsets WITH a frame-owner change (census 153 vv — 152
koh-amar-YHWH incl. 50 tsevaot + the 7:20 adonai-YHWH stack; FRAME-OWNERSHIP HAZARD: Hananiah
speaks the full divine formula as a false prophet at 28:2, 28:11, and chs 27-29 embed formulas
inside quoted speech and letters — every koh-amar claim names WHOSE MOUTH); explicit
addressee/scene/participant shifts (incl. reign changes: 37:1); discourse-frame imperatives
(4:5 declare-and-blow, 10:1 hear-the-word); date-formula onsets (verse-initial date frames 28:1,
36:1, 36:9, 39:1, 39:2 (bet+cardinal shape), 52:4, 52:29-31; header-internal dates 1:2
(bet+cardinal, inside the superscription), 25:1, 32:1, 45:1, 46:2, 51:59, 52:28 — the two
bet+cardinal sites are the E-03-instance correction 2026-08-28, byte-verified;
`bereshit mamlekhet` at THREE byte-verified sites in two spellings: 26:1 mamlekhut (vav
plene) verse-initial, 27:1 mamlekhet verse-initial, 28:1 mamlekhet MID-VERSE after
vayehi-bashanah-hahi (E-03-instance correction 2026-08-28) — the dated-prose spine of
chs 21-45 + 52); vision-report
openings (1:11-14 almond/pot, 24 figs); OAN headers (SIX lamed-initial: 46:2 Egypt, 48:1 Moab,
49:1 Ammon, 49:7 Edom, 49:23 Damascus, 49:28 Kedar/Hazor; four non-lamed shapes: 46:1 rubric,
47:1, 49:34, 50:1 `hadavar asher dibber`; 51:16 `le-qol` is a FALSE lamed candidate).

`neum-YHWH` at 162 vv (OT's densest; 169 vv carry the token) is CLOSURE CORROBORATION ONLY
(ruled Q3): it closes a unit only where a fresh tier-1 onset follows. Stack shapes are their own
count objects: `neum adonai YHWH (tsevaot)` (2:19, 2:22, 49:5, 50:31); the melekh-signature
`neum ha-melekh YHWH tsevaot shemo` (46:18, 48:15, 51:57); the 23:31 verse carries BOTH the
formula and the book's only VERB na'am (of the false prophets) — noun/verb split before any digit.

hoy: role split BEFORE any digit — woe onsets 22:13, 23:1 (+ 48:1 inside the Moab header,
50:27 after the battle call); day-alas 30:7; funeral cries 22:18 (fourfold, bare AND
vav-prefixed) and 34:5 (ve-hoy ONLY — invisible to bare sweeps); 47:6 sword apostrophe.
אוי is a different lexeme (10 vv).

The 51:64 COLOPHON ("Thus far are the words of Jeremiah") closes ch 51 BEFORE the ch-52
appendix — a first-order macro-structure byte fact anchoring the M10|N11 frame seam.

### §2b Parashah layer (tier-3 WEAK — Prophets; single witness)

The campaign's LARGEST layer: 58 petuchah (PE) + 246 setumah (SAMEKH) over 303 marked verses
(pmarks_Jer.json). Owner addendum: in the Prophets this is WEAK corroboration — never a
boundary driver, single-witness disclosed on every citation, PE never conflated with SAMEKH,
absence NEVER counterevidence. The span-relevant mark-disclosure SYMMETRY sweep (check_marks)
is the heaviest of the campaign — stage the pmarks read in every workflow.

### §2c Formulas and refrains (staging spine; writers re-collate from bytes)

Divine-name objects (each its own count object, never blended): YHWH 604 vv; YHWH-tsevaot 71;
the FULL stack `YHWH tsevaot Elohei Yisrael` 32 vv (a Jer signature); adonai-skeleton token 13 vv,
POINT-AWARE split (E-03-instance correction 2026-08-28): 11 divine-title sites (qamats) + 2
courtly adoni sites (hiriq: 37:20, 38:9 — "my lord the king" to Zedekiah); the courtly
role-split IS live in Jer's narrative zone, exactly the Isa pattern — name the form before
any adonai digit. PREFIXED la-adonai is its own token object (second E-03-instance
correction 2026-08-28): 46:10 (twice) + 50:25, both divine stacks, both OAN-block —
invisible to a bare-token sweep. (49:34's `bereshit malkhut` is likewise a different noun
form from the three bereshit-mamlekhet sites — byte-checked, per-site object.) Doxology twin: 10:12-16 = 51:15-19
(cross-reference as texture, never as a boundary driver by itself). The shaqed/shoqed call-vision
pun (1:11-12, byte-verified) vs שקר falsehood (34 vv) — 2-letter-overlap sweeps blend keyword and
pun. The שוב return/turn family is Jer's signature wordplay (3:1-4:4 cluster; meshuvah 5 vv):
the staged tools carry NO morphology layer — every root-level claim needs its own per-form sweep
with the form named (bare/prefixed token = only 8 vv; that digit is NOT "the shuv motif").

### §2d Texture + cohesion signals (staging; never row evidence alone)

517 of 1,364 WEB verses open poetry lines — prose-heavier than Isa; the poetry concentrates in
chs 1-25 + 30-31 + 46-51, the narrative prose in chs 26-45 + 52. 21 WEB paragraph-continuation
folds are LIVE, clustered in narrative chapters (1:11/13, 24:3, 32:8, 36:14-15, 37:14/17, 38:12,
40:5/14, 41:8, 44:25, 52:3/27-30 among them). Named-figure spelling variance is a sweep hazard,
not evidence (§4 of TOOLKIT catalog): Nebuchadnezzar FOUR spellings incl. the 49:28 K/Q plene
byform; Jehoiachin/Jeconiah/Coniah THREE name forms; Jeremiah long/short; Shiloh THREE spellings
across five sites; Babylon digits name their token (בבל vs directional vs Chaldeans).

### §2e Disclosure objects (MT-keyed inventories in pmarks_Jer.json)

- Paseq: 157 segs / 146 vv — COUNT-ONLY (position claims unsourceable; WARN arm), seg layer,
  single-witness.
- Ketiv/qere: 141 notes / 124 vv — the campaign's LARGEST K/Q inventory. ONE inside the offset
  zone: MT 9:7 (= WEB 9:8). Twelve doubled-note verses (3:19, 4:19, 6:25, 13:20, 14:14, 22:23,
  48:7, 48:20, 49:39, 50:6, 50:11, 51:34). The 49:28 K/Q rides on the KING'S NAME. Check pmarks
  kq before counting or slicing in ANY K/Q verse.
- Special letters: exactly ONE — the x-small NUN at MT 39:13. Large letters: NONE (fabrication
  class). Selah, reversed/suspended nun: NONE (fabrication classes).
- OSHB exegesis notes at MT 29:23 and 48:44 (single-witness apparatus, not text bytes).
- Morph tally: 21,961 H + 15 A codes; ALL A codes in 10:11 (§3 island).

## §3 Numbering + language discipline

NOT an identity book — EXACTLY ONE offset zone, pure renumbering, NO split (byte-proven,
web_mt_offset_map.json): **MT 8:23 = WEB 9:1; MT 9:1-25 = WEB 9:2-26** (WEB ch 8 = 22 vv / MT
23; WEB ch 9 = 26 / MT 25; totals EQUAL at 1,364 — arithmetic excludes any split; the crosswalk
is INJECTIVE both directions). Convention: bare/web: refs and row spans = WEB; oshb:/pmarks = MT.

**R1 (ruled): the one-zone dual-cite Tier-0 rule** — any structured ref touching WEB ch 9 (web:
side) or MT 8:23 / MT ch 9 (oshb: side) MUST carry an explicit dual or numeric qualifier
(`web:Jer.9.1 = oshb:Jer.8.23`, or `(MT 9:3)` after a web: ref). Elsewhere duals stay optional
but any written dual must be arithmetically right (citation_sweep enforces). Single-verse spans
use the full X-X form. Use jer_lib.web_to_mt()/mt_to_web() always; never hand-assume. Jer.N.0 is
always invalid (no title pseudo-verses; 1:1 is an ordinary counted verse in both witnesses).
Any per-chapter digit touching chs 8-9 NAMES its numbering space.

**LANGUAGE ISLAND (campaign first for the Prophets): MT 10:11 = WEB 10:11 is the book's single
ARAMAIC verse** (identity numbering; byte-proven from morph codes; 10:10 and 10:12 are Hebrew).
Tier-0 symmetry arm: any row whose span covers WEB 10:11 must disclose the island.
check_language_zones enforces all three arms; collate reports the window's language.

## §4 Marker policy + cross-tradition scope — source_metadata_evidence_only_check

Jeremiah is the campaign's FLAGSHIP cross-tradition case: LXX Jer is famously ~one-eighth
shorter with the OAN block placed after 25:13 and internally re-ordered; 4QJer-b/d attest a
short Hebrew text type; blocks like 33:14-26, 39:4-13, 52:28-30 are LXX-absent. NONE of that
touches this campaign's two witnesses (WEB and MT both follow the MT arrangement; their only
numbering divergence is the chs 8-9 seam). ALL LXX/OG/Vulgate/Peshitta/Targum/DSS/Qumran
material — including 4QJer-b/d — is cross-tradition METADATA in prose only: never boundary
evidence, never counterevidence, never a boundary_evidence_refs entry (citation_sweep guards).
The 2 Kgs 24:18-25:30 parallel to ch 52 is intra-canon synoptic metadata: typed-relation
territory, NEVER boundary evidence for Jeremiah's seams (the Isa 36-39 ‖ 2 Kgs 18-20 law).
The OSHB KJV-variance layer is EMPTY for Jer (fourth book running) — inert; absence of notes
proves nothing. Tier-4 metadata (chapter/verse numbers, WEB headings/footnotes/¶/poetry-line
breaks, strong= attrs) is never evidence in either direction. WEB Jer carries ZERO editorial
apparatus lines; 11 inline [fn] sites.

## §5 Twelve-frame parent architecture (owner-ruled R2, 2026-08-28; byte-anchored)

Rows NEVER straddle a frame seam. Spans are WEB numbering; seam warrants are byte-anchored:

| Frame | Span (WEB) | Seam warrant at onset |
|---|---|---|
| F1 | Jer.1.1-Jer.1.3 | divrei-Yirmeyahu superscription + dated reign frame (1:1-3) |
| M1 | Jer.1.4-Jer.6.30 | vayehi word-event at 1:4 (call narrative); poetry cycle to the 6:27-30 assayer coda |
| M2 | Jer.7.1-Jer.10.25 | hadavar prose-sermon header 7:1 (temple sermon); contains the WHOLE offset zone + the 10:11 island |
| M3 | Jer.11.1-Jer.17.27 | hadavar header 11:1 (covenant sermon); confessions cycle; drought liturgy (asher-hayah 14:1) |
| M4 | Jer.18.1-Jer.20.18 | hadavar header 18:1 (potter); flask + stocks narrative; final confession 20:7-18 |
| M5 | Jer.21.1-Jer.24.10 | hadavar header 21:1 (Pashhur mission); kings + prophets cycles; figs vision (24) |
| M6 | Jer.25.1-Jer.29.32 | davar header (the 25:1 AL-variant, "concerning") + fourth-year-of-Jehoiakim date (cup oracle); trial (26); yoke (27-28); letter (29) |
| M7 | Jer.30.1-Jer.33.26 | hadavar header 30:1 + write-the-words command; the consolation core (Book of Comfort) |
| N8 | Jer.34.1-Jer.39.18 | hadavar header 34:1; dated narrative chain to the fall of Jerusalem (39) |
| N9 | Jer.40.1-Jer.45.5 | hadavar header 40:1 (after Ramah); Gedaliah-Egypt arc; Baruch oracle (45) |
| M10 | Jer.46.1-Jer.51.64 | asher-hayah nations rubric 46:1; header-bounded OAN; closes at the 51:64 colophon |
| N11 | Jer.52.1-Jer.52.34 | post-colophon appendix onset 52:1; 2 Kgs parallel as typed-relation metadata only |

## §6 unit_type vocabulary + granularity (owner-ruled Q1 + Q3) — over_split_risk_check

**Closed 13-value vocabulary** (operative-category law: per-bytes deviations allowed with a
one-sentence disclosure in device_notes; no free text):

superscription; judgment_oracle; salvation_oracle (the 30-33 consolation core and kin);
woe_oracle (hoy onsets — small but operative); lament_confession (the confessions 11:18-12:6,
15:10-21, 17:14-18, 18:18-23, 20:7-18 + communal laments 8:18-9:1 [zone!], 10:23-25, 14:7-9,
14:19-22); trial_speech (the 2:4-13 rib pattern; the ch-26 trial scene is narrative_prose —
type per bytes); prose_sermon (the hadavar-headed deuteronomic sermons: 7, 11, 17:19-27, 25 …);
narrative_prose (the biographical chapters); symbolic_act_report (13 loincloth, 18 potter,
19 flask, 27-28 yoke, 32 field, 35 Rechabites, 43:8-13 stones, 51:59-64 scroll-sinking);
letter_document (ch 29: "these are the words of the letter" 29:1); nations_oracle (the
header-bounded OAN units of 46-51 — Jer has NO massa headers; the lamed/asher-hayah/hadavar
header system replaces them); hymn_doxology (10:12-16 = 51:15-19 twin, 20:13 …); vision_report
(1:11-14, 24). servant_song and massa_oracle do NOT transfer to Jer.

**Granularity (ruled Q3)**: the three word-event header shapes bound parent units (the macro
spine); rows cut ONLY at tier-1 internal seams — koh-amar onsets WITH a frame-owner change,
explicit addressee/scene shifts, discourse-frame imperatives, date-formula onsets, vision-report
openings. neum-YHWH is closure corroboration ONLY (it closes a unit only where a fresh tier-1
onset follows — the Isa refrain-closes pattern applied to a dense formula). A symbolic act's
command/performance/interpretation = ONE unit unless a tier-1 seam intervenes. Frame + speech =
default larger unit (embedded oracles stay with their narrative frames — the Isa N4 ruling
pattern, applied to the whole Baruch complex). Chapter divisions NEVER cut (tier-4). Projected
~200-240 rows at ~5.7-6.8 vv average.

**The two ruled zones (Q4)**: (a) Baruch-narrative complex chs 26-45 — narrative_prose units at
scene/participant/date seams per the dated-header spine; ch 29 as letter_document; ch 36 scroll
narrative and ch 45 Baruch oracle each their own units; the 27:1 defective-Jehoiakim setting
crux DISCLOSED, with the name kept as the text has it (never silently corrected); 40:7-43:7 Gedaliah-Johanan arc = one narrative chain
with internal scene seams. (b) OAN block chs 46-51 — header-bounded nations_oracle parents per
the 6+4 header inventory; internal cuts at tier-1 (koh-amar frame changes, hoy onsets,
vocatives); the 50-51 Babylon complex (110 vv) gets internal stanza discipline with the doxology
twin cross-referenced as texture; 51:59-64 Seraiah commission closes the block at the
byte-asserted colophon; ch 52 = narrative_prose appendix, colophon-bounded.

## §7 Expected low-confidence regions — sidecar_specificity_plan

Hold honestly at medium_low/low with bespoke rationale rather than stopping; these are NEVER
decided: the 27:1 setting crux (defective Jehoiakim over Zedekiah-era events); the confessions'
speaker-frame edges (individual vs communal voice, esp. 8:18-9:1 IN THE ZONE and 10:23-25); the
25:13 "all that is written in this book" hinge and the cup-oracle's scope; the 30-33 consolation
core's internal seams (poetry-prose alternation without word-event headers in 30-31); 33:14-26
(LXX-absent — metadata in prose only, never an evidence claim); the 39:4-13 narrative overlap
with 52; OAN internal stanza seams in 50-51 (the densest repetition texture in the book); the
ch-25 sermon's pivot to the nations (25:15ff) where the OAN system is anticipated. E-02 binds:
whole-chapter spans sit at medium_low/low + frontier flag + cap disclosure (cap_sweep is HARD).

## §8 Register + hygiene (verbatim into every brief)

Row prose (all 22 fields) never contains: decision-ids, strategy-file/§ citations, erratum or
repair narration, positional row references (incl. "that row"), cross-part references,
file-order talk, review-actor names, tool filenames, session/wave talk, or staged-file
names/stems. The "(sweep: N verses)" convention is the one sanctioned citation shorthand.
Cross-row references are verse-anchored; self-reference ("this unit") is exempt. Curly double
quotes are for WEB text ONLY, with an inline web: ref in the SAME field; pointed Hebrew is
spliced programmatically from verse_map_oshb.json with its oshb: ref and tier named — never
hand-typed, never copied through the draft (E-01 nfd degradation is HARD at the writer gate).
Every universal claim (only/never/first/last/sole/densest/unique/nowhere/no-other …) carries an
adjacent DIGIT-BEARING sweep citation naming the swept OBJECT and UNIT; exclusivity claims are
NEVER tier-dampened (E-16). Tier-label every recurrence claim; "verbatim/byte-identical" only
per collate truth with the tier named. Form-class labels (jussive, participle, gender) are
byte-checkable claims — same discipline as digits; the staged extract has NO morphology layer.
Gloss extent = splice extent (E-08). Read back every splice in its sentence (E-04). Semantic-
class count discipline: name the swept object FIRST (spelling vs term vs formula vs
construction vs speech-role vs frame-owner vs name form), then count; blended sweeps forbidden.
Cross-seam cohesion: a byte-true device straddling the row's own seam argues continuity against
the row unless disclosed. observed_substrate_signals uses the dotted signal-key taxonomy;
parashah.* keys BARRED from oss (disclosure in prose only); staged-file names/stems barred in
every field. Mandated recurring sentences ship with variation orders (4+ formulations).

## §9 Writer part plan (tiling 1,364 EXACTLY, 20 parts, tier-1-seam-aligned; SP/Jer/writer_parts.json)

The ruled candidate 20-part plan with the two mandated straddle resolutions applied and
byte-verified: the P01|P02 boundary moves INSIDE ch 4 to 4:5 (the haggidu-vehashmi'u
discourse-frame imperative opening the war-alarm cycle — keeps the 3:1-4:4 shuv cluster whole
in p01), and the P15|P16 boundary moves INSIDE ch 43 to 43:8 (the vayehi word-event onset at
Tahpanhes — keeps the 42:1-43:7 consultation arc whole in p15). Multi-frame parts contain their
internal frame seam at a byte-anchored hadavar header (11:1, 18:1, 21:1) — rows never straddle
it; launch messages name both frames.

| part | span (WEB) | vv | frame(s) | boundary warrant at onset |
|---|---|---|---|---|
| p01 | Jer.1.1-Jer.4.4 | 85 | F1+M1 | book start; superscription 1:1-3 + call 1:4 |
| p02 | Jer.4.5-Jer.6.30 | 88 | M1 | discourse imperative 4:5 (declare/blow the trumpet) |
| p03 | Jer.7.1-Jer.9.26 | 82 | M2 | hadavar header 7:1 — THE ZONE PART (all of WEB ch 9) |
| p04 | Jer.10.1-Jer.12.17 | 65 | M2+M3 | hear-the-word imperative 10:1; island 10:11; frame seam at 11:1 |
| p05 | Jer.13.1-Jer.15.21 | 70 | M3 | koh-amar symbolic-act command 13:1 (loincloth) |
| p06 | Jer.16.1-Jer.18.23 | 71 | M3+M4 | word-event 16:1; frame seam at 18:1 (potter) |
| p07 | Jer.19.1-Jer.22.30 | 77 | M4+M5 | koh-amar symbolic-act command 19:1 (flask); frame seam at 21:1 |
| p08 | Jer.23.1-Jer.24.10 | 50 | M5 | hoy woe-onset 23:1 (shepherds); figs vision 24 |
| p09 | Jer.25.1-Jer.26.24 | 62 | M6 | davar (AL-variant) + date header 25:1; trial narrative 26 |
| p10 | Jer.27.1-Jer.29.32 | 71 | M6 | bereshit-mamlekhet header 27:1 (yoke; the held crux); letter 29 |
| p11 | Jer.30.1-Jer.31.40 | 64 | M7 | hadavar header 30:1 (write the words); consolation poetry |
| p12 | Jer.32.1-Jer.33.26 | 70 | M7 | hadavar + date header 32:1 (the field); consolation prose |
| p13 | Jer.34.1-Jer.36.32 | 73 | N8 | hadavar header 34:1; Rechabites 35; scroll 36 |
| p14 | Jer.37.1-Jer.39.18 | 67 | N8 | reign-change scene seam 37:1 (Zedekiah for Coniah); siege arc |
| p15 | Jer.40.1-Jer.43.7 | 63 | N9 | hadavar header 40:1 (after Ramah); Gedaliah-Johanan chain whole |
| p16 | Jer.43.8-Jer.45.5 | 41 | N9 | vayehi word-event 43:8 (Tahpanhes stones); Egypt sermon 44; Baruch 45 |
| p17 | Jer.46.1-Jer.48.47 | 82 | M10 | asher-hayah nations rubric 46:1; Egypt, Philistines, Moab |
| p18 | Jer.49.1-Jer.50.46 | 85 | M10 | lamed header 49:1 (Ammon); five headers to Babylon onset 50:1 |
| p19 | Jer.51.1-Jer.51.64 | 64 | M10 | koh-amar stanza onset 51:1 INSIDE the Babylon parent (50:1-51:64 — parent continues from p18; part seam is a row seam, never a parent seam); closes at the colophon |
| p20 | Jer.52.1-Jer.52.34 | 34 | N11 | post-colophon appendix onset 52:1 |

Sums verified deterministically against verse_inventory.json: 1,364 exactly; all range ends
exist in the WEB verse map; arithmetic probe in SP/Jer/_phase1_partplan_probe.py (PASS
2026-08-28).

## §10 Strategy self-checks (T467 anchor summary)

- literary_form_decision_matrix: §2a (three word-event shapes + tier-1 seam classes, with the
  koh-amar frame-ownership and neum noun/verb hazards named).
- over_split_risk_check: §6 (neum closure-corroboration-only at 162 vv; symbolic-act one-unit
  rule; frame+speech default larger unit; chapter divisions never cut).
- source_metadata_evidence_only_check: §4 (LXX flagship + 4QJer + 2 Kgs 52-parallel + parashah
  weights + tier-4 classes).
- sidecar_specificity_plan: §7 (named held questions with spans, E-02 cap posture).
- Numbering/language: §3 (one-zone injective rule R1; the 10:11 island symmetry arm).
- Part plan: §9 tiling arithmetic PASS; every part onset carries a byte-anchored tier-1 warrant.
