This section covers receipts lines 1-138 (Phase 0) and review receipts lines 1-103.
STATE. Accepted: W1, W2, W5 (Rev/review/accepted/). In flight: L2 W4 (Fable, agent af1c36ffd32a4fdaa), PB W3 (Fable, agent a2cee971a385bd7ed; one message sent with the 12 onset families), L2O W4 (Opus, agent a4157cf1d70521fda). Briefs built and waiting: L2 and L2O for W6 and W7. Not built: W8, W9, W10. Usage MEASURED 15:53Z: all models 40%, Fable 54%.

HOW A LANE GOES THROUGH (scratch rev_p0, Git Bash):
1. Landed lane: write outcome_LANE_PART.txt (for L2 and L2O WITHOUT a sentence about the orchestrator's check; the helper adds it), then 'python -B gen_review_landing.py LANE PART AGENT MODEL CALLS TOKENS MS OUTCOME_FILE PREFIX12' (FIXUP: two prefixes, rows,changes). If it stops on the check, read pilot_check.py's output first, then --check-note=... with the reason.
2. A PB or PB2 ruling that accepts: 'python -B accept.py PART PB|PB2 --install' (full suite on a private copy, then the guarded applier). FIXUP verdict: prep.sh FIXUP PART, launch (opus), then fxdiff.py PART OUT, land, save_measures.py PART:lane_FIXUP_PART:SCRIPT for any script the new rows cite, then PB2. If a split changes the row count, send the numbering clarification used for W5.
3. Launch: 'bash prep.sh LANE PART'; 'bash nextlog.sh NUM "TITLE"' with the body on stdin; get_usage; 'bash gates.sh LANE_PART ...' last; Agent calls with the text copied whole; 'bash rec.sh LANE PART AGENT'; model_check.py.
4. Next body number: 187.

STILL TO DO AFTER THE TEN PARTS: the notes for the bosses of W4, W6 and W10 (their L1F ran without the word-study extract; W4 also: the accepted W5 row at 8:6 cites the W4 row 8:2-8:5 and its rival); the ngram7 book-level cure; L3 halves A and B (check that W5-001 and W5-002 are read); seam checks; the class step; the close.
Lesson: no lesson, because routine.
