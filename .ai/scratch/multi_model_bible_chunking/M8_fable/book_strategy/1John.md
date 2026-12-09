# Book strategy: 1 John (lane A, lean process v1)

Task T750. Lane A, book 16 (Hebrews and Revelation are left to the desktop chats, owner decision 2026-12-09). Process: `LEAN_BOOK_PROCESS.v1.md`. Method: `BIBLE_CHUNKING_METHOD.v8.md`.
Written 2026-12-10 by the orchestrator (claude-opus-5-5) before any row exists. Tier words follow method §18. Template: 2 Peter (`sp_durable/2Pet/`).

**Models (owner decision 2026-12-09 while Fable is at its usage limit until 2026-12-14 14:00 UTC):** writer claude-opus-5-5; independent full read and confirm claude-sonnet-5-5. Rows carry `writer_model: claude-opus-5-5`.

## Inputs (staged by `sp_durable/1John/stage_1john.py`, read-only on the sources)

- Face: WEB, 105 verse keys. RP 105, SBLGNT 105 (MEASURED). Same keys in all three; no numbering zone (MEASURED). No `\wj` (MEASURED).
- WEB sets 2:12-14 as poetry with paragraph marks inside 2:13 and 2:14; rows end only at verse ends. 5:7-8: RP and SBLGNT differ in length here (the Comma is not in either staged edition's main text unless MEASURED otherwise); disclose whatever the two editions actually show.

## Form note

1 John moves in spirals, with repeated tests (walking in light, keeping commands, love of the brother, confession of the Son). Catchword links across seams are common and do not by themselves join units; a recurring formula (ἐν τούτῳ γινώσκομεν, ἀγαπητοί, τεκνία, ταῦτα ἔγραψα) can mark an onset or a close — argue which on the Greek in each case.

## Units (orientation, not a ruling)

- P01 Prologue 1:1-4. P02 God is light 1:5-2:2. P03 Keeping his commands 2:3-11. P04 Address to children, fathers, young men 2:12-14; do not love the world 2:15-17. P05 Antichrists and the anointing 2:18-27. P06 Children of God 2:28-3:10. P07 Love one another 3:11-24. P08 Testing the spirits 4:1-6. P09 God is love 4:7-21. P10 Faith that overcomes, the testimony 5:1-12. P11 Closing assurances 5:13-21.

Known hard seams: 1:4/5; 2:2/3; 2:11/12; 2:14/15; 2:17/18; 2:27/28; 2:29/3:1; 3:10/11; 3:24/4:1; 4:6/7; 4:21/5:1; 5:12/13; 5:17/18.

## Conventions fixed before the writer runs (method §5)

Same as 2 Peter: all review lessons in `book_strategy/Titus.md`, `book_strategy/1Pet.md` and `book_strategy/2Pet.md` apply (counts state forms and verses; place lists show per-verse counts; stem labels match keys and multi-word searches are labelled "phrase"; only/none/absent only when every form was checked; every SBLGNT difference inside a quoted span disclosed; confidence words in text generated from the field; size never warrants a seam; a row with a C seam, a live conventional rival or a back-pointing onset is not high; no more than half high). `continuation: true` only for a designed mid-sentence end; chapter numbers and WEB paragraphing never license a seam.

## Writer parts

Two writer parts in parallel: W1 1:1-2:27, W2 2:28-5:21.
