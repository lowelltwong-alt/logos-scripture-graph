# Repeated wording: runs of seven words that stand in ten rows or more

The hard check ngram7.py fails a book in which ten or more rows share one run of seven authored words. It drops Greek, WEB quotations, references such as rp:Rev.1.1, device names from the inventory, the licence strings and the two attribution lines. It does not drop the names of the project's files, so 'per Rev_rp.txt and Rev_sbl.txt' counts as authored prose.

On the draft book 43 runs reach ten rows. If these eight file names are treated as a break in the prose, as a reference already is, 10 runs remain:

`pmarks_Rev.json`, `rev_device_inventory.json`, `Rev_rp.txt`, `book_strategy_Rev.md`, `Rev_sbl.txt`, `Rev_web_clean.txt`, `strategy_plan_Rev.json`, `rev_web_departures.v1.json`

## The runs that remain, with every sentence that holds them

Decide two things. (1) May a file name be a break in the prose for this check, on the ground that it is a reference and not wording? Say what the check would then no longer catch. (2) For each run below: is it a bare record that the rules ask for in one form (say which rule), or wording a writer repeated? For a run to pass, fewer than ten rows may hold it: give the rewrites (exact old and new text) for as many rows as that takes, varied by what each row really says and not by swapping synonyms, or say why the check should allow the form.

### G01. "extracted rp and sblgnt wording differs at" (16 rows)

- 21:9-21:14 W10-001, `device_notes`: SBLGNT sign verses in this span (pmarks_Rev.json): 21:9, 21:10, 21:12, 21:13, 21:14 (EXTRACTED). / RP and SBLGNT wording differs at 21:9, 21:10, 21:12, 21:13 and 21:14 in this span, per pmarks_Rev.json rp_sbl_differences (EXTRACTED).
- 21:15-21:21 W10-002, `device_notes`: SBLGNT sign verses in this span (pmarks_Rev.json): 21:16, 21:18, 21:19 (EXTRACTED). / RP and SBLGNT wording differs at 21:16, 21:17, 21:18, 21:19, 21:20 and 21:21 in this span, per pmarks_Rev.json rp_sbl_differences (EXTRACTED).
- 21:22-21:27 W10-003, `device_notes`: SBLGNT sign verses in this span (pmarks_Rev.json): 21:24, 21:27 (EXTRACTED). / RP and SBLGNT wording differs at 21:24 and 21:27 in this span, per pmarks_Rev.json rp_sbl_differences (EXTRACTED).
- 22:1-22:5 W10-004, `device_notes`: SBLGNT sign verses in this span (pmarks_Rev.json): 22:1, 22:2, 22:5 (EXTRACTED). / RP and SBLGNT wording differs at 22:1, 22:2 and 22:5 in this span, per pmarks_Rev.json rp_sbl_differences (EXTRACTED).
- 22:6-22:7 W10-005, `device_notes`: SBLGNT sign verses in this span (pmarks_Rev.json): 22:6 (EXTRACTED). / RP and SBLGNT wording differs at 22:6 in this span, per pmarks_Rev.json rp_sbl_differences (EXTRACTED).
- 22:8-22:9 W10-006, `device_notes`: Signal: Καὶ λέγει μοι, Ὅρα μή (rp:Rev.22.9), spoken to the seer by τοῦ ἀγγέλου (rp:Rev.22.8) before whom he fell, sliced from Rev_rp.txt (EXTRACTED). pmarks_Rev.json records no SBL sign at 22:8 or 22:9 (EXTRACTED). / RP and SBLGNT wording differs at 22:8 in this span, per pmarks_Rev.json rp_sbl_differences (EXTRACTED).
- 22:10-22:15 W10-007, `device_notes`: SBLGNT sign verses in this span (pmarks_Rev.json): 22:11, 22:12, 22:13, 22:14 (EXTRACTED). / RP and SBLGNT wording differs at 22:12 and 22:14 in this span, per pmarks_Rev.json rp_sbl_differences (EXTRACTED).
- 22:18-22:20 W10-009, `device_notes`: SBLGNT sign verses in this span (pmarks_Rev.json): 22:18, 22:19, 22:20 (EXTRACTED). / RP and SBLGNT wording differs at 22:18, 22:19 and 22:20 in this span, per pmarks_Rev.json rp_sbl_differences (EXTRACTED).
- 19:11-19:16 W9-001, `device_notes`: SBLGNT sign verses in this span, from pmarks_Rev.json sbl_variant_sites: 19:11, 19:12, 19:13, 19:14, 19:15 (EXTRACTED). / RP and SBLGNT wording differs at 19:11, 19:12, 19:13, 19:14 and 19:15, from pmarks_Rev.json rp_sbl_differences (EXTRACTED).
- 19:17-19:21 W9-002, `device_notes`: SBLGNT sign verses in this span, from pmarks_Rev.json sbl_variant_sites: 19:17, 19:18, 19:19, 19:20 (EXTRACTED). / RP and SBLGNT wording differs at 19:17, 19:18, 19:19 and 19:20, from pmarks_Rev.json rp_sbl_differences (EXTRACTED).
- 20:1-20:3 W9-003, `device_notes`: SBLGNT sign verses in this span, from pmarks_Rev.json sbl_variant_sites: 20:2, 20:3 (EXTRACTED). / RP and SBLGNT wording differs at 20:2 and 20:3, from pmarks_Rev.json rp_sbl_differences (EXTRACTED).
- 20:4-20:6 W9-004, `device_notes`: SBLGNT sign verses in this span, from pmarks_Rev.json sbl_variant_sites: 20:4, 20:5, 20:6 (EXTRACTED). / RP and SBLGNT wording differs at 20:4 and 20:5, from pmarks_Rev.json rp_sbl_differences (EXTRACTED).
- 20:7-20:10 W9-005, `device_notes`: SBLGNT sign verses in this span, from pmarks_Rev.json sbl_variant_sites: 20:8, 20:9 (EXTRACTED). / RP and SBLGNT wording differs at 20:8 and 20:9, from pmarks_Rev.json rp_sbl_differences (EXTRACTED).
- 20:11-20:15 W9-006, `device_notes`: SBLGNT sign verses in this span, from pmarks_Rev.json sbl_variant_sites: 20:11, 20:14, 20:15 (EXTRACTED). / RP and SBLGNT wording differs at 20:11, 20:12 and 20:15, from pmarks_Rev.json rp_sbl_differences (EXTRACTED).
- 21:1-21:4 W9-007, `device_notes`: SBLGNT sign verses in this span, from pmarks_Rev.json sbl_variant_sites: 21:3, 21:4 (EXTRACTED). / RP and SBLGNT wording differs at 21:1, 21:3 and 21:4, from pmarks_Rev.json rp_sbl_differences (EXTRACTED).
- 21:5-21:8 W9-008, `device_notes`: SBLGNT sign verses in this span, from pmarks_Rev.json sbl_variant_sites: 21:5, 21:6, 21:8 (EXTRACTED). / RP and SBLGNT wording differs at 21:5, 21:6 and 21:8, from pmarks_Rev.json rp_sbl_differences (EXTRACTED).

### G02. "pilcrow at the verse after this row" (15 rows)

- 1:1-1:3 W1-001, `boundary_rationale`: RP pilcrow at 1:4, the verse after this row's end, per pmarks_Rev.json (EXTRACTED), and it agrees with the seam without deciding it (INFERRED).
- 1:7-1:7 W1-003, `device_notes`: RP pilcrow at 1:8, the verse after this row, in pmarks_Rev.json (EXTRACTED).
- 1:8-1:8 W1-004, `device_notes`: RP pilcrow at 1:9, the verse after this row, by pmarks_Rev.json (EXTRACTED).
- 2:18-2:23 W2-004, `device_notes`: No RP pilcrow at 2:24, the verse after this row, per pmarks_Rev.json (EXTRACTED).
- 2:24-2:29 W2-005, `device_notes`: No verse-start pilcrow at 3:1, the verse after this row, per pmarks_Rev.json (EXTRACTED).
- 3:14-3:22 W2-008, `device_notes`: No RP pilcrow at 4:1, the verse after this row, per pmarks_Rev.json (EXTRACTED).
- 6:1-6:2 W4-001, `device_notes`: RP pilcrow at 6:3, the verse after this row, as pmarks_Rev.json records (EXTRACTED).
- 6:3-6:4 W4-002, `device_notes`: RP pilcrow at 6:5, the verse after this row, as pmarks_Rev.json records (EXTRACTED).
- 6:7-6:8 W4-004, `device_notes`: RP pilcrow at 6:9, the verse after this row, as pmarks_Rev.json records (EXTRACTED).
- 6:9-6:11 W4-005, `device_notes`: RP pilcrow at 6:12, the verse after this row, as pmarks_Rev.json records (EXTRACTED).
- 7:1-7:8 W4-007, `device_notes`: RP pilcrow at 7:9, the verse after this row, as pmarks_Rev.json records (EXTRACTED).
- 7:9-7:12 W4-008, `device_notes`: RP pilcrow at 7:13, the verse after this row, as pmarks_Rev.json records (EXTRACTED).
- 8:2-8:5 W4-011, `device_notes`: RP pilcrow at 8:6, the verse after this row, as pmarks_Rev.json records (EXTRACTED).
- 8:6-8:6 W5-001, `device_notes`: That pilcrow at 8:6 informs the onset drawn here and decides nothing by itself (INFERRED). pmarks_Rev.json gives RP a pilcrow at 8:7, the verse after this row (EXTRACTED).
- 18:17-18:20 W8-008, `boundary_rationale`: RP pilcrow at 18:21, the verse after this row, per pmarks_Rev.json (EXTRACTED).

### G03. "extracted rp pilcrow at the verse after" (15 rows)

- 1:1-1:3 W1-001, `device_notes`: RP and SBLGNT print the same skeleton across 1:1-1:3, and pmarks_Rev.json lists 0 of these 3 verses among its witness differences (EXTRACTED). / RP pilcrow at 1:4, the verse after this row's end, per pmarks_Rev.json (EXTRACTED).
- 1:7-1:7 W1-003, `device_notes`: No RP pilcrow at 1:7 in pmarks_Rev.json (EXTRACTED). / RP pilcrow at 1:8, the verse after this row, in pmarks_Rev.json (EXTRACTED).
- 1:8-1:8 W1-004, `device_notes`: RP pilcrow at 1:8 by pmarks_Rev.json (EXTRACTED). / RP pilcrow at 1:9, the verse after this row, by pmarks_Rev.json (EXTRACTED).
- 6:1-6:2 W4-001, `device_notes`: At 6:2 SBLGNT prints καὶ ⸂εἶδον, καὶ⸃ ἰδοὺ ἵππος λευκός (sbl:Rev.6.2) where RP reads Καὶ ἰδού, ἵππος λευκός (rp:Rev.6.2), so the VISION form there is SBLGNT's own and no seam rests on it, per rev_device_inventory.json (EXTRACTED). / RP pilcrow at 6:3, the verse after this row, as pmarks_Rev.json records (EXTRACTED).
- 6:3-6:4 W4-002, `device_notes`: RP pilcrow at 6:3, at the head of this row, in pmarks_Rev.json (EXTRACTED). / RP pilcrow at 6:5, the verse after this row, as pmarks_Rev.json records (EXTRACTED).
- 6:5-6:6 W4-003, `device_notes`: RP pilcrow at 6:5, at the head of this row, in pmarks_Rev.json (EXTRACTED). / RP pilcrow at 6:7, the verse after the span, in pmarks_Rev.json (EXTRACTED).
- 6:7-6:8 W4-004, `device_notes`: RP pilcrow at 6:7, at the head of this row, in pmarks_Rev.json (EXTRACTED). / RP pilcrow at 6:9, the verse after this row, as pmarks_Rev.json records (EXTRACTED).
- 6:9-6:11 W4-005, `device_notes`: RP pilcrow at 6:9, at the head of this row, in pmarks_Rev.json (EXTRACTED). / RP pilcrow at 6:12, the verse after this row, as pmarks_Rev.json records (EXTRACTED).
- 7:9-7:12 W4-008, `device_notes`: RP pilcrow at 7:9, at the head of this row, in pmarks_Rev.json (EXTRACTED). / RP pilcrow at 7:13, the verse after this row, as pmarks_Rev.json records (EXTRACTED).
- 8:2-8:5 W4-011, `device_notes`: RP pilcrow at 8:3, inside this row, in pmarks_Rev.json (EXTRACTED). / RP pilcrow at 8:6, the verse after this row, as pmarks_Rev.json records (EXTRACTED).
- 19:11-19:16 W9-001, `device_notes`: RP pilcrow at 19:11, recorded in pmarks_Rev.json rp_paragraph_starts (EXTRACTED). / RP pilcrow at 19:17, the verse after the row, recorded in pmarks_Rev.json rp_paragraph_starts (EXTRACTED).
- 20:1-20:3 W9-003, `device_notes`: At 20:3 SBLGNT reads ⸀μετὰ ταῦτα δεῖ ⸂λυθῆναι αὐτὸν⸃ μικρὸν χρόνον (sbl:Rev.20.3) where RP reads καὶ μετὰ ταῦτα δεῖ αὐτὸν λυθῆναι μικρὸν χρόνον (rp:Rev.20.3), sliced from Rev_sbl.txt and Rev_rp.txt (EXTRACTED). no RP pilcrow at 20:1, recorded in pmarks_Rev.json, and nothing is concluded from that absence (EXTRACTED). / RP pilcrow at 20:4, the verse after the row, recorded in pmarks_Rev.json rp_paragraph_starts (EXTRACTED).
- 20:4-20:6 W9-004, `device_notes`: RP pilcrow at 20:4, recorded in pmarks_Rev.json rp_paragraph_starts (EXTRACTED). / RP pilcrow at 20:7, the verse after the row, recorded in pmarks_Rev.json rp_paragraph_starts (EXTRACTED).
- 20:7-20:10 W9-005, `device_notes`: RP pilcrow at 20:7, recorded in pmarks_Rev.json rp_paragraph_starts (EXTRACTED). / RP pilcrow at 20:11, the verse after the row, recorded in pmarks_Rev.json rp_paragraph_starts (EXTRACTED).
- 21:5-21:8 W9-008, `device_notes`: At 21:6 SBLGNT reads καὶ εἶπέν μοι· ⸂Γέγοναν (sbl:Rev.21.6) and ἐγὼ⸃ τὸ Ἄλφα καὶ τὸ Ὦ (sbl:Rev.21.6) where RP reads Καὶ εἶπέν μοι, Γέγονα τὸ Ἄλφα καὶ τὸ Ὦ (rp:Rev.21.6), sliced from Rev_sbl.txt and Rev_rp.txt (EXTRACTED). no RP pilcrow at 21:5, recorded in pmarks_Rev.json (EXTRACTED). / RP pilcrow at 21:9, the verse after the row, recorded in pmarks_Rev.json rp_paragraph_starts (EXTRACTED).

### G04. "at sblgnt sign verses in this span" (15 rows)

- 1:9-1:11 W1-005, `observed_substrate_signals and device_notes`: SBLGNT signs at 1:9, 1:10 / SBLGNT sign verses in this span: 1:9, 1:10, according to pmarks_Rev.json (EXTRACTED).
- 1:12-1:16 W1-006, `observed_substrate_signals and device_notes`: SBLGNT signs at 1:12, 1:13, 1:15, 1:16 / SBLGNT sign verses in this span: 1:12, 1:13, 1:15, 1:16, on the record of pmarks_Rev.json (EXTRACTED).
- 1:17-1:20 W1-007, `observed_substrate_signals and device_notes`: SBLGNT signs at 1:18, 1:19, 1:20 / SBLGNT sign verses in this span: 1:18, 1:19, 1:20, following pmarks_Rev.json (EXTRACTED).
- 21:9-21:14 W10-001, `observed_substrate_signals and device_notes`: SBLGNT signs at 21:9, 21:10, 21:12, 21:13, 21:14 / SBLGNT sign verses in this span (pmarks_Rev.json): 21:9, 21:10, 21:12, 21:13, 21:14 (EXTRACTED).
- 21:15-21:21 W10-002, `observed_substrate_signals and device_notes`: SBLGNT signs at 21:16, 21:18, 21:19 / SBLGNT sign verses in this span (pmarks_Rev.json): 21:16, 21:18, 21:19 (EXTRACTED).
- 21:22-21:27 W10-003, `observed_substrate_signals and device_notes`: SBLGNT signs at 21:24, 21:27 / SBLGNT sign verses in this span (pmarks_Rev.json): 21:24, 21:27 (EXTRACTED).
- 22:1-22:5 W10-004, `observed_substrate_signals and device_notes`: SBLGNT signs at 22:1, 22:2, 22:5 / SBLGNT sign verses in this span (pmarks_Rev.json): 22:1, 22:2, 22:5 (EXTRACTED).
- 22:21-22:21 W10-010, `observed_substrate_signals and device_notes`: SBLGNT sign at 22:21 / SBLGNT sign verses in this span (pmarks_Rev.json): 22:21 (EXTRACTED).
- 19:11-19:16 W9-001, `observed_substrate_signals and device_notes`: RP pilcrow at 19:17 / SBLGNT sign verses in this span, from pmarks_Rev.json sbl_variant_sites: 19:11, 19:12, 19:13, 19:14, 19:15 (EXTRACTED).
- 19:17-19:21 W9-002, `observed_substrate_signals and device_notes`: RP pilcrow at 19:19 / SBLGNT sign verses in this span, from pmarks_Rev.json sbl_variant_sites: 19:17, 19:18, 19:19, 19:20 (EXTRACTED).
- 20:1-20:3 W9-003, `observed_substrate_signals and device_notes`: RP pilcrow at 20:4 / SBLGNT sign verses in this span, from pmarks_Rev.json sbl_variant_sites: 20:2, 20:3 (EXTRACTED).
- 20:4-20:6 W9-004, `observed_substrate_signals and device_notes`: RP pilcrow at 20:7 / SBLGNT sign verses in this span, from pmarks_Rev.json sbl_variant_sites: 20:4, 20:5, 20:6 (EXTRACTED).
- 20:7-20:10 W9-005, `observed_substrate_signals and device_notes`: RP pilcrow at 20:11 / SBLGNT sign verses in this span, from pmarks_Rev.json sbl_variant_sites: 20:8, 20:9 (EXTRACTED).
- 20:11-20:15 W9-006, `observed_substrate_signals and device_notes`: RP pilcrow at 20:11 / SBLGNT sign verses in this span, from pmarks_Rev.json sbl_variant_sites: 20:11, 20:14, 20:15 (EXTRACTED).
- 21:1-21:4 W9-007, `observed_substrate_signals and device_notes`: no RP pilcrow at 21:5 / SBLGNT sign verses in this span, from pmarks_Rev.json sbl_variant_sites: 21:3, 21:4 (EXTRACTED).

### G05. "rp and sblgnt wording differs at and" (14 rows)

- 21:9-21:14 W10-001, `device_notes`: RP and SBLGNT wording differs at 21:9, 21:10, 21:12, 21:13 and 21:14 in this span, per pmarks_Rev.json rp_sbl_differences (EXTRACTED).
- 21:15-21:21 W10-002, `device_notes`: RP and SBLGNT wording differs at 21:16, 21:17, 21:18, 21:19, 21:20 and 21:21 in this span, per pmarks_Rev.json rp_sbl_differences (EXTRACTED).
- 21:22-21:27 W10-003, `device_notes`: RP and SBLGNT wording differs at 21:24 and 21:27 in this span, per pmarks_Rev.json rp_sbl_differences (EXTRACTED).
- 22:1-22:5 W10-004, `device_notes`: RP and SBLGNT wording differs at 22:1, 22:2 and 22:5 in this span, per pmarks_Rev.json rp_sbl_differences (EXTRACTED).
- 22:10-22:15 W10-007, `device_notes`: RP and SBLGNT wording differs at 22:12 and 22:14 in this span, per pmarks_Rev.json rp_sbl_differences (EXTRACTED).
- 22:18-22:20 W10-009, `device_notes`: RP and SBLGNT wording differs at 22:18, 22:19 and 22:20 in this span, per pmarks_Rev.json rp_sbl_differences (EXTRACTED).
- 19:11-19:16 W9-001, `device_notes`: RP and SBLGNT wording differs at 19:11, 19:12, 19:13, 19:14 and 19:15, from pmarks_Rev.json rp_sbl_differences (EXTRACTED).
- 19:17-19:21 W9-002, `device_notes`: RP and SBLGNT wording differs at 19:17, 19:18, 19:19 and 19:20, from pmarks_Rev.json rp_sbl_differences (EXTRACTED).
- 20:1-20:3 W9-003, `device_notes`: RP and SBLGNT wording differs at 20:2 and 20:3, from pmarks_Rev.json rp_sbl_differences (EXTRACTED).
- 20:4-20:6 W9-004, `device_notes`: RP and SBLGNT wording differs at 20:4 and 20:5, from pmarks_Rev.json rp_sbl_differences (EXTRACTED).
- 20:7-20:10 W9-005, `device_notes`: RP and SBLGNT wording differs at 20:8 and 20:9, from pmarks_Rev.json rp_sbl_differences (EXTRACTED).
- 20:11-20:15 W9-006, `device_notes`: RP and SBLGNT wording differs at 20:11, 20:12 and 20:15, from pmarks_Rev.json rp_sbl_differences (EXTRACTED).
- 21:1-21:4 W9-007, `device_notes`: RP and SBLGNT wording differs at 21:1, 21:3 and 21:4, from pmarks_Rev.json rp_sbl_differences (EXTRACTED).
- 21:5-21:8 W9-008, `device_notes`: RP and SBLGNT wording differs at 21:5, 21:6 and 21:8, from pmarks_Rev.json rp_sbl_differences (EXTRACTED).

### G06. "rp pilcrow at the verse after this" (13 rows)

- 1:1-1:3 W1-001, `boundary_rationale`: RP pilcrow at 1:4, the verse after this row's end, per pmarks_Rev.json (EXTRACTED), and it agrees with the seam without deciding it (INFERRED).
- 1:7-1:7 W1-003, `device_notes`: RP pilcrow at 1:8, the verse after this row, in pmarks_Rev.json (EXTRACTED).
- 1:8-1:8 W1-004, `device_notes`: RP pilcrow at 1:9, the verse after this row, by pmarks_Rev.json (EXTRACTED).
- 2:18-2:23 W2-004, `device_notes`: No RP pilcrow at 2:24, the verse after this row, per pmarks_Rev.json (EXTRACTED).
- 3:14-3:22 W2-008, `device_notes`: No RP pilcrow at 4:1, the verse after this row, per pmarks_Rev.json (EXTRACTED).
- 6:1-6:2 W4-001, `device_notes`: RP pilcrow at 6:3, the verse after this row, as pmarks_Rev.json records (EXTRACTED).
- 6:3-6:4 W4-002, `device_notes`: RP pilcrow at 6:5, the verse after this row, as pmarks_Rev.json records (EXTRACTED).
- 6:7-6:8 W4-004, `device_notes`: RP pilcrow at 6:9, the verse after this row, as pmarks_Rev.json records (EXTRACTED).
- 6:9-6:11 W4-005, `device_notes`: RP pilcrow at 6:12, the verse after this row, as pmarks_Rev.json records (EXTRACTED).
- 7:1-7:8 W4-007, `device_notes`: RP pilcrow at 7:9, the verse after this row, as pmarks_Rev.json records (EXTRACTED).
- 7:9-7:12 W4-008, `device_notes`: RP pilcrow at 7:13, the verse after this row, as pmarks_Rev.json records (EXTRACTED).
- 8:2-8:5 W4-011, `device_notes`: RP pilcrow at 8:6, the verse after this row, as pmarks_Rev.json records (EXTRACTED).
- 18:17-18:20 W8-008, `boundary_rationale`: RP pilcrow at 18:21, the verse after this row, per pmarks_Rev.json (EXTRACTED).

### G07. "rp pilcrow at the verse after the" (12 rows)

- 4:1-4:11 W3-001, `device_notes`: No RP pilcrow at 5:1, the verse after the row's end (EXTRACTED) per pmarks_Rev.json.
- 5:1-5:10 W3-002, `device_notes`: No RP pilcrow at 5:11, the verse after the row's end (EXTRACTED) per pmarks_Rev.json.
- 5:11-5:14 W3-003, `device_notes`: No RP pilcrow at 6:1, the verse after the row's end (EXTRACTED) per pmarks_Rev.json.
- 6:5-6:6 W4-003, `device_notes`: RP pilcrow at 6:7, the verse after the span, in pmarks_Rev.json (EXTRACTED).
- 19:11-19:16 W9-001, `device_notes`: RP pilcrow at 19:17, the verse after the row, recorded in pmarks_Rev.json rp_paragraph_starts (EXTRACTED).
- 19:17-19:21 W9-002, `device_notes`: RP pilcrow at 19:19, inside the row, recorded in pmarks_Rev.json rp_paragraph_starts (EXTRACTED). no RP pilcrow at 20:1, the verse after the row, recorded in pmarks_Rev.json, and nothing is concluded from that absence (EXTRACTED).
- 20:1-20:3 W9-003, `device_notes`: RP pilcrow at 20:4, the verse after the row, recorded in pmarks_Rev.json rp_paragraph_starts (EXTRACTED).
- 20:4-20:6 W9-004, `device_notes`: RP pilcrow at 20:7, the verse after the row, recorded in pmarks_Rev.json rp_paragraph_starts (EXTRACTED).
- 20:7-20:10 W9-005, `device_notes`: RP pilcrow at 20:11, the verse after the row, recorded in pmarks_Rev.json rp_paragraph_starts (EXTRACTED).
- 20:11-20:15 W9-006, `device_notes`: RP pilcrow at 20:11, recorded in pmarks_Rev.json rp_paragraph_starts (EXTRACTED). no RP pilcrow at 21:1, the verse after the row, recorded in pmarks_Rev.json, and nothing is concluded from that absence (EXTRACTED).
- 21:1-21:4 W9-007, `device_notes`: The readings at 21:3 are among those book_strategy_Rev.md measured and disclosed, with the WEB following RP there (EXTRACTED). no RP pilcrow at 21:1, recorded in pmarks_Rev.json, and nothing is concluded from that absence (EXTRACTED). no RP pilcrow at 21:5, the verse after the row, recorded in pmarks_Rev.json (EXTRACTED).
- 21:5-21:8 W9-008, `device_notes`: RP pilcrow at 21:9, the verse after the row, recorded in pmarks_Rev.json rp_paragraph_starts (EXTRACTED).

### G08. "pilcrow at the verse after the row" (11 rows)

- 4:1-4:11 W3-001, `device_notes`: No RP pilcrow at 5:1, the verse after the row's end (EXTRACTED) per pmarks_Rev.json.
- 5:1-5:10 W3-002, `device_notes`: No RP pilcrow at 5:11, the verse after the row's end (EXTRACTED) per pmarks_Rev.json.
- 5:11-5:14 W3-003, `device_notes`: No RP pilcrow at 6:1, the verse after the row's end (EXTRACTED) per pmarks_Rev.json.
- 19:11-19:16 W9-001, `device_notes`: RP pilcrow at 19:17, the verse after the row, recorded in pmarks_Rev.json rp_paragraph_starts (EXTRACTED).
- 19:17-19:21 W9-002, `device_notes`: RP pilcrow at 19:19, inside the row, recorded in pmarks_Rev.json rp_paragraph_starts (EXTRACTED). no RP pilcrow at 20:1, the verse after the row, recorded in pmarks_Rev.json, and nothing is concluded from that absence (EXTRACTED).
- 20:1-20:3 W9-003, `device_notes`: RP pilcrow at 20:4, the verse after the row, recorded in pmarks_Rev.json rp_paragraph_starts (EXTRACTED).
- 20:4-20:6 W9-004, `device_notes`: RP pilcrow at 20:7, the verse after the row, recorded in pmarks_Rev.json rp_paragraph_starts (EXTRACTED).
- 20:7-20:10 W9-005, `device_notes`: RP pilcrow at 20:11, the verse after the row, recorded in pmarks_Rev.json rp_paragraph_starts (EXTRACTED).
- 20:11-20:15 W9-006, `device_notes`: RP pilcrow at 20:11, recorded in pmarks_Rev.json rp_paragraph_starts (EXTRACTED). no RP pilcrow at 21:1, the verse after the row, recorded in pmarks_Rev.json, and nothing is concluded from that absence (EXTRACTED).
- 21:1-21:4 W9-007, `device_notes`: The readings at 21:3 are among those book_strategy_Rev.md measured and disclosed, with the WEB following RP there (EXTRACTED). no RP pilcrow at 21:1, recorded in pmarks_Rev.json, and nothing is concluded from that absence (EXTRACTED). no RP pilcrow at 21:5, the verse after the row, recorded in pmarks_Rev.json (EXTRACTED).
- 21:5-21:8 W9-008, `device_notes`: RP pilcrow at 21:9, the verse after the row, recorded in pmarks_Rev.json rp_paragraph_starts (EXTRACTED).

### G09. "extracted close far side opens with the" (10 rows)

- 21:22-21:27 W10-003, `boundary_rationale`: Close, near side: 21:27 ends on who may enter, εἰ μὴ οἱ γεγραμμένοι ἐν τῷ βιβλίῳ τῆς ζωῆς τοῦ ἀρνίου (rp:Rev.21.27), sliced from Rev_rp.txt (EXTRACTED). / Close, far side: 22:1 opens with the showing verb of the guide, Καὶ ἔδειξέν μοι (rp:Rev.22.1), whose form stands in 2 RP verses, 21:10 and 22:1, swept over all 404 by w10_measure.py (MEASURED). pmarks_Rev.json shows no RP pilcrow at 22:1 (EXTRACTED).
- 22:6-22:7 W10-005, `boundary_rationale`: Close, near side: 22:7 ends with the BEATITUDE Μακάριος ὁ τηρῶν τοὺς λόγους τῆς προφητείας τοῦ βιβλίου τούτου (rp:Rev.22.7), listed for 22:7 in rev_device_inventory.json (EXTRACTED). / Close, far side: 22:8 opens with the KAGO_IOANNES self-naming Κἀγὼ Ἰωάννης (rp:Rev.22.8), a cal_no_onset verse in strategy_plan_Rev.json (EXTRACTED). pmarks_Rev.json records an RP pilcrow at 22:8 (EXTRACTED).
- 22:10-22:15 W10-007, `boundary_rationale`: Close, near side: 22:15 ends the list of those outside with καὶ πᾶς φιλῶν καὶ ποιῶν ψεῦδος (rp:Rev.22.15), sliced from Rev_rp.txt (EXTRACTED). / Close, far side: 22:16 opens with the first-person self-naming Ἐγὼ Ἰησοῦς (rp:Rev.22.16) and turns to a plural addressee, μαρτυρῆσαι ὑμῖν (rp:Rev.22.16) (INFERRED). pmarks_Rev.json records an RP pilcrow at 22:16 (EXTRACTED).
- 2:8-2:11 W2-002, `boundary_rationale`: Close near side: 2:11 carries Ὁ ἔχων οὖς ἀκουσάτω (rp:Rev.2.11) and Ὁ νικῶν (rp:Rev.2.11), HEARING with VICTOR, per rev_device_inventory.json (EXTRACTED). / Close far side: 2:12 opens with the commission Καὶ τῷ ἀγγέλῳ τῆς ἐν Περγάμῳ ἐκκλησίας γράψον (rp:Rev.2.12), per rev_device_inventory.json (EXTRACTED).
- 2:12-2:17 W2-003, `boundary_rationale`: Close near side: 2:17 carries Ὁ ἔχων οὖς ἀκουσάτω (rp:Rev.2.17) and Τῷ νικῶντι (rp:Rev.2.17), HEARING with VICTOR, per rev_device_inventory.json (EXTRACTED). / Close far side: 2:18 opens with the commission Καὶ τῷ ἀγγέλῳ τῆς ἐν Θυατείροις ἐκκλησίας γράψον (rp:Rev.2.18), per rev_device_inventory.json (EXTRACTED).
- 3:1-3:6 W2-006, `boundary_rationale`: Close near side: 3:6 carries Ὁ ἔχων οὖς ἀκουσάτω (rp:Rev.3.6), the HEARING formula, per rev_device_inventory.json (EXTRACTED). / Close far side: 3:7 opens with the commission Καὶ τῷ ἀγγέλῳ τῆς ἐν Φιλαδελφείᾳ ἐκκλησίας γράψον (rp:Rev.3.7), per rev_device_inventory.json (EXTRACTED).
- 3:7-3:13 W2-007, `boundary_rationale`: Close near side: 3:13 carries Ὁ ἔχων οὖς ἀκουσάτω (rp:Rev.3.13), the HEARING formula, per rev_device_inventory.json (EXTRACTED). / Close far side: 3:14 opens with the commission Καὶ τῷ ἀγγέλῳ τῆς ἐν Λαοδικείᾳ ἐκκλησίας γράψον (rp:Rev.3.14), per rev_device_inventory.json (EXTRACTED).
- 3:14-3:22 W2-008, `boundary_rationale`: The VICTOR promise Ὁ νικῶν (rp:Rev.3.21) stands before it, per rev_device_inventory.json (EXTRACTED). / Close far side: 4:1 opens with Μετὰ ταῦτα εἶδον (rp:Rev.4.1), the VISION_META_TAUTA formula, per rev_device_inventory.json (EXTRACTED).
- 20:1-20:3 W9-003, `boundary_rationale`: Close, near side: 20:3 ends on the text's own time words, ἄχρι τελεσθῇ τὰ χίλια ἔτη (rp:Rev.20.3) and καὶ μετὰ ταῦτα δεῖ αὐτὸν λυθῆναι μικρὸν χρόνον (rp:Rev.20.3), quoted and not paraphrased, sliced from Rev_rp.txt (EXTRACTED). / Close, far side: 20:4 opens with the VISION formula Καὶ εἶδον θρόνους (rp:Rev.20.4) and new participants, καὶ ἐκάθισαν ἐπ’ αὐτούς (rp:Rev.20.4), a VISION pair in rev_device_inventory.json (EXTRACTED).
- 20:7-20:10 W9-005, `boundary_rationale`: Here the phrase is a duration and closes nothing by itself, and book_strategy_Rev.md grades the seam 20:10/20:11 B, recording that the family hit at 20:10 is not a doxology (EXTRACTED). / Close, far side: 20:11 opens with the VISION formula and a new participant, Καὶ εἶδον θρόνον μέγαν λευκόν (rp:Rev.20.11) and καὶ τὸν καθήμενον ἐπ’ αὐτόν (rp:Rev.20.11), a VISION pair in rev_device_inventory.json (EXTRACTED).

### G10. "inferred sblgnt sign verses in this span" (10 rows)

- 22:6-22:7 W10-005, `device_notes`: At 22:20 the response to those words names Jesus, while the speech of 22:6 runs on into 22:7 with no new formula, so the voice of 22:7 is contested (INFERRED). / SBLGNT sign verses in this span (pmarks_Rev.json): 22:6 (EXTRACTED).
- 2:8-2:11 W2-002, `device_notes`: It agrees with the closing seam and decides nothing alone (INFERRED). / SBLGNT sign verses in this span: 2:8, 2:9, 2:10, per pmarks_Rev.json (EXTRACTED).
- 2:12-2:17 W2-003, `device_notes`: It agrees with the closing seam and decides nothing alone (INFERRED). / SBLGNT sign verses in this span: 2:13, 2:14, 2:15, 2:17, per pmarks_Rev.json (EXTRACTED).
- 2:18-2:23 W2-004, `device_notes`: That absence neither supports nor weakens the seam (INFERRED). / SBLGNT sign verses in this span: 2:18, 2:19, 2:20, 2:22, per pmarks_Rev.json (EXTRACTED).
- 3:1-3:6 W2-006, `device_notes`: It agrees with the closing seam and decides nothing alone (INFERRED). / SBLGNT sign verses in this span: 3:2, 3:3, 3:4, 3:5, per pmarks_Rev.json (EXTRACTED).
- 3:7-3:13 W2-007, `device_notes`: It agrees with the closing seam and decides nothing alone (INFERRED). / SBLGNT sign verses in this span: 3:7, 3:9, 3:12, per pmarks_Rev.json (EXTRACTED).
- 11:15-11:19 W6-001, `device_notes`: From that position I conclude that the onset holds (INFERRED). / SBLGNT sign verses in this span (pmarks_Rev.json): 11:15, 11:16, 11:18 and 11:19 (EXTRACTED).
- 12:7-12:12 W6-003, `device_notes`: The family's absence decides nothing, and the speech stays with its scene because its ground clause answers 12:9, as the rationale argues (INFERRED). / SBLGNT sign verses in this span (pmarks_Rev.json): 12:7, 12:8, 12:9, 12:10 and 12:12 (EXTRACTED).
- 13:11-13:18 W6-007, `device_notes`: rev_device_inventory.json lists VISION at 13:11, KAI_EDOTHE at 13:15 and, after the row, VISION and KAI_IDOU at 14:1 (EXTRACTED). book_strategy_Rev.md §2 types KAI_EDOTHE as row-internal evidence, so the grant at the head of 13:15 opens no row here (INFERRED). / SBLGNT sign verses in this span (pmarks_Rev.json): 13:12, 13:13, 13:14, 13:15, 13:16, 13:17 and 13:18 (EXTRACTED).
- 21:5-21:8 W9-008, `device_notes`: The person and number labels in that line are a reading of the bytes (INFERRED). / SBLGNT sign verses in this span, from pmarks_Rev.json sbl_variant_sites: 21:5, 21:6, 21:8 (EXTRACTED).

