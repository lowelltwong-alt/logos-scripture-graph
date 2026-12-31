## E-NEXT (2026-12-09) - RECURRENCE OF E-62 AND OW-43: TEXT COMPOSED FROM MEMORY WHERE TOOL OUTPUT OR CODE WAS THE SOURCE

**What happened (MEASURED; `sp_durable/Rev/freeze/CYCLE_STATE.md`, sections 19:04:53Z and 19:14:57Z).**
- **A launch message not the gated one.** The first send of lane R2R (Opus build) carried a launch message the
  orchestrator composed instead of copying the gated SEND block. Its model sentence differed from the gated text
  (two differing lines), measured by comparing the first message in the lane's transcript with the gated file. The
  brief and its digest were correct. The lane was stopped within about a minute, before writing anything, and
  relaunched with an exact copy. No launch row was recorded for the stopped send, because the recorder would have
  asserted that the gated message was sent.
- **A wrong description of a pin.** In a message to the Mark session, the orchestrator wrote that the tool's per-book
  witness pins should equal the staging receipt's rows. The tool hashes `sp_durable/<B>/<B>_rp.txt` and `<B>_sbl.txt`
  (`witness_path`, tool line 266), not the staged files. Mark sent wrong pins; the tool's own runtime check refused
  them, and nothing was installed or launched (REPORTED by Mark).

**Impact.** Observed: none. Counterfactual: medium. E-62 measured 42 of 207 launches with required clauses dropped
when messages were prose. A composed message would let the receipts record a message that was never sent. A wrong
rule passed to another session spreads to every book that follows it.

**Root cause.** In both cases the orchestrator printed only part of the source (the lines differing from an earlier
lane's message; no code line at all) and filled the rest from memory.

**Sibling audit (MEASURED).** The six other lanes launched in this stretch (X1R2C, L1 W4, L1 W5, L1 W6, R2, R2A2)
received their gated messages exactly. The Romans session was told only to read digests from the install receipt,
which is correct.

**Controls.**
- Print the whole SEND block before every Agent call and copy it whole.
- `audit_sent.py` (orchestrator scratch) compares each lane's first received message with its gated SEND file. It runs
  on every new agent id BEFORE `record_launch.py`, and the launch is recorded only on MATCH.
- A message to another session that says what a pin or value is cites the code line or tool output that computes it.
