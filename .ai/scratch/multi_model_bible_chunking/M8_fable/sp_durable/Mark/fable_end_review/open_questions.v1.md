# Mark: questions for the Fable end review

Added by the Mark orchestrator. None of these holds up the close. Not shown to either blind reader.

## Facts

1. **The facts of every row need a closer look than the Sonnet review gave them.** It asked for no factual change in 121 rows, used
   two word lookups, and raised none of the faults already listed for the fix pass. See `NOTES.md`.
2. RP and SBLGNT parse 25 shared words differently (`decision_trail/greek_disagreements.v2.json`; v1 listed only the 14 that differ in
   case, gender or number). Ten stand in a row's first or last verse: 5:13, 10:40, 11:8, 12:34, 13:4, three at 14:3, 14:51 and 15:5.
   Does any boundary rest on one of them? No row quotes any of the 11 that v2 added.
3. Tiers: is background knowledge about a passage rightly marked ASSUMED, and may a tier label name the word layer or a file?

## Method

4. `wj_or_red_letter_considered` was filled in differently by different parts. What should it record?
5. The editions divide 6:27/6:28 and 7:21/7:22 at different words. No crosswalk holds that difference; a row that quotes RP there may
   look wrong against SBLGNT.
6. 10:2: SBLGNT names no Pharisees there. The strategy's list of differences leaves it out.
7. The rival seam at 6:29/6:30 under parent P08, and the reading at 3:17.

## Boundaries the writers called weak

8. The writers' own weak places are named in their final reports (`decision_trail/writer_reports/`), and every row of low or
   medium_low confidence (27 when this was written) will have its own entry in `disputes.json` at the close.

## Boundaries that neither reader drew unaided, and one that both drew

A. At 15 of the book's 120 boundaries neither reader marked a division before seeing our rows; both kept all 15 afterwards. Neither marked
   anything at 5:13/5:14, 6:20/6:21 and 14:59/14:60. At least one could go either way at 1:11/1:12, 4:12/4:13, 6:30/6:31, 6:34/6:35, 7:8/7:9,
   9:27/9:28, 10:9/10:10, 10:27/10:28, 10:40/10:41, 14:50/14:51, 16:11/16:12 and 16:18/16:19. The reasons on both sides are in
   `decision_trail/boundary_stories_not_drawn_first.v1.json`. Question for each: does the text itself support the boundary?
   Limit: first marks were made without our rows, but from 2:1 onward after reading the book plan's sections 3 and 5 to 7, which name some
   candidate places (`decision_trail/seen_before_dividing/`). The same limit holds for B and D.
B. At 15:39/15:40 both readers first marked a division and our rows have none; both kept the single row afterwards and called it close. The confirm
   reader drew it first too, so three of three did, and all three had read the book plan before marking. The confirm reader then passed the row and wrote that both readings are supportable.
   Question: does 15:40-41 belong with the death, or begin what follows?
C. 13:1-4 itself: the judge divided it at 13:2/13:3 and graded the halves medium and medium_low; we hold both at medium_low. A rule it had read first names 13:3, and it said the call would be
   close without that rule. An earlier, stopped judge who hadn't seen that list divided it too. Both judges are the same model, so together
   they count for less than two independent voices. Question: is the division right?
D. The edge at 13:4/13:5 was not part of the judge's question. One reader had marked a division there and the
   other had it as unsure. Question: do 13:3-4 stand alone, or open the speech that begins at 13:5?

E. The readers who checked the corrected rows first drew three breaks that our rows don't have, 6:5/6:6, 8:12/8:13 and 15:39/15:40, and then passed the
   rows. At 6:5/6:6 the reader noted that a break by whole verses belongs after 6:6. The coordinating session sent all three here.
F. 5:1-13: the reason still says that 5:14 "changes cast and scene at once". The cast changes; the shore stays the same, and the people come to Jesus
   there at 5:15. The same words were corrected in the next row, 5:14-20. Question: may this row be reworded in the same way?

Each question about the division of a single passage, A to F included, is also in `questions.v1.json` with the passage it belongs to.

## What the last two readers of the record asked, about words and not about divisions

These four are kept out of `questions.v1.json`, because the index reads every question there as an open doubt about the division.

G. 14:12-16: the row argues its rival, 14:12-25, only from the word for Passover, which stops at 14:16 and so speaks for our division. The fourth
   reader of the record called the reason thin for that; the second had called it real. The rival's better argument, that 14:17-25 is the meal the
   errand prepares, now stands in the entry, in that reader's words. Question: should the row say it too?
   Asked once more after the correction, the same reader called the reason real (review/r1/record_K4_out/later_answer_K4.json). It also said that it is
   "not an independent grader here", because two sentences of the reason are its own words; that "the word-stop point is only weak support", since the
   meal could be the Passover meal without the word; and that one should "drop the word-stop clause or mark it as supporting only, and add the tags"
   that name the kind of evidence. The entry was left as it is, because a change would have cancelled the answer. Question: should the clause go, and
   is the reason real in the eyes of someone who wrote none of it?
H. Five rows say in their own text that the confidence is low, where the grade is medium_low: 13:1-2, 13:14-23, 13:24-27, 13:28-31 and 14:51-52. The
   low grade is a separate one, and only 6:30 has it. The entries now name the grade as it is. Question: may the five rows be reworded?
I. Seven reasons that the fourth reader graded real, and then doubted. In its own words: "My step-1 grades for W11-003 and W11-011 (saved as real)
   probably should have been thin, and the same may hold for W11-001, W11-002, W11-005, W11-006 and W11-012. These are medium-confidence reasons that
   never state the doubt holding the grade down. I counted the rival's argued strength as the doubt. W11-003's own entry says plainly that neither the
   reasons nor the writer's report say what holds medium." They are 15:1-5, 15:6-15, 15:16-20, 15:29-32, 15:33-41, 16:14-18 and 16:19-20. The entries
   say what holds the confidence for six of them; for 15:16-20 no source does. Question: should the rows say it?
J. 44 findings that something true could also be said, none of them a false statement. In 26 a story leaves out something that its entry says, mostly
   what is still open (K3-01, K3-02, K3-05, K3-07, K3-08, K3-09, K3-10, K3-11, K3-15, K3-16, K4-01, K4-04, K4-06, K4-07, K4-16, K4-19, K4-22, K4-24,
   K4-25, K4-26, K4-27, K4-32, K4-34, K4-36, K4-38, K4-40); in 9 the line on what is still open could name one more doubt that stands elsewhere in the
   entry or in the writer's report (K3-04, K3-13, K3-14, K3-17, K3-19, K4-08, K4-13, K4-23, K4-29); in 9 the list of reasons for listing doesn't say
   that a question was sent on (K4-03, K4-10, K4-18, K4-28, K4-31, K4-33, K4-35, K4-37, K4-39). The first kind is general: 72 of the 97 stories didn't
   repeat what their entry leaves open when these readers read them, and 70 still don't. Question: should they?

## What the readers had been shown before they marked

K. 65 of our 120 breaks were drawn first only by readers whose papers had named them, and 14 by no reader. The lists are in
   decision_trail/shown_breaks.v1.json (drawn_first_only_by_readers_who_had_been_shown_it, drawn_first_by_no_reader). No row was changed for it, and
   nothing here says that one of these breaks is wrong. Question: do they hold for a reader who has seen no paper of ours?
L. The plan forbids the WEB's capitals and quotation marks and all chapter divisions as evidence, but it doesn't mention the capital letters of
   SBLGNT, which stand at 109 of our 120 breaks and at 26 other verses after 1:1. Question: should the method forbid them by name, and should readers
   get the Greek in small letters?

M. A new reader divided the whole book from bare text and had seen nothing of ours. It did not draw 31 of our 120 breaks, and it leaned to no break at
   9 of these. Should any of them fall? The list, with its reasons and with what each earlier reader did, is in `bare_text_reader.v1.md`. The 21 that
   no reader has drawn, except readers whose papers had named them, come first: 1:11/1:12, 3:21/3:22, 4:12/4:13, 4:32/4:33, 5:13/5:14, 6:16/6:17,
   6:20/6:21, 6:30/6:31, 6:34/6:35, 7:8/7:9, 8:13/8:14, 9:27/9:28, 10:9/10:10, 10:27/10:28, 10:40/10:41, 13:4/13:5, 13:23/13:24, 14:21/14:22,
   14:50/14:51, 14:54/14:55, 14:59/14:60.
N. It drew 8:12/8:13, inside our row 8:10-8:13, and a reader who later checked the rows had first drawn the same break (point E). Should our row end
   at 8:12? At 15:39/15:40 (point B), where the earlier readers first marked a division, this reader was unsure and leaned to no break, as our rows
   have it.

## What churches and traditions teach (ruling R40)

9. Settled in the fix pass of 2026-12-21, and kept here so that the review knows. Twelve rows said what churches, traditions or interpreters hold,
   with no saved, named source: at 2:26, 3:28-30, 6:3, 10:2-12 (two rows), 10:45, 13:30, 13:32, 14:22-24, 15:25, 16:9-20 and 16:16-18. The names are cut. Where the
   strategy lists the verse as read in divided ways, the row says only that. No row names a church, a teacher or a tradition of the church any
   more (MEASURED: every field of all 121 final rows searched by script). No reason for a boundary was touched. Still open: at 9:1 the
   row says "read in divided ways" as its own inference, with no source named. Is that acceptable?
