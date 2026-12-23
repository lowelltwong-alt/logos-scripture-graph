## E-?? (2026-12-10) - MARK PHASE 0, LATER STRETCH: SIX ORCHESTRATOR SLIPS, TWO CLASSES (A SHELL GATE THAT DID NOT GATE; A RULE APPLIED FROM MEMORY); EACH CONTAINED, NONE REACHED A LANE
(Draft by the Mark orchestrator for the next ledger window; the second Mark draft, beside
ledger_draft_mark_p0_slips.md. Number assigned at append time, after a fresh scan; never typed in advance. Drafted
from a fresh read of SP/Mark/freeze/CYCLE_STATE.md under the headings given, not from a summary (E-59).)

**What happened (MEASURED; details in SP/Mark/freeze/CYCLE_STATE.md under the headings given).**
1. 2026-12-10T00:19:03Z, a CR check that tested nothing. patch_t4_lane.py first tested for a CR byte with a doubled
   backslash, i.e. for the two characters backslash and r. Caught on reading, before any run; fixed before install.
2. 2026-12-10T01:01:42Z, a gate piped away. Guarded commands were piped into tail inside && chains. The pipe's status
   is tail's, so a refused patch_k_lanes.py did not stop the build that followed. Nothing was written (checked by
   digest), and every earlier piped chain had succeeded and was digest-verified. MEASURED in this harness:
   `set -o pipefail; false | tail -1 && echo RAN` does not print RAN.
3. 2026-12-10T01:03:42Z, a stray file. To capture K1's row output a temporary file was written by a relative path,
   `../../../../tmp_k1row.txt` from Mark/phase0_lanes, which landed in the shared multi_model_bible_chunking folder,
   outside SP/Mark. Deleted at once and verified absent.
4. 2026-12-10T01:30:43Z, a directive applied from memory. OW-40 caps fix-up rounds "after its writer wave" (rule 1,
   verbatim). The log counted the Phase 0 strategy and toolkit reconciles as OW-40 rounds 1 and 2 and said later points
   would go to fable_end_review. Caught before any writer lane launched; corrected in the log, and the orchestrator
   was told that other books may carry the same miscount.
5. 2026-12-10T16:58:44Z, a gate truncated. A guarded command was truncated with head -1 under pipefail. head closed
   the pipe before guarded_run printed its after-write verdict line; the broken pipe made the step nonzero and the
   chain stopped after the generator replace and before regeneration. Fail-closed. That step's after-write verdicts
   were never seen. State was checked afterwards: the generator digest, its pre-image and no .tmp, with TOOLKIT.md
   unchanged. The next guarded run read CLEAR for all seven books.
6. Recurring, across the stretch: empty inline-Python runs (`python -c`, `python -`) in my commands (3) and in lanes T1
   (1) and T3 (2) (headings 2026-12-09T23:38:30Z, 2026-12-09T23:54:45Z, 2026-12-10T00:13:55Z), despite the written
   rule. No effect in any case (empty programs), but the rule held only by memory.

**Impact.** Observed: no wrong byte installed, no lane received a wrong brief, no receipt mis-keyed, no other book's
file touched. Counterfactual: an install with CR undetected (1); a refused patch followed by a build on the unpatched
builder, and a launch on a stale brief (2); a stray file swept into a commit or read by another session (3); a writer
wave with no fix-up round, sending real defects to the end review unrepaired (4); a write with no after-write guard
verdict, so an in-flight pin breach left unseen (5); an inline script that writes running unnoticed (6).

**Root cause.** Two classes.
- (a) A shell construct trusted as a gate without measuring its exit semantics in this harness: a pipe hides the left
  side's status (2); head ends a pipe early and breaks the writer (5); a relative path resolves from wherever the
  shell is (3); an escaped literal tests other bytes (1).
- (b) A written rule held by memory rather than by mechanism: OW-40's clause was paraphrased (4), and the inline-Python
  ban was kept by recall (6).

**Corrective and prevention (MEASURED where stated).**
- Every guarded chain starts with `set -o pipefail;` (MEASURED above). Guarded output goes to a file or to tail, never
  to head.
- Scratch outputs go only to the scratchpad, by absolute path.
- A CR test is written `b"\r"` and run against a fixture that holds a CR before it is trusted.
- An owner directive is quoted from the ledger, by its rule text, before it is applied to a new stage.
- Proposed, owner's decision pending: a PreToolUse hook that refuses `python -c`, `python -`, and a guarded command
  piped without pipefail, so these rules stop depending on memory.

**Lesson.** A gate is only a gate if its failure reaches the next step. Measure that in the shell you are in, and keep
the measurement next to the rule.
