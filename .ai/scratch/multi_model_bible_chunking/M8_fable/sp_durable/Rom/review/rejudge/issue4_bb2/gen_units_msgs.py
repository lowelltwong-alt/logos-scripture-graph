"""Writes the reading-unit messages for the whole-book judge (BB2) from check_unit_read.UNITS. Sent in the order U1, U3, U2, then the close."""
import sys; sys.path.insert(0, "."); import check_unit_read as K
from pathlib import Path
PK = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rom\review\rejudge\issue4_bb2\packets"; OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_close\rom_judge2_BB2"
HEAD = ("Your memory was shortened during the first sitting, after 24 of the 28 files, so the measurement cannot pass that sitting. Nothing you did was wrong: the papers do not fit in view at once. "
        "The reading now goes in three units. Each unit saves its own notes, and a closing sitting writes ruling.json from the notes. The papers, the brief and its six questions are unchanged. You will be sent the units in the order U1, U3, U2.\n\n")
WHAT = {"U1": ("the table of doubts, the rules and the eight joins", "first",
               ['"q2_joins": for each of the eight joins, what the passages on both sides say about the break between them and whether it is true, citing file and row',
                '"q3_doubts": every doubt in the first file that touches a boundary, with your answer; for the others, only whether one of them matters to a boundary after all',
                '"like_cases": the kinds of question named in question 1 that you met here, with places and how each was judged, to compare in the close']),
        "U3": ("the table of doubts, the rules and the rulings on parts 6 to 9", "second",
               ['"q1_like_cases": for each part, the kinds of question named in question 1, with places and how each was judged',
                '"q5_not_carried_out": rulings nobody carried out, or that a later ruling contradicts, citing file and row']),
        "U2": ("the table of doubts, the rules and the rulings on parts 1 to 5", "third",
               ['"q1_like_cases": for each part, the kinds of question named in question 1, with places and how each was judged',
                '"q4_new_rulings": whether any ruling on parts 2, 4 and 5 disagrees with how the other parts were judged (for parts 6 to 9 and the joins, use your saved notes_U3.json and notes_U1.json, which you may read)',
                '"q5_not_carried_out": rulings nobody carried out, or that a later ruling contradicts, citing file and row'])}
for u, (what, nth, fields) in WHAT.items():
    files = "\n".join("%d. %s\\%s" % (i + 1, PK, f) for i, f in enumerate(K.UNITS[u]))
    fl = "\n".join("- " + x + ";" for x in ['"unit": "%s", "files_read": the %d file names' % (u, len(K.UNITS[u]))] + fields + ['"for_q6": anything that bears on whether the division of this book is unfit', '"next_cursor": "%s saved; wait for the next message"' % u])
    t = (K.MARK % u + "\n\n" + (HEAD if u == "U1" else "") +
         "Unit %s, the %s you read: %s. Read these %d files, whole, one call each, in this order, even if you still hold some of them:\n%s\n\nRead no other packet file in this unit.\n\n" % (u, nth, what, len(K.UNITS[u]), files) +
         "Then save %s\\notes_%s.json and stop. The notes are what you will rule from in the closing sitting, without these files in view, so make them complete:\n%s\n\n" % (OUT, u, fl) +
         "Do not write ruling.json yet. Then give in at most six lines: the sha256 of notes_%s.json, whether every file was read whole, and whether your memory was shortened during this unit (if it was, this unit is read again, not the others).\n" % u)
    Path("message_BB2_%s.md" % u).write_text(t, encoding="utf-8", newline="\n")
Path("message_BB2_close.md").write_text(
    "[[BB2 CLOSING SITTING]]\n\nThe measurement shows that each of the three units was read whole and its notes saved. Now answer the six questions of your brief from notes_U1.json, notes_U2.json and notes_U3.json in %s, and save %s\\ruling.json. "
    "You may re-read any single packet file of the first sitting whole, by its path as given in the unit messages, if a question needs it; list each one in a field \"reread\". "
    "Say plainly, in a field \"cross_part_basis\", that your comparisons across parts rest on your notes, not on every part in view at once. Save after each question. "
    "Then stop and give in at most ten lines: the sha256, what should change, every boundary that should move, and anything you had not read whole.\n" % (OUT, OUT), encoding="utf-8", newline="\n")
print("ok")
