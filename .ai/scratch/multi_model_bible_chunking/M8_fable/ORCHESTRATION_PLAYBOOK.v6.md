# M8 orchestration playbook v6 — 2026-12-08

Operational delta only. Preserve v1-v5 as history. Written at the John close
(close-gate item 18, OW-14) because that book's evidence changed recommendations.
Candidate-only and non-authorizing: owner directives, the error-pattern ledger, the
close gate and the controlling agent's rulings outrank anything here.

No semantic method, gate, independent-review floor or authority is changed. Each
recommendation below names the learning-log entries that justify it
(orchestration_learning_log.v1.jsonl).

## Changed since v5

### Rounds and fix-ups
- OW-40 binds every book: at most two fix-up rounds. A byte error found later is
  fixed by the orchestrator and confirmed by ONE blind lane; tier and wording
  findings go to the end review. Plan the converging rounds so that the second
  fix-up is the last one a lane writes (L-0126, L-0128).
- On a large book, split the whole-row boss read into blind lanes joined by
  script. Let the confirming lane of the last byte fix-up be the second boss
  execution, and record the supersession in the final manifest's merge sentence
  (L-0128).

### Launches
- Before every launch, the receipts line count equals the last cycle-state
  "covers receipts lines" number (E-81). Write the cycle-state section first
  (L-0125).
- A lane builder and the launch recorder take message and OUT paths from one
  constant, compared before the Agent call (L-0127).
- Resume an interrupted writer or lens lane in place after a usage-limit stop;
  do not relaunch it (L-0124, L-0127).
- A brief that is built by appending a book addendum to a shared task needs a
  blank line at the seam, or the addendum reads as part of the last paragraph
  (L-0130).
- A book's named questions name no other book; the launch builder refuses them
  (E-65). Word a cross-book fact as "an earlier close" (L-0130).

### Tools and records
- Make every in-place change through campaign/_replace_inplace.py, and every
  learning-log append through campaign/_append_learning_log.py. Write any script
  containing a backslash with a file tool, not a heredoc (L-0125).
- Install anything needed again (a guard, a generator whose output is cited,
  evidence a receipt names) in SP by receipt in the same session; scratch is
  disposable (L-0126).
- Generate receipt rows from tool output files; never copy a digest by hand
  (L-0126).
- Calibrate a new landing gate on its first real output before relying on its
  verdicts; each false positive becomes a must-pass fixture (L-0127).

### Close kit on a new book
- Before the kit runs on a new book, dry-run each kit tool on that book's real
  files and read every count it prints. A silent zero is a defect (L-0129).
- Keep book-specific rules as data in the close spec (ruling file names, landed
  roots, supersession lists), not as literals in a tool (L-0129).
- At each close, append the book's adjudicated proposals to the shared log as a
  recorded act (OW-37 point 3) and check that the previous close did (L-0129).

## Open items routed, not adopted here
- Ezekiel's adjudicated proposals are still absent from the shared proposal log
  (owed since the Daniel close).
- gen_close_evidence.py is now ported per book; a campaign version driven by the
  close spec's DUE_AT_CLOSE would remove the port (L-0129).
- Active-hours recording starts after the John close; the OW-12 tool has no field
  for it yet.
