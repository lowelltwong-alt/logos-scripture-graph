"""Acts' NOTES template v4 from v3: each change below replaces text that must stand exactly once.
usage: mk_template_v4.py NOTES.template.v3.md OUT.md   (OUT must not exist)"""
import sys
t = open(sys.argv[1], encoding="utf-8", newline="").read()
def r(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a[:70]); t = t.replace(a, b)
r("""rows sha256 `@@ROWS_SHA@@`. Not closed when this was written.
""", """rows sha256 `@@ROWS_SHA@@`. This is the first division of Acts, chunking version 1; a later version may divide otherwise. The book was not yet closed when these notes were written. The closing receipt says when it was.
""")
r("""| 10 Close | not run | [at the close: the closer's result and its receipt] |
""", """| 10 Close | the closing program | Run after these notes were written; its receipt has the result |
""")
r("""is in `decision_trail/worker_runs.v4.jsonl` (@@RUNS@@ runs).""", """is in `decision_trail/worker_runs.v4.jsonl` (@@RUNS@@ runs); `worker_runs.v5.jsonl` is the same list with the second reader of these notes added.""")
r("""- **These notes were read by one other reader, in their first draft only** (claude-sonnet-5-6; 8 faults, all corrected). The lines changed since then, among them the two paragraphs at the top about the unmet check and about "confirmed", were written by claude-opus-5-6; most of their figures were put in or checked by script, and nobody else has read them. The same holds for the opening paragraphs of `DISPUTES_Acts.md`.
""", """- **Who has read these notes.** One reader read the whole first draft (claude-sonnet-5-6; 8 faults, all corrected). The lines changed since then were written by claude-opus-5-6. A second fresh reader checked those lines and the opening paragraphs of `DISPUTES_Acts.md` against the evidence: [the second reader's result goes here].
""")
r("""- [at the close: which files are left out of the public folder and why; the word files built from the lexicons and the reading packets stay out]
- [at the close: which scripts run from the repository, tested in a copy of main]
""", """""")
r("""## Source and licence of the grammatical parsing
""", """## What is not in this folder

`CARRY_LIST.v1.json` lists every published file of the book with its digest, says how many files were left out and for which reason, and names each left-out file that a published file cites. These stay out:
- the papers that the readers and writers were given, because together they hold nearly the whole of both Greek texts; the scripts that made them are here;
- the word files built from the lexicons, and every other file that holds lexicon entries;
- the writers' working files that no record names, trial files that were never sent, and earlier copies kept when a file was replaced;
- the orchestrating session's own scratch files and run log, and saved copies of them.

## Which scripts run from the repository

Tested on 2026-12-30 (UTC) in a copy of main plus the files listed in `CARRY_LIST.v1.json`, with Python set to UTF-8 (`PYTHONUTF8=1`).
- These pass there: the check of the rows (`tools/run_validator_suite.py`), of the verse cover (`tools/check_tiling.py`), of the quotations (`tools/check_web_quotes.py`, `p0_scripts/check_all_quotes_acts.py`) and of the strategy; and the tests `_test_tools_acts.py`, `_test_marks_tools_acts.py` and `_test_ngram7_mask.py` in `tools/`. The closing program's dry run meets 22 of 22 gates.
- These notes, their figures and `close/receipt_sidecar.v1.json` come out the same, byte for byte, when their scripts are run there.
- Three scripts in `tools/` list wording for a person to look at, and stop with an error code whenever the list isn't empty: `check_marks.py` (9 places), `check_register.py` (1) and `check_universals.py` (186 of 262 claims). `p0_scripts/check_mark_claims_acts.py` passes, but leaves 34 of 994 claims about punctuation marks for a person to read.
- The tools in `campaign/decision_index/` serve every book and weren't on main that day. `show_decision.py`, the index, `DISPUTES_Acts.md` and the check of the decision record need them. They were added to the copy for the next three points.
- The check of the decision record then finds eight things missing. One is the find test. The other seven are five files that Acts' records name and that belong to other books or to the lexicon tools: `lexical_layer.py`, `gen_toolkit_rom.py`, `_test_tools_rom.py`, `greek_lib.py` and `spec_t1.py`. In the working folder, where those are, only the find test is missing.
- **The index comes out slightly different there.** The published index was built in the working folder. There the index program also read 69 made-up test files in the scratch folder as if they were earlier versions of the book, and for that reason it set 9 questions about 8 passages aside, in `unplaced_records_Acts.v1.jsonl`, as records whose place is uncertain. The lookup script still points to them at those 8 passages. Without the test files the program ties all 9 to their passages. The published index was kept, because both find tests used it.
- `DISPUTES_Acts.md` comes out there with the same words, but three of its passages stand at another place in the order (5:27-32, 21:1-6 and 28:17-22), because the order comes from the index.
- These don't run from the repository alone. `close/mk_confirm_final_acts.py` and its test `close/adv_confirm_acts.py` need the papers the confirm readers were given and the coordinating session's rulings. `p0_scripts/integrity_acts.py` needs the run log. `tools/_toolkit_selfcheck.py` needs files of John and Daniel. In the working folder, where all of these are, they pass. Some tests of single tools in `fix_pass/tools/`, `p0_scripts/` and `tools/` need left-out files too and were not tried in the copy.
- About 700 scripts are here. Roughly 200 of them name a folder on one computer and may not run elsewhere without a change.

## Source and licence of the grammatical parsing
""")
assert t.endswith("The codes are quoted unchanged.\n"), t[-80:]
t += """
## Source of the word meanings

65 of the 154 rows and 8 of the write-ups in `disputes.json` name a dictionary, G. Abbott-Smith's *A Manual Greek Lexicon of the New Testament* (1922). They name no other. The text used is the file `abbott-smith.tei.xml` of https://github.com/translatable-exegetical-tools/Abbott-Smith. It is in the public domain according to that project's README; the file itself carries no licence statement.
"""
assert "[at the close" not in t
open(sys.argv[2], "x", encoding="utf-8", newline="").write(t); print(len(t.encode()), "bytes")
