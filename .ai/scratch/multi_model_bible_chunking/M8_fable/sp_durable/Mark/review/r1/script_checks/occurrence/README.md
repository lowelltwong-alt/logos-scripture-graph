# Every statement that a word or phrase stands at certain verses, 2026-12-21

Asked for by the orchestrator after Luke and Matthew each had one wrong. Input: the 121 reviewed rows (Mark/review/r1/reviewed_rows.jsonl)
and the word lists of both Greek editions. statements.jsonl holds all 727 statements with their result.

**Result: none of the 727 is wrong. Two leave something out as worded, and both are on the fix list.**
- W3-008: the evening notice is listed at 4:35, 6:47, 14:17 and 15:42. The same notice also opens 1:32, with a connective between its words.
- W9-011: "the phrase for those days" is listed at 1:9, 8:1, 13:17 and 13:24, and in RP at 2:20. That is right for the whole Greek phrase, but
  13:19 names those days in another form.
Both stand in the device notes. Neither is used against a rival, and neither changes a boundary.

**The places that were in dispute, done first.** Every such statement in the rows at 11:1-11 and 13:1-4 is right: the colt at 11:2, 11:4, 11:5 and
11:7 only (both editions), the verb of drawing near three times, the evening adverb three times in SBLGNT, the temple noun nine times in RP and
first at 11:11, the verb of questioning at 7:17, 9:28, 10:10 and 13:3, and the verb for completing at 13:4 only. The judge had already ruled when
the check was asked for. The lists it had been shown at these places are all right.

**How.** occ.py takes out the sentences, kinds.py sorts them, test.py tests each against both editions: every verse it names must hold the word, and
where it says "only" or gives a count the script counts for itself. 179 sentences were flagged (list missing a verse, count not found, no word matched) and
each was read against the texts with w.py; all were false alarms of the script. inc.py then lists the sentences whose word also
stands elsewhere in Mark (122), and each was read to see whether the sentence claims the whole list. That is how the two were found.
67 of the 727 are lists of SBLGNT signs, tested before in the check of edition statements. The 15 about cue families were compared with
Mark/mark_device_inventory.json (inv.py).

**Paragraph marks.** The same was done for 541 sentences that place an RP pilcrow, a WEB paragraph or a WEB footnote at a verse (ptest.py, pflag.py,
pneg.py; paragraph_statements.txt shows the marks beside each verse). None is wrong.
