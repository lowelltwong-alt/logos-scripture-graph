# Rom Phase 0 lane T1 (rom_p0_toolport_t1_a1#e1, claude-opus-5-5, grader_fallback OW-25)
- Inputs: 24/24 pinned digests match; 12/12 mirror copies byte-exact. No listing, no glob; no git; nothing written outside OUT.
- Adapter: --stage with --extra-spec OUT/spec_t1.py (4 stages): residual_count 0, both files compile. RENAME supported.
- citation_sweep logic: (1) imports WEB_EMPTY, not PA_ALTERNATE; (2) zones = SBL_ABSENT | WEB_EMPTY (14:24-26 WARN when undisclosed on web:/rp:; sbl: there RED; 16:25-27 out of range on every face);
  (3) CROSS re-pointed (Romans papyri, Pauline uncials, Marcion/Origen/Rufinus, TR, doxology placements, 14/15-chapter forms; PA patterns dropped);
  (4) DOUBLE_AMEN arm removed (0/0 in Romans); 8 measured-clean families armed on closed Greek formulas via an accent fold (3 also transliterated), never on English words;
  (5) SBL-only sets exposed, never widen an arm (only DIATRIBE_QUESTION 9:19, unarmed). Tier rule unchanged (byte required; nfc listed; sign-free sbl listed).
- Test: ported every section; section 1 exhaustive over 433/433/430; section 7 asserts the inventory exactly at run time; 423 checks, 0 failed (exit 0).
- Synthetic rows (OUT/synthetic_rows.jsonl): 10/10 expected verdicts met.
- Broken copy (4 breaks): 12 checks failed, each break caught (device pair, tier, Marcion, sbl:14:24 refusal).
- rom_lib parity: every name used exists. Predecessor figures: no 'neither' figure is emitted.
- Deferred to the marks lane: check_marks and normalizer sections (2, 4, 5, 6, 8, 9, 9b, 10b, 10c parts).
- For Fable (OW-28): the 8-family arm choice (NYNI_DE/TRAVEL fail only the English criterion); the 14:24-26 zone WARN; CROSS scope (TR, Gospel-only names kept, single-letter sigla D/F/G not covered); NFD copies meet no device trigger.
- Not done: per-section check counts (the test prints totals only); no Fable call; no install.
