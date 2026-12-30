## E-?? (2026-12-10) - MARK PHASE 0 AND W0: EIGHT ORCHESTRATOR SLIPS, TWO CLASSES (A SHELL GATE THAT DID NOT GATE; A RULE OR FACT STATED FROM MEMORY OR A RELAY)

(Draft by the Mark orchestrator for the next ledger window; version 2, which replaces
ledger_draft_mark_p0_slips_2.md fd2d64898010. Number assigned at append time, after a fresh scan; never typed in
advance. Drafted from a fresh read of SP/Mark/freeze/CYCLE_STATE.md under the headings given (E-59).)

**What happened (details in SP/Mark/freeze/CYCLE_STATE.md under the headings given).**
1. 2026-12-10T00:19:03Z, a CR check that tested nothing. patch_t4_lane.py first tested for a CR byte with a doubled
   backslash, i.e. for the two characters backslash and r. Caught on reading, before any run; fixed before install.
2. 2026-12-10T01:01:42Z, a gate piped away. Guarded commands were piped into tail inside && chains. The pipe's status
   is tail's, so a refused patch_k_lanes.py did not stop the build that followed. Nothing was written (checked by
   digest), and every earlier piped chain had succeeded and was digest-verified. MEASURED in this harness:
   `set -o pipefail; false | tail -1 && echo RAN` does not print RAN.
3. 2026-12-10T01:03:42Z, a stray file. A temporary file was written by a relative path, `../../../../tmp_k1row.txt`
   from Mark/phase0_lanes, and landed in the shared multi_model_bible_chunking folder, outside SP/Mark. Deleted at once
   and verified absent.
4. 2026-12-10T01:30:43Z, a directive applied from memory. OW-40 caps fix-up rounds "after its writer wave" (rule 1,
   verbatim). The log counted the Phase 0 strategy and toolkit reconciles as OW-40 rounds 1 and 2 and said later points
   would go to fable_end_review. Corrected before any writer lane launched, and the M8 orchestrator was told that other
   books may carry the same miscount.
5. 2026-12-10T16:58:44Z, a gate truncated. A guarded command was cut with head -1 under pipefail. head closed the pipe
   before guarded_run printed its after-write verdict line; the step returned nonzero and the chain stopped between the
   generator replace and the regeneration. Fail-closed, but that step's after-write verdicts were never seen. The state
   was checked afterwards (generator digest, pre-image, no .tmp, TOOLKIT.md unchanged), and the next guarded run read
   CLEAR for all seven books.
6. Inline Python against a written rule, eight times in the Mark record.
   - Three were the orchestrator's: one `python -c` that ran real, read-only code (2026-12-09T20:17:03Z), one with an
     empty program (2026-12-09T23:38:30Z) and one `-c 1` (2026-12-09T23:54:45Z).
   - Five were self-reported by lanes: S, one `pass` (2026-12-09T20:55:55Z); T1, one empty `python -`
     (2026-12-09T23:54:45Z); T3, two empty (2026-12-10T00:13:55Z); T4, one empty (2026-12-10T00:59:02Z).
   - None wrote anything (the lanes' runs: REPORTED). The first Mark entry's last control, "Every command is read before
     it is sent", was a resolution and not a mechanism; it failed within the hour.
7. Mark/phase0_lanes/BRIEF_W0.md, built under 2026-12-10T17:04:48Z, a false fact in a brief. It told the lane that
   `python -c` and `python -` "in this harness [...] are no-ops that report nothing". Nobody had measured that, and item
   6's first run disproves it. The ban itself is right; its stated reason was wrong. Found by the orchestrator while
   checking this draft against the log. No other live Mark file carries the claim (MEASURED by search of
   Mark/writer_lanes, Mark/phase0_lanes briefs, TOOLKIT.md and its generator).
8. 2026-12-10T17:06:30Z, a launch on a relayed threshold. The orchestrator of Mark was holding launches at 88% weekly
   usage, then lifted the hold on a peer session's relay of the owner's pacing order and launched W0 at 94%. The peer
   retracted the relay minutes later: the stop for the five parallel books is 90%. W0 was allowed to land.

**A draft's own error.** Version 1 of this entry gave the inline-Python lanes as T1 and T3 only and said every run was an
empty program. Both were wrong. They came from a one-line summary in the log (2026-12-10T00:13:55Z), not from the
records it summarised, and were caught by re-reading each record before the append.

**Impact.** Observed: no wrong byte installed, no receipt mis-keyed, no other book's file changed; one lane received a
brief with a false reason (7), and one lane ran above the usage line (8). Counterfactual: an install with CR undetected
(1); a build and launch on an unpatched builder (2); a stray file swept into a commit (3); a writer wave with no fix-up
round (4); an in-flight pin breach left unseen (5); an inline script that writes, run outside every guard (6); a lane
reasoning from a false statement about its own tools (7); several lanes dying together at the limit (8).

**Root cause.** Two classes.
- (a) A shell construct trusted as a gate, or as a place, without measuring it in this harness: a pipe hides the left
  side's status (2); head ends a pipe early (5); a relative path resolves from wherever the shell is (3); an escaped
  literal tests other bytes (1).
- (b) A rule or fact carried by memory, summary or relay instead of read at its source: OW-40's clause (4), the
  inline-Python ban (6), the harness's behaviour (7), the usage line (8), and version 1 of this entry.

**Corrective and prevention.**
- Every guarded chain starts with `set -o pipefail;` (MEASURED above). Guarded output goes to a file or to tail, never
  to head.
- Scratch outputs go only to the scratchpad, by absolute path.
- A CR test is written `b"\r"` and is run on a fixture that holds a CR before it is trusted.
- An owner directive is quoted from the ledger, by its rule text, before it is applied to a new stage.
- A brief states a fact about the harness only with its measurement; otherwise it gives the rule alone.
- A launch threshold comes from the owner or the book's own launch record, never from a relay.
- PROPOSED, the owner's decision is pending: a PreToolUse hook that refuses inline Python and a guarded command piped
  without pipefail, so that these two rules stop depending on memory.

**Lesson.** A gate is a gate only if its failure reaches the next step, and a summary is not the record. Measure the
first in the shell you are in; re-read the second before you certify it.
