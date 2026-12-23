Heb Phase 0 lane T1 (heb_p0_toolport_t1_a1#e1), claude-opus-5-5, grader_fallback (OW-25). Wrote only in OUT; no git, receipt, registry or --install.
Adapter: 4 of 6 stage runs; final residual_count 0, both staged files compile; spec_t1.py sha256 eb96d6562e366ef9f4dd16eb26c7f352ddd4b88ae48cc87b1658f0c85cce8058.
Logic change 1, CROSS: adds the letter's papyri, Coislinianus, 8 GA numbers, and the Hebrew Bible/MT/BHS/WLC. Drops Romans' placement and short-form patterns.
Logic change 2: ALLOCATION_SEAMS (1:1|1:2, 3:9|3:10, 12:22|12:23) read from the inventory at run time, never typed.
Logic change 3, device arms: 7 armed (ECHONTES_OUN, APPEAL, TRAVEL, GREETING, GRACE/PEACE_BENEDICTION, DOXOLOGY); ME_GENOITO and 4 other Romans arms removed.
  PISTEI is unarmed (bare word also at 4:2); NYNI_DE and 6 others are constants only; DEVICE_NO_ONSET is empty.
Logic change 4, judge(): a quote bound to 13:26 or 14:1 now says the ref names no verse. A RED quote at a seam verse names the verse holding its words.
Logic change 5, zones: the predicates are heb_lib set membership (empty), False at all 909 verses, so the zone WARN lists nothing.
Test: every section ported with L: lineage; section 1 re-asserted for 303x3; section 7 checked against the inventory; checks record their section.
Test change: fixtures are now read from the pinned inventory, not the tool under test. The first broken-copy run crashed on them.
Mirror test (TMP/TEMP/TMPDIR in OUT): exit 0, 458 checks, 0 failed (first run identical: 458/0).
Broken copy (4 breaks): exit 1, 13 of 458 checks fail; each break is caught by at least one check.
Synthetic run on OUT\synthetic\rows.jsonl: 15 rows, all expectations met=True; exit 1 (RED rows by design), 0 zone warns.
heb_lib parity: no missing name. Figures: {'heb_measured': 449, 'lineage': 293, 'neither': 13}; the only 'neither' in citation_sweep is the 10 added CROSS manuscript numbers (REPORTED, pattern only).
For Fable: equal dual cites stay GREEN; the PISTEI/NYNI_DE arming; the CROSS additions (REPORTED tier); the seam-hint wording; refusing MT and Hebrew Bible in refs.
Limits: verification runs used 5 of 5, including the crashed broken-copy run (cause INFERRED as DA[1] IndexError; stderr not saved).
Not done: the 4 adapter stage runs did not set TMP/TEMP/TMPDIR to OUT\tmp (the test, broken-copy and synthetic runs did).
E-19: I ran no listing and no glob. One earlier Grep used a mistyped path to a file the brief names; it failed and was retried at the exact path.
Details: OUT\report.json (keys per the brief); next cursor: none, the lane is complete pending orchestrator review.
