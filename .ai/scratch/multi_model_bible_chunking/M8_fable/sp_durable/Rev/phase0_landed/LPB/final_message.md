# LPB (Fable boss) - ruling on LP1 and LP2: is the owner's message 6 carried out?
Attempt rev_persistence_boss_lpb_a1, execution rev_persistence_boss_lpb_a1#e1, model claude-fable-5-2. Brief sha 3670f591... matched; 25 of 25 pinned inputs matched.
VERDICT: NOT YET. Both blind checkers say so and I uphold it: method and history are kept well; lessons leak; there is no front door.
RULINGS: 44 (DISMISSED 1, MODIFIED 11, UPHELD 26, UPHELD_AS_REPORTED 6).
KNOWN DISAGREEMENTS:
- C3 (private memory): INCOMPLETE as written, WRONG only if counted as a carrier. Memory is a pointer, never a carrier.
- C4 (OW-45 at a quiet point): MODIFIED. Compose the exact bytes NOW with a digest; append by byte copy at the first pin-guard CLEAR,
  and before the close tool runs. The ledger cannot be written while a live brief pins it whole (this lane's brief does).
- C6: MODIFIED. DAD catch-up is not tied to the close (it slipped past three closes): own session, on the owner's yes.
  The proposer already reads the book's learning-log rows (brief lines 13-14), so logging now carries the lessons to it.
- DAD count: both right. MEASURED 41 ledger headings after E-68 = 25 E + 14 OW + 2 second headings; 39 entries. Cursor REPORTED.
- Front door: M8_fable\START_HERE.md, one generated file, generator sp_durable\campaign\_gen_start_here.py with --check.
OTHER: no sixth lesson store (LP2's candidate queue dismissed; the learning log is the queue). CYCLE_STATE to the proposer dismissed.
The draft's section A adds to the owner's words (papyri, Greek-Hebrew ties): OW-45 must mark those as the orchestrator's reading.
RE-MEASURED: log 133 rows, 112 with 12 fields and 21 with 9, one Revelation row; 0 log or ledger hits for four section-D lessons;
resume prompt 0 headings, playbook v1/v3 only, no method record; method v9 0 hits for lemma, parsing, concordance, faithful.
REMEDIES: 24 in one list (LPB-R01..R24): now 10, close 8, campaign 6; 9 need the owner's yes (R09, R12, R18, R19, R20, R21, R22, R23, R24).
OW-45: 18 elements listed. LESSON BACKLOG: 18 lessons, each with source and target record. No remedy weakens a gate, floor or order.
NOT CHECKED: close gate, playbook v2-v5, method v2-v8, the DAD tree, ledger bodies beyond headings and my ranges, several of the
checkers' counts (listed in ruling_lpb.json); long records were read by script slices, not whole.
E-19: I ran no listing and no glob, and no existence check; every path was opened by its exact name. Directory creation in OUT only.
Writes only in OUT; no git, no receipt, no registry or ledger touched. Tool calls: 23.
Deliverables in OUT: final_message.md (written first), ruling_lpb.json; continuity record delta_001.json (sha 3282da871c33...).
