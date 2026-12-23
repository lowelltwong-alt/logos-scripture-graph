# C1 notes (running). Cursor: batch_01 next (rows 005..008). Batch files batch_NN.txt hold rows 4 per file (45 rows_to_check order).
Hash check: 23 inputs OK (verify.py). v2 == v1 + exactly the 32 changes (checked by script). Greek quotes with (rp:/sbl:) cites: all 54 substring-true; 95 greek quotes all found in span/neighbor verses.
Helper scripts in work/: common.py show.py quotes2.py cnt.py (G-number counts) marks2.py (sign/diff/pilcrow per row) wdb.py (word db from extracts: W,LM)
G-count claims (cnt.py): all true as of rows 1-59 listed in cnt_out.txt.
E-19 SELF-REPORT: I ran ONE `ls -la batch_*.txt` in my own work dir (a glob/listing) - must disclose.

## change verdicts so far
1 right; 2 right; 3 right; 4 right (G2424 14 refs ok; 4:8 Joshua); 5 right
6 WRONG: "stands in neither of them (MEASURED)" - strategy §3 line (2:7 paragraph) says the longer form's absence is INFERRED (no pinned file gives its words); "a longer form is known elsewhere (ASSUMED)" - strategy says hardness entry REPORTS the two forms exist => REPORTED. Also "Both print the short form" unlabeled (INFERRED in strategy). Fix: "the book strategy reports that a longer form of 2:7 exists (REPORTED); that it stands in neither is INFERRED, since no pinned file gives its words"
## row findings so far
(none yet beyond change 6; rows 001-004 read; still to verify: 4 'script sweep 0 first-person plural verbs 2:10-2:18')
## progress (update): rows 001-018 READ (batches 00-03); checked by script: sign/diff/pilcrow, G-counts, parse claims, oath/phrase runs, 1P/2P sweeps. fam.py: INVENTORY family claims in observed_substrate_signals all match (no mismatch).
changes 7-13 right so far (7 INFERRED->ASSUMED ok; 8 ok; 9 ok; 10 ok (note: "from the account of the seventh day" unlabeled but not false); 11 ok; 12 ok; 13 ok)
LABEL INCONSISTENCY (candidate faults): sweep-of-parsing zero-person claims: row 004 labels MEASURED (2:10-2:18), row 016 "(REPORTED)" 0 first/second person forms in 5:1-5:10 outside quotes (true), row 018 "(REPORTED)" 0 in 6:4-6:8 (true), row 016 also "RP's parsing shows 0 instances of hortatory subj or imperative (REPORTED)". A count by script over parse labels = MEASURED; arguable. Decide at end (candidate fault, low; same kind as 004 which is MEASURED).
Cursor: next read batch_04 (rows 019,020,021,022)
## progress 2: rows 019-030 READ (batches 04-06). Checks done OK. changes 14-23: 14 ok,15 ok,16 ok,17 ok,18 ok,19 ok,20 ok,21 ok,22 ok,23 (030 high->medium) ok (reason has doubt re 9:1-9:10 frame; confidence_reason doesn't state level).
change 27 (row 038 longest runs 9/9 and 12/4) verified TRUE by lcr.
LEFT-BEHIND candidates: row 024 device_notes "The quotation at 7:17 is Ps 110:4 ... (INFERRED)" and row 025 "The quotation is Ps 110:4, from Ὤμοσεν... (INFERRED)": strategy REPORTS Ps 110 for 7:17/7:21 (label drift, same family as changes 16-18). To scan all 63 rows for OT source names with non-REPORTED/ASSUMED labels.
Cursor: next read batch_07 (rows 031,036,037,038)
## progress 3: rows 031,036,037,038 READ (batch_07). 
ROW 037 FAULT (boundary_evidence_refs): "web:Heb.1.13 (the earlier quotation of Ps 110:1) (MEASURED)" - names Ps 110:1 under MEASURED (no OT text pinned; strategy REPORTS Ps 110:1 at 1:13). Same fault changes 24/25 mended elsewhere in row. Fix: "web:Heb.1.13 (the text quoted there, which the book strategy names as Psalm 110:1 (REPORTED); the words it shares with 10:13 are MEASURED)" or simply "(the earlier quotation, whose words 10:13 shares in part) (MEASURED)".
changes 24,25 ok as written; 26 ok; 27 ok (verified).
Cursor: next batch_08 (rows 039,041,042,043)
## progress 4: rows 039,041,042,043 READ (batch_08), all claims verified by script (G counts, parse codes 10:22-24 1pl subj, 11:3, 11:4 PMI vs active etc.). change 29 (row 042) right. No faults found in 039/041/042/043.
Cursor: next batch_09 (rows 051,052,053,054)
## progress 5: rows 051-054 READ (batch_09), all checks pass; changes 28,30 right.
Cursor: next batch_10 (rows 055,056,057,058), then batch_11 (059)
## progress 6: rows 051-059 ALL READ + checked, no faults; changes 28-32 right (row 052 strat grade C P17 ok; 053 Prov 3 ASSUMED ok; 055/058/042 ok).
Cursor: left-behind scans (OT names label; high rows w/ doubt; sweep label drift), then write confirm_C1.json
