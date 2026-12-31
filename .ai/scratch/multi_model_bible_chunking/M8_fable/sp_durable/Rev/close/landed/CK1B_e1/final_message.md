# CK1B (Fable boss) on the Revelation close kit: ACCEPT_WITH_CORRECTIONS
Attempt rev_close_kit_boss_ck1b_a1, claude-fable-5-2. Brief digest MATCH; 119 pins, 0 mismatches. ruling.json sha256 ec351f869c37f124b0de5c1e6fa3122c917d6c92ea66255415208ea846f8f4e5.
Findings of the two check lanes: 21. UPHELD 18 (two of them in part), DISMISSED 3 (CK1C1-F8, CK1C2-F8, CK1C2-F9). Boss findings: 4, all upheld.
Corrections: 34 exact find/replace, in order, over 10 files; corrected files and their LF digests are in OUT\corrected and ruling.json.
Step 4, in my mirror (OUT\mirror\final\M8_fable\sp_durable; baseline OUT\mirror_base\M8_fable\sp_durable):
- corrections applied in order: PASS. Each find occurs once; a replay from CK1's bytes gives the expected digest for all 10 files.
- one spec edit: the four pairs on the installed spec (bbc4dff8) give 70de628e09ab...; set_spec_text.py ran clean.
- changed generators twice: PASS, byte-identical (parameters, landed manifest, support sample, merged parameters, close evidence, six briefs).
- four dry briefs: PASS. D1 and D2 on claude-opus-5-5, D3 and D5 on claude-fable-5-2; pin check MATCH and launch-message check MATCH for each.
- closer dry run: PASS. Uncorrected 68 gates, 27 unmet; corrected 69 gates, 27 unmet; no gate met before is unmet now; the lane-map gate is new and MET (A claude-fable-5-2, B claude-opus-5-5).
- decided items: frame 47, sample 10, 4 L1-only rows listed (W4-010, W5-006, W5-007, W8-012); item 25 keeps 84 rows; E7 duty carried (open duties none); NQ-9 and NQ-10 added, 63 pins.
- gap closed (checked by neither lane): the merged path with stand-in files. MERGED_A and MERGED_B briefs MATCH/MATCH on their own models; recorder rows hold both keys; land_merged_lanes.py written 14; without the two keys it stops with KeyError (CK1C1-F1 proved).
Changed since my first draft: K19 moved to lane_models.D5.role_text, because task_D5.md has no GROUND token and ground.D5 reaches no brief (measured).
For the coordinator: install the WEB-quote byte fix before any lane or generator that pins the final rows (plan step 4); item10_authority still cites OW-25; see unresolved_uncertainty (12 items).
Mirror limit: the v4 transcription gate is unmet in the mirror (older carrier generators absent); confirm it MET on SP.
Not checked: the non-dry builder path, the end packet tool, the closer's gate test, a line-by-line port diff (REPORTED by both lanes).
I ran no listing and no glob outside my mirror, wrote only in OUT, ran no git, wrote no receipt and touched no registry or SP file.
