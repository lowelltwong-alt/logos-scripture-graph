# Revelation Phase 0, lane T1 (rev_p0_toolport_t1_a1#e1): citation_sweep.py + _test_tools_rev.py
- Inputs: 25/25 pinned digests match; mirror copies 13/13 byte-exact. Stage runs used: 3 of 6.
- Adapter (--extra-spec OUT/spec_t1.py, RENAME accepted): residual_count 0; both staged files compile.
- Logic changes (citation_sweep): faces read on their own last-verse tables (sbl: SBL_LAST_VERSE, so sbl:Rev.12.18 is real, web:/rp: 12:18 RED);
  zones = SBL_ONLY|SBL_SPLIT_REMAINDER (12:18, 13:1), WARN when undisclosed, always for sbl:12:18; range ends naming no verse
  are refused, never clamped (ref entries, row spans, prose quote refs); '= web:' / '(WEB n:m)' on sbl:12:18 RED (no WEB verse);
  CROSS re-pointed to the Apocalypse's witnesses (doxology patterns dropped); split_zone_hits read and exposed.
- Claim arm: 14 families armed (17 measured-clean candidates less LETTER_OPENING, SIGN_OPHTHE, WOE_DEPARTED: '...' gap formulae),
  regexes built at run time from the inventory's formulae; each hits exactly its _PAIRS in RP and SBLGNT, 0 WEB; TADE_LEGEI also
  on 'tade legei'. The source's 8 families stand in 0 Revelation verses and are not carried.
- Tests (mirror): _test_tools_rev.py 516 checks, 0 failed. citation_sweep.py defines no self-test flag (ROWS only).
- Synthetic run: 36 rows (1 pass, 31 RED-check rows, 4 WARN-list rows): all as expected = True.
- Crosswalk: confirmed 22/22 top_level, 57/57 constants, 3/3 entry fields, 27/28 families (28th is a descriptive row).
- rev_lib parity: 0 missing names; no staged tool uses SBL_ABSENT or WEB_EMPTY.
- I13 base-spec amendment: 2 exact (old,new,1) edits in report.json base_spec_amendments; mirror check_role_tokens.py
  selftest rc 0 (17 cases, 0 failed); edited copy sha256 ff669433eeef95da077dc413b6ac3a13315521ae84a65b58a2e53784a028f5ab.
- Not done / for review: I06 (role-token polarity for sbl:12:18) left to the strategy, as briefed; the DEVICE_WORD vocabulary
  drops 'son of man' (not an inventory term); Greek selectors for Abaddon/Harmagedon are folded prefixes (source precedent).
- E-19: I ran no listing and no glob, and tested no path for existence; every path came from the brief or was created in OUT.
