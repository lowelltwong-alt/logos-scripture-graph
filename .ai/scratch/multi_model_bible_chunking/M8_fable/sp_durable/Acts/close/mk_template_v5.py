"""Acts' NOTES template v5 from v4: what the second reader of the notes (acts_notes_N2, 2026-12-30) found, each point checked in the records first.
Each change below replaces text that must stand exactly once.
usage: mk_template_v5.py NOTES.template.v4.md OUT.md   (OUT must not exist)"""
import sys
t = open(sys.argv[1], encoding="utf-8", newline="").read()
def r(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a[:80]); t = t.replace(a, b)

# opening
r("""Process LEAN_BOOK_PROCESS.v1 (OW-49). 154 chunks""", """Made by the short process, LEAN_BOOK_PROCESS.v1 (two readers who work alone), which the owner of the project chose for this book on 2026-12-14 (his order OW-49). 154 chunks""")
r("""This is the first division of Acts, chunking version 1; a later version may divide otherwise. The book was not yet closed when these notes were written. The closing receipt says when it was.""",
  """This is the first division of Acts by this campaign (M8), chunking version 1; the repository also holds divisions of Acts from earlier runs (M1 to M6), and a later version may divide otherwise. The book was not yet closed when these notes were written. The closing receipt says when it was; it is not in this folder but in `M8_fable/receipts/Acts_lean_close.json`.""")
r("""A new reader, given only the index and the lookup script, must find one""", """A new reader, given only the index, its README, the lookup script and that script's glossary, must find one""")
r("""Both attempts are kept whole in `decision_trail/find_tests/`. The limit""", """Both attempts are kept whole in `decision_trail/find_tests/`. The two read earlier versions of the index and of the record of hard decisions, not the published ones, so their lookups can't be repeated exactly from this folder; the earlier versions are not published. The limit""")
r("""The end review looks at the check again (`Acts-FIND-TEST`, campaign candidate 168).""", """The review of the whole campaign at its end looks at the check again (`Acts-FIND-TEST`; number 168 on the campaign's list of things to consider).""")
r("""@@S024@@: four fresh readers checked them against the change list. They judged the wording and were not asked about the boundaries.""", """@@S024@@: four fresh readers checked them against the change list. They judged the wording and were not asked about the boundaries. Of the unchanged neighbour they tested one statement only.""")
r("""and on a further reader who read three fields of each.
""", """and on a further reader who read three fields of each. That is weaker than a check, and in one of the 19, 23:31-35, a reader of the record later called a statement false.
""")
r("""Two points of wording were left for the end review (13:20, and one in @@S052@@).""", """Three points of wording were left for the end review (13:20, one in @@S052@@, and a doubt of the fifth reader at 15:41).""")
r("""| Run after these notes were written; its receipt has the result |""", """| To be run after these notes; the receipt will have the result (`M8_fable/receipts/Acts_lean_close.json`, not in this folder) |""")
r("""(@@LINES@@ lines; 3 of them were settled by the fix pass and say so)""", """(@@LINES@@ lines; 3 of them, on 2 questions, were settled by the fix pass and say so)""")

# words, then the lookup
r("""## How to look something up

The index `decision_trail/index/decision_index_Acts.v1.jsonl` is read with `campaign/decision_index/show_decision.py`. Without""", """## Words used in these notes

- **Chunk, passage, row**: the same thing. A passage is a stretch of verses kept together; its row is its record, with the reasons.
- **Break, boundary, seam**: a place where one passage ends and the next begins, or could.
- **Drew**: a reader who divided the text alone, before seeing our rows, put a break there.
- **Clear, close, very close**: how a reader called a choice. Clear: no other choice is a serious one. Close: there is a real other choice, and the reader can say why it loses. Very close: it could have gone the other way.
- **medium_low**: the lowest confidence given in this book. `low` was never used.
- **Real, thin, false**: a reader's grade for a written reason. It carries the decision; or it is too weak; or it is wrong.
- **Rival**: the best other way to divide.
- **Lane**: one run of one Claude model on one share of the work.
- **Gate**: a requirement that the closing program tests. **Trail check**: the program that tests whether every hard decision has a full record.
- **End review**: the review of all books at the end of the campaign.
- **RP**: the Greek text of Robinson and Pierpont (Byzantine Textform). **SBLGNT**: the SBL Greek New Testament. **WEB**: the World English Bible.

## How to look something up

The index `decision_trail/index/decision_index_Acts.v1.jsonl` is read with `campaign/decision_index/show_decision.py`. **That script serves every book. It is not in this folder nor in this book's list of files, and it was not on main on 2026-12-30.** Until it is, read `DISPUTES_Acts.md` and `disputes.json` instead. Without""")

# false statements
r("""**The rows were not changed**, so that the rows that were read are the rows that are published. Each one is set right in the entry of its passage in `disputes.json` and is a question for the end review.""",
  """**The rows were not changed.** These statements were found after the last round of fixes that the campaign allows for a book, so the rows stay as they are. Each one is shown in the entry of its passage in `disputes.json`, with what the reader said against it, and is a question for the end review.""")

# what the readers found
r("""We checked every flag and corrected the real mistakes. The fifth""", """We checked all 81 flags, found ten real mistakes and corrected them. The fifth""")
r("""2:42-47, was settled by following its reader's own words.""", """2:42-47, was not graded again: its reason was rewritten in that reader's own words, and nobody has graded it since. Its last grade is the first one, thin.""")
r("""nine more sentences were corrected, all about 7:1 or 7:2 and 7:8/7:9: they still called the break at 7:1 open as if it had not moved.""", """nine more texts were corrected, all about 7:1 or 7:2 and 7:8/7:9. Six did not say that the fix pass had settled whether the break stands at 7:1 or 7:2. Three now say which edge the two readers called wrong.""")
r("""- 34 entries say UNAVAILABLE under what would change the decision.""", """- 34 entries say UNAVAILABLE under what would change the decision: in the records given to the story writers we found no word on it from anyone who decided, and we made none up.""")

# limits
r("""The lines changed since then were written by claude-opus-5-6. A second fresh reader checked those lines and the opening paragraphs of `DISPUTES_Acts.md` against the evidence: [the second reader's result goes here].""",
  """The lines changed since then were written by claude-opus-5-6. A second fresh reader (claude-sonnet-5-6) checked those lines and the opening paragraphs of `DISPUTES_Acts.md` against the evidence it was given, 168 statements: 135 true, 7 false, and 26 that its papers didn't show. It also named 14 points that could mislead. We checked each one in the records. The 7 false ones are put right in these notes; of the 26, those that the records bear out stand as they were, and the others were narrowed or corrected; the 14 points are answered in these notes (`review/record_check/notes_v2/N2/`). **Nobody has checked the lines that were changed after that.**""")
r("""- Many files hold the local Windows account name in folder paths.""", """- Many files hold the local Windows account name in folder paths.

## Read the page of hard decisions with these corrections

`DISPUTES_Acts.md` was finished before the second reader of these notes read its opening. The page is left as it was, and these points belong with it:
- It says the rows with a false statement were left unchanged so that the rows that were read are the rows that are published. The reason on record is that those statements were found after the last round of fixes allowed.
- It says that each of the two reviewers read the whole book. They did, but 128 of the 154 rows had their wording changed after that, and one break moved. How those rows were checked again is told at the top of these notes.
- It doesn't say that nobody outside the project has read this division. Nobody has, as far as our records show; every reader and judge is a Claude model.
- It says a new reader is given only the index and the lookup script. The reader also had the index's README and the script's glossary, and the index was an earlier version.
- Its "204 items" are 204 lines; some questions stand on more than one line. The 3 it calls settled are two questions.
- It says of 34 passages that nobody on record had said what would change the decision. That is as far as the records given to the story writers show.
- It says every side's own words are in `disputes.json`. The page itself leaves some out: record readers K22 (20:17-24) and K28 (25:6-12) called a statement false there, and their words are only in the file. It also retells some reasons in shorter words.""")

# what is left out
r("""and names each left-out file that a published file cites. These stay out:
- the papers that the readers and writers were given, because together they hold nearly the whole of both Greek texts; the scripts that made them are here;""",
  """and names each left-out file that a published file cites. These stay out:
- the reading packets that the readers and writers were given (those of the two readers of these notes are here). The scripts that made them are here, and so are both whole Greek texts of Acts (`Acts_rp.txt` and `Acts_sbl.txt`);""")
r("""trial files that were never sent, and earlier copies kept when a file was replaced;""", """trial files that were never sent, and earlier copies kept when a file was replaced (except two that a worker was given: the brief and the launch message of story writer SW4);
- files marked not for commit, and the state files of the running work;""")
r("""own scratch files and run log, and saved copies of them.""", """own scratch files and run log, and saved copies of them.

Files of other books and tools that serve all books are listed apart: they don't belong to this book's list, even when a file here names them.""")

# scripts
r("""in a copy of main plus the files listed in `CARRY_LIST.v1.json`, with""", """in a copy of main plus the files of an earlier draft of `CARRY_LIST.v1.json`, with""")
r("""come out the same, byte for byte, when their scripts are run there.""", """came out the same, byte for byte, when their scripts were run there. That was before the last changes to these notes, and before the closing receipt's digest is written into the sidecar.""")
r("""leaves 34 of 994 claims about punctuation marks for a person to read.""", """leaves 34 of 994 claims about paragraph marks (where RP or the WEB begins a new paragraph) for a person to read. For the 9 places of `check_marks.py` a record says that none is new since the two readers read the rows. We found no record that a person read the other lists item by item.""")
r("""that belong to other books or to the lexicon tools:""", """that belong to other books, to the lexicon tools or to the Greek text tools:""")
r("""There the index program also read 69 made-up test files in the scratch folder as if they were earlier versions of the book, and for that reason it set""", """There the index program also read made-up test files in the scratch folder (71 in all) as if they were earlier versions of the book, and for that reason it set""")
r("""The published index was kept, because both find tests used it.""", """The published index was kept as it is.""")
r("""Some tests of single tools in `fix_pass/tools/`, `p0_scripts/` and `tools/` need left-out files too and were not tried in the copy.""", """Some tests of single tools in `fix_pass/tools/`, `p0_scripts/` and `tools/` were not tried in the copy.""")
r("""They name no other. The text used""", """We found no other dictionary named in them. The word numbers such as G1377 are Strong's numbers. The text used""")
assert "[the second" not in t and "\r" not in t
with open(sys.argv[2], "x", encoding="utf-8", newline="") as f: f.write(t)
