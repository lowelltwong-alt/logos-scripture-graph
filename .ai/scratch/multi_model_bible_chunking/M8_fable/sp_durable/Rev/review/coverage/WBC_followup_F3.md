# F3. A second validator, which your brief did not name

Your brief named `run_validator_suite.py`. The book also has to pass `_validate_writer_part_rev.py`, part by part; leaving it out of the brief was the orchestrator's omission. Your changed book passes the suite in all ten parts. The writer-part validator is GREEN for seven parts and RED for the rows of 14:1-16:21, 17:1-19:10 and 21:9-22:21, all in the new sentences on pilcrows. Before your changes all ten were GREEN.

What it asks:

- C9: it cuts the prose at every full stop and at every semicolon. A piece that holds a digit, one of the words pilcrow, paragraph, sign, reads, prints, no, not, none, never, absent, or a device name, needs a tier word of its own.
- C13: four or more words in a row that also stand in a row in the World English Bible count as an unquoted quotation. Reword, or quote with a reference.
- For C9 it reports only the first failing piece of each row and field, so a second one can appear when the first is mended.

The problems now:

- W7-001 boundary_rationale: a sentence states a count, mark, device, reading or denial without a tier word (C9): 'From the mark at 14:6 I take this much, that RP, too, parts '
- W7-004 boundary_rationale: unquoted WEB run of 4+ words (C13): 'out of the temple'
- W7-006 boundary_rationale: a sentence states a count, mark, device, reading or denial without a tier word (C9): 'With the mark at 15:5 the opened sanctuary starts an RP para'
- W7-008 boundary_rationale: unquoted WEB run of 4+ words (C13): 'to the seven angels'
- W7-009 boundary_rationale: a sentence states a count, mark, device, reading or denial without a tier word (C9): 'So RP gives this bowl a paragraph to itself'
- W7-011 boundary_rationale: a sentence states a count, mark, device, reading or denial without a tier word (C9): 'The mark at 16:8 opens the fourth pouring'
- W7-011 boundary_rationale: unquoted WEB run of 4+ words (C13): 'the rivers and springs'
- W7-012 boundary_rationale: a sentence states a count, mark, device, reading or denial without a tier word (C9): 'Its bearing on the onset is that RP also starts anew with th'
- W7-014 boundary_rationale: a sentence states a count, mark, device, reading or denial without a tier word (C9): 'This mark puts the Euphrates verse at the head of an RP para'
- W8-008 boundary_rationale: a sentence states a count, mark, device, reading or denial without a tier word (C9): "The mark there lets the strong angel's stone begin a paragra"
- W10-004 boundary_rationale: a sentence states a count, mark, device, reading or denial without a tier word (C9): 'RP thus begins a paragraph with the saying that these words '
- W10-005 boundary_rationale: a sentence states a count, mark, device, reading or denial without a tier word (C9): "The mark at 22:8 gives John's self-naming an RP paragraph of"
- W10-006 boundary_rationale: a sentence states a count, mark, device, reading or denial without a tier word (C9): "I take the mark as RP's agreement that the seer's own report"
- W10-007 boundary_rationale: a sentence states a count, mark, device, reading or denial without a tier word (C9): "RP's paragraph at 22:16 opens on the name of Jesus"
- W10-008 boundary_rationale: a sentence states a count, mark, device, reading or denial without a tier word (C9): 'With a mark at 22:18 RP parts the invitation from the testim'
- W10-008 boundary_rationale: unquoted WEB run of 4+ words (C13): 'the words of the'
- W10-009 boundary_rationale: a sentence states a count, mark, device, reading or denial without a tier word (C9): 'The interior mark at 22:20 would let the saying and its answ'
- W10-010 boundary_rationale: a sentence states a count, mark, device, reading or denial without a tier word (C9): 'RP sets the final grace in a paragraph by itself'

One more, found by a script that compares sides: in the row 16:3-16:3 the new sentence says 'This following mark fences the one verse of the sea plague on its far side too'. By your own rule for class N, far is the neighbour's side.

To test: `python -B -X utf8 C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBC\check_parts.py <your book, full path> <a new folder inside your OUT\work, full path>`. It takes about 40 seconds and prints one line for each part and every problem.

Three of your open doubts are settled by measurement, so you need not carry them: at 6:2 the inventory lists the formula of seeing for SBLGNT and not for RP; the noun for plague stands at 9:18 and 9:20 and the verb of its root at 8:12 in Rev_rp.txt; and with your eight file names and four phrases as exact breaks inside a copy of ngram7.py itself (the way it already treats the licence strings) your changed book is GREEN.
