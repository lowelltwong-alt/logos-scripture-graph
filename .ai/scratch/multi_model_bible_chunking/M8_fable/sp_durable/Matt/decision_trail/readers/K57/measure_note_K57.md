# K57's measure: a note on decision 113 (the orchestrating session's answer (b), 2026-12-22)

- measure_lean_K57.json counts 113's `text` part as 8 of 8 lines. Those 8 lines are all that p0_scripts/trail/rc_view.v3.py printed for that part before it failed: SBLGNT has no 17:21, the last verse of 113's span (Matt.17.19-Matt.17.21). The SBLGNT and WEB columns were never printed. So the 100% for that part was measured against output cut short by the crash, not against the whole part.
- K57's other six parts of 113, and all seven parts of its other eight decisions, were measured against complete output.
- K57 made its own copy of the dump tool for this part. It stands as filed: decision_trail/readers/K57/reader_own_dump_k57.py. That copy runs the viewer unchanged for every part and prints its own text only for 113's `text`.
- The viewer was then fixed by one guarded change (decision_trail/readers/viewer_fix_proof.v1.json: identical output for every other decision and part). Decision 113 was read again, alone and in whole, by a fresh reader, K69, whose grade stands for 113.
