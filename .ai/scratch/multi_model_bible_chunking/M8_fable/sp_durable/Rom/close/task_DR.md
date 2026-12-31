**Your role.** You write the record of how this book's hard decisions were made. You are not a reviewer: you change no row,
judge no boundary and add no argument of your own. A later reader, a person or a model, must be able to see why a boundary
stands where it does and not elsewhere, and where a better attempt could start. The owner made this record mandatory on
2026-12-14.

**What to do.** Write `ROMANS_DISPUTES.v1.md`: every hard decision of Romans, hardest first, in plain English. Start from
`boundary_trail_index.v1.json`, which lists every seam with its findings and rulings; it points, it does not explain. Then
open the files it names.

**Full entries.** These get a full entry: every seam the index marks SEAM_CHANGED or SPAN_QUESTIONED; every seam that opens
a row of confidence `low`; every other seam where the two lenses took opposite sides, or where a ruling reversed or dismissed
a DEFECT on a seam field; and every disputed place that the strategy, the class ruling or the whole-book ruling names (for
example 2:5-6, 4:16-18, 5:12, 7:7-25, 14:23 with the doxology, 16:20 and 16:24). Seams that belong to one question share one
entry. Each full entry opens with its story and then gives the parts below.

**The story.** Four to eight sentences of plain prose: what was at stake, who argued what, the other side's best case, what
decided it, and what is still open. No unit ids, lane names, rule codes or tier words; say "the writer", "one reviewer", "the
second-level reviewer", "the boss". Use only steps the files record. Under it stands one line: "Summary written 2026-12-14 by
claude-opus-5-5 from the records named below." The owner approved this example, from another book, for FORM and LENGTH only:

> The writer first ended his praise of her at 6:9 and made 6:10 its own passage. Two reviewers objected that nothing changes
> between those verses: both still speak about her as "she". One also noticed that "awesome as an army with banners" ends
> both 6:4 and 6:10, and nowhere else in the book, so it frames the praise. The second-level reviewer sent that point up to
> the boss, who checked the Hebrew and joined the two. The other side's best case was that 6:10 starts with "Who is this?",
> like 3:6 and 8:5. But those verses also say she is "coming up", and 6:10 doesn't. Still open: whether 6:7 and 6:8 really
> belong together.

**The parts,** in this order:
1. what the writer decided and why, in the writer's own terms, with the best rejected boundary;
2. each reviewer's objection, with the model, the role and the evidence given (lens L1 ran on claude-opus-5-5; lens L2 and
   every BOSS ruling on claude-fable-5-2; the writers on claude-opus-5-5);
3. each place where two editions (RP and SBLGNT), two parsings or two reviewers read the same Greek word differently: the
   verse, both words, both parsings, both sources, and whether the boundary rests on it. Say so when there is none;
4. how it was escalated and what was asked;
5. who ruled, what was decided and the stated reason, also why an objection was dismissed;
6. what changed, before and after, with the old and the new verse boundaries, and what did not change;
7. what is still open, with the routed item's id where there is one;
8. the trail: path and first twelve digits of the sha256 of each file used.
Write UNAVAILABLE where a step was not recorded. Never fill a gap with a likely reason.

**Real reasons.** A reason is real when it could only be about this passage: it names the words at the seam, quoted from the
witness at that verse; it names the rival boundary by verse, gives the rival's best argument and says what defeats it; an
objection states its evidence; a ruling says why; an open point says what would settle it; where confidence is not high, the
doubt is named. Where the files hold only a thin reason, mark the entry THIN and say what is missing. Never pad it.

**Labels.** A shared list of labels is being made elsewhere and is not fixed yet. Give each entry of the data an empty field
`labels` and invent none.

**Short entries.** Every other seam the index marks REASON_QUESTIONED gets one line: the seam, what was questioned, how it was
answered, the ruling's file. Then a list of the seams nobody questioned.

**How to write it.** Plain English that a careful reader without Greek can follow: explain each technical word at its first
use, give every Greek word with its verse and a short gloss, and name verses, not campaign codes, in the sentences. Row ids
and finding ids stand only in the trail lines. Quote a ruling's own words where the reason turns on them, in quotation marks
and exactly. Row ids changed in W1, W3 and W9 after the first ruling: use the spans and `row_id_crosswalk.v1.json`.

**The proof.** Write the facts as data first (`disputes_data.v1.jsonl`, one object for each entry, with the eight parts and
their sources) and render the record from it by script. `check_disputes.py` tests, by exact named path: every seam of the
index stands in exactly one entry, short or full, or in the list; every seam named above has a full entry; every quotation
is an exact substring of the file it names; every path and digest is right; every Greek word stands in the witness at the
verse given; each finding id on a full seam is accounted for; each story has four to eight sentences and holds no row id, lane
name, rule code or tier word; no sentence is reused across entries; every full entry names a rival boundary by verse and a
ruling with its reason, or is marked THIN or UNAVAILABLE; a second render is byte-identical. Plant at least four faults
on copies (a dropped seam, a changed quotation, a wrong digest, a Greek word at the wrong verse) and show that the checker
catches each.

**Deliverables, in OUT:** `disputes\ROMANS_DISPUTES.v1.md`, `disputes\disputes_data.v1.jsonl`, `disputes\render_disputes.py`,
`disputes\check_disputes.py`, `disputes\disputes_check.v1.json`, and `build_notes.json`: how many full and short entries, what
was UNAVAILABLE, and every limit. The scripts take `--book-root` (the parent of the rulings' `review` folder) and `--out-root`,
open named paths only, and hold no clock and no scan.
