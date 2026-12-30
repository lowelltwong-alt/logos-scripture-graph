"""Luke's record-reader brief template, report checker and order check, made from Mark's filed ones by named swaps. Each swap must match exactly once (or the number given). usage, from SP: mk_kit.py OUT_DIR"""
import sys
from pathlib import Path
O = Path(sys.argv[1]); O.mkdir(parents=True, exist_ok=True); R = Path("Mark/review")
def make(name, swaps, sections=()):
    t = (R / name).read_text(encoding="utf-8")
    for a, b, new in sections: i = t.index(a); j = t.index(b, i); t = t[:i] + new + t[j:]
    for a, b, n in swaps:
        assert t.count(a) == n, (name, t.count(a), a[:60]); t = t.replace(a, b)
    return t
WHO = """## WHO IS WHO

The writers are runs of the Opus model that divided the book. The Sonnet blind reader and the Fable blind reader each read the whole book without sight of the other's work, in sittings (S1 to S3, and J for the two joins between them; F1 to F3).
Each saved its first divisions, packet by packet, before it was shown our rows and before it was shown the book plan (measured from the times in the runs' own records; `Q_sources.md` gives them). One judge, a fresh run of the same Fable model, ruled on
21:20 and 21:34 and on nothing else. Three confirm readers, Sonnet models, checked the changed rows after the first fix round. They had read the book plan first, and were asked at a list of places whether the thought turns there before they saw the rows of that part.
Two more checked wording about SBLGNT's signs after the second round, and one checked 3:23-38 again after one last corrected sentence. The coordinating session, Opus, ran the work and wrote the stories. No one has ruled above the readers on any other place: what is
sent on goes to a Fable review at the end of the campaign.

"""
FACTS = """## LUKE'S FACTS YOU NEED

1. RP (Robinson-Pierpont) is the primary Greek witness. SBLGNT is the second and must be disclosed where the two differ and it bears on an edge. Verse numbers follow the World English Bible. A sign in SBLGNT marks a place where editions vary, not a difference by itself.
2. No edition here prints words at 17:36, so it is not a verse of the book. SBLGNT does not print 23:17.
3. **Words SBLGNT puts in square brackets or between signs** (22:19-20, 22:43-44, 23:34, 24:40, 24:51-52): how to grade a row whose case rests on them is the owner's question and is open. Until it is answered, no seam rests on them. The textual standing of a
   passage is never a reason for an edge, a grade or a confidence. The record settles no disputed doctrine and takes no side in one; a sentence that does is a finding.
4. Low confidence, honestly held, is not a fault. A difference between your own cut and the passage is not a fault either; if the text plainly supports other edges, say so under `boundary_wrong`.
5. "UNAVAILABLE" under what would change a decision means that nobody said. That is an honest answer, not a fault.
6. Where a passage was divided or renumbered after the readers read it, the number given in a reader's record is the old one: 21:29-36 was M8-Luke-123, and is now M8-Luke-123 (21:29-33) and M8-Luke-149 (21:34-36). So the numbers do not follow the order of the text there.

"""
MORE = """5. **Five things earlier records of this kind got wrong.** Hold every entry and story to them.
   - *Who did what.* That a reader asked for something, or only remarked on it, are two things. So are "drew a break", "listed it as unsure" and "called it close".
   - *Order and time.* "Before seeing ours" or "at first" stands only where `Q_sources.md` or the table of first marks shows it. A verdict given after reading our reasons is not a first mark.
   - *Causes nobody gave.* "Because", "so" and "that is why" need a record that gives that cause.
   - *Open doubts.* "Still open" names a place when the confidence is held down for it or a question about it was sent on. If a reader first called an edge unsure and later kept it, the entry or its story says so. "Nothing was left open" stands only where neither applies.
   - *Numbers.* Count again: readers, breaks, verses, occurrences.
"""
t = make("BRIEF_RECORD.template.md", [
    ("are the reasons for Mark's hard decisions real?", "are the reasons for Luke's hard decisions real?", 1), ("Mark was divided into {{N_ROWS}}", "Luke was divided into {{N_ROWS}}", 1),
    ("SP\\Mark\\review\\word_lookup.py", "SP\\Luke\\review\\word_lookup.py", 1), ("`verse 4:12`", "`verse 5:12`", 1), ("`word G3466` (every verse of Mark", "`word G3014` (every verse of Luke", 1), ("SP\\Mark\\book_strategy_Mark.md", "SP\\Luke\\book_strategy_Luke.md", 1),
    ("then `Q_marks.md`, the table of every first mark.", "then `Q_marks.md`, the table of every first mark, then `Q_sources.md`: the packets with where each one ended, when each first list was saved, and the first lists as the readers saved them.", 1),
    ("SP\\Mark\\review\\assemble_record_check.py", "SP\\Luke\\review\\assemble_record_check.py", 1), ("Mark.C.V", "Luke.C.V", 4), ("W5-001", "M8-Luke-001", 5),
    ("Do not ask for a change of taste in the writing.", MORE + "\nDo not ask for a change of taste in the writing.", 1),
    ("`ruling/reason`, `ruling/by`, `outcome`,", "`ruling/reason`, `ruling/by`, `ruling/decision`, `before_after`, `outcome`,", 1)],
    [("## WHO IS WHO", "## THE CHECK", WHO), ("## MARK'S FACTS YOU NEED", "## THE FILES YOU WRITE", FACTS)])
assert "Mark" not in t and "MARK" not in t, [l for l in t.split("\n") if "Mark" in l][:3]; (O / "BRIEF_RECORD.template.md").open("xb").write(t.encode("utf-8"))
t = make("assemble_record_check.py", [('"book": "Mark"', '"book": T["book"]', 1), ('"ruling/reason", "ruling/by", "outcome"', '"ruling/reason", "ruling/by", "ruling/decision", "before_after", "outcome"', 1), ('"before_after", "positions")', '"positions",)', 1)]); assert "Mark" not in t; (O / "assemble_record_check.py").open("xb").write(t.encode("utf-8"))
t = (R / "record_order.py").read_text(encoding="utf-8"); a = '"before the first part both readers had opened Q_marks.md'; assert t.count(a) == 1; (O / "record_order.py").open("xb").write(t.replace(a, '"before the first part each reader had opened Q_marks.md and Q_sources.md').replace("without their words\"", "without their words, and the readers' first lists\"").encode("utf-8")); print("ok")
