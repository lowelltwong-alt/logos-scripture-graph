"""Acts' NOTES template v6 from v5: four faults that a fresh reader of the notes found on 2026-12-30, each point checked in the files first.
At 20:28-35 that reader was mistaken: DISPUTES_Acts.md does print K22's words there, so only 20:22-27 is named.
Each change below replaces text that must stand exactly once.
usage: mk_template_v6.py NOTES.template.v5.md OUT.md   (OUT must not exist)"""
import sys
t = open(sys.argv[1], encoding="utf-8", newline="").read()
def r(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a[:80]); t = t.replace(a, b)

# the lookup script, not disputes.json, lists the hardest decisions
r("""Until it is, read `DISPUTES_Acts.md` and `disputes.json` instead. Without a passage it lists the hardest decisions; with `--unit M8-Acts-028` it shows one passage:""",
  """Until the script is on main, read `DISPUTES_Acts.md` and `disputes.json` instead. Run without a passage, the script lists the hardest decisions; run with `--unit M8-Acts-028`, it shows one passage:""")
# K22 called a statement false at 20:22-27, not at 20:17-24
r("""record readers K22 (20:17-24) and K28 (25:6-12) called a statement false there, and their words are only in the file.""",
  """at 20:22-27 record reader K22, and at 25:6-12 record reader K28, called a statement of the row false. The page gives the words of another reader on the same statement; theirs are only in the file.""")
# which packets are out and which are in (counted from the list)
r("""- the reading packets that the readers and writers were given (those of the two readers of these notes are here). The scripts that made them are here, and so are both whole Greek texts of Acts (`Acts_rp.txt` and `Acts_sbl.txt`);""",
  """- most of the reading packets that readers and writers were given, 348 files: 36 in `review/r1/packets/` and `review/r1/texts/`, 284 in `review/record_check/`, 18 in the two `confirm/` folders, 6 in `decision_trail/story_packets/` and 4 packs for repairs. The scripts that made them are in the list, and so are both whole Greek texts of Acts (`Acts_rp.txt` and `Acts_sbl.txt`). **Some packets are in the list all the same:** `P91` and `P92` in `review/r1/joins/packets/` (4 files), `packet_E1.md`, `packet_E2.md` and the packets of the two readers of these notes in `review/record_check/` (5), `SW1_e2_view.md` in `decision_trail/story_packets/`, and packs for repairs (`pack_FX1.jsonl`, `pack_FX2.jsonl`, `repair_pack.add1.jsonl` and `repair_pack.add2.jsonl`). So are 59 lists of what a reader had to check (`todo_*.json` in `review/record_check/`);""")
# three scripts carry the address of the working folder
r("""of the quotations (`tools/check_web_quotes.py`, `p0_scripts/check_all_quotes_acts.py`) and of the strategy; and the tests `_test_tools_acts.py`, `_test_marks_tools_acts.py` and `_test_ngram7_mask.py` in `tools/`. The closing program's dry run meets 22 of 22 gates.
""", """of the quotations from the WEB (`tools/check_web_quotes.py`) and of the strategy; and the tests `_test_tools_acts.py` and `_test_marks_tools_acts.py` in `tools/`. The closing program's dry run meets 22 of 22 gates.
- **Three more passed, but that says nothing about the copy:** `p0_scripts/check_all_quotes_acts.py`, `p0_scripts/check_mark_claims_acts.py` and `tools/_test_ngram7_mask.py`. The address of the working folder (`C:\\wt\\logos-t423-m8-fable`) is written into them, so wherever they are started they read the texts, paragraph marks and tools of that folder; the first two took only the rows from the copy. Where that folder doesn't exist they can't run until the address is changed. The third also needs an earlier copy of `ngram7.py` that isn't in the list.
""")
assert "\r" not in t
open(sys.argv[2], "x", encoding="utf-8", newline="").write(t)
