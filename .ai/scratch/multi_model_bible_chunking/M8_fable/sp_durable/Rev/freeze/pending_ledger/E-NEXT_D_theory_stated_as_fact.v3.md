## E-NEXT (2026-12-09) - A SCHOLARLY HYPOTHESIS STATED AS FACT IN CAMPAIGN PLANNING TEXT (OW-18); AND A SHARED FILE CHANGED BEFORE ITS RECORDED DIGESTS WERE LISTED

**What happened (MEASURED; campaign/hardness_batch_02.erratum_ow18_markan.v1.md).** Campaign planning files stated Markan
priority as fact: book_hardness_classification.v1.json (three places), lens_plan_remaining_books.v1.json (one place) and
the historical input hardness_batch_02.json (lines 141, 163, 166). Matthew's session reported it; Mark's blind check C2
(D09) caught the same class in Mark's own strategy. Under OW-18 the two live files were attributed through
campaign/_guarded_json_patch.py (tier ASSUMED named; no rating changed), and the historical batch was left unedited and
covered by an erratum beside it.

**Second item, the orchestrator's own process miss (Revelation session).** The two patches were applied after the
seven-book pin guard returned CLEAR, but BEFORE the session had listed the records that name the files' old digests. The
list was made straight afterwards: nine start-readiness records, the lens plan's source block, one owner-escalation
record and two Ezekiel records. Observed impact: none; no tool, builder or validator opens either file, so no gate
re-checks those digests (MEASURED by search). Counterfactual: had a close gate or a running lane re-hashed either file
against a recorded digest, the change would have failed it with no warning to that book.

**Root cause.** The pin guard answers "does a running lane pin this file", not "which records name this file's digest".
The session treated a CLEAR guard as the whole precondition.

**Control.** Before any change to a shared campaign file: search SP for the file's current digest and for tools that open
the file, and record the result in the plan, then run the guard, then write. The erratum carries the digest succession
so that a reader who meets an old digest can verify what changed.

**Reading rule.** A hypothesis of dependence between books (Markan priority, Q, any other) is tier ASSUMED wherever
campaign text relies on it, and no row may rest a claim on it without naming it as a hypothesis.

**Third item, a tool-defect candidate (MEASURED; campaign/_guarded_json_patch.py).** The patch tool writes the whole
document back as json.dumps(indent=1) plus one line feed. lens_plan_remaining_books.v1.json was in that format except
for the final line feed, so the apply added one trailing line feed that the plan did not declare and the dry run did
not show. Every other byte was the planned change (byte comparison against the kept pre-image). A file in any other
format would have been re-serialised whole with no warning, which the tool's own header says it denies. A guarded
mutation tool must change only the planned bytes. To do at a quiet point under the seven-book guard: either refuse a
target that does not round-trip in the tool's format, or make the dry run report every byte change outside the planned
values (the orchestrator session's order of 2026-12-09). Until then: before using the tool, check that the target
round-trips (scratch markan/fmt_probe.py) and state any format side effect in the plan's why.

**Owner-side rule restated (orchestrator session, 2026-12-09).** List the digest dependents BEFORE applying.

**Fourth item, an incomplete list (added 2026-12-10; MEASURED).** The erratum's list of places was built by searching for
the word "Markan", so it missed hardness_batch_02.json line 136, which says "Matthew re-orders Mark 1-6 material" and
names Mark only. Matthew's session pointed to it. The line is covered by
campaign/hardness_batch_02.erratum_ow18_markan.v1.addendum1.md; neither live planning file holds the phrase. Control: a
wording scan searches for the claim's forms (the named books together with the verbs of dependence: re-orders, follows,
uses, inherits, borrows, depends on), not for one label word.
