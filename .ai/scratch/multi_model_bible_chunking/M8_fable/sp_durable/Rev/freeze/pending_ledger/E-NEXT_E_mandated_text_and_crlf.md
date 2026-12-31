## E-NEXT (2026-12-10) - ORCHESTRATOR TEXT AND FILES NOT CHECKED AGAINST THEIR SURROUNDINGS: A MANDATED PARAGRAPH THAT CONTRADICTS ITS OWN BRIEFS, AND A LANDED FILE WRITTEN WITH CRLF

**First item (MEASURED by two blind checkers, R3A1 and R3A2; Rev/phase0_landed/R3A1 and R3A2).** The orchestrator's brief
for lane R3 ordered one hard-stop paragraph byte for byte into six review templates: "Never run any harness, test or tool
from its installed folder: copy it into OUT and run the copy." The same briefs already order the pinned RUN tools by
their SP path, and the boss brief orders apply_part_ruling.py run in place, which fails with FileNotFoundError when run
from a copy. Both checkers returned INSTALL_AFTER_FIXES. Observed impact: one fix-up before install; no review lane ran
under the contradictory text. Counterfactual: a lane obeying the paragraph would have skipped its mandatory tools or
stopped on every part.

**Root cause.** The paragraph was written from the incident it answers (E-NEXT_B's test run in place) and never read
against the instructions already in the templates it was going into.

**Second item (MEASURED; reported by Mark's session through the E-73 tree audit).** Rev/phase0_landed/X1R2F/apply_result.json
held 37 CRLF line ends. An orchestrator scratch script wrote it with write_text and no newline argument, which writes
CRLF on Windows; Rev/tools/check_atomic_isolation.py line 151 has the same defect. No record named its digest, so the
file was normalised to LF under the seven-book guard with an expected-before digest. Counterfactual: a digest recorded on
the CRLF bytes would not match the committed LF blob.

**Control.**
1. Text ordered into several files byte for byte is first rendered into each of them and read beside that file's own
   orders about the same act (here: where tools run). The builder's harness gets one arm that fails on the conflict.
2. Every scratch or lane writer passes newline="\n"; the step that lands or installs files runs the EOL audit on the
   folder it wrote, not only the tree audit before `git add`.
