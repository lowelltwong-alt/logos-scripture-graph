# Three script checks on Mark's 121 rows, 2026-12-21

**1. Statements that the two Greek editions differ or agree.** 834 sentences found; 242 are credit lines that claim nothing, so 592 make a
claim. editions.py tests each quoted phrase in its own edition and looks for it in the other, and compares each list of SBLGNT signs with the
signs printed. What the script flagged, and the 103 claims with no Greek in them, were read against both texts (vd.py prints the words that
differ at a verse). 34 of the 592 are counts, tested earlier in the count check and not repeated.
Wrong: one, W10-004 at 14:14 (it hides that both editions print the noun). Unclear: one, W10-005 at 14:20 (each quotation is right, but the
two together do not show the difference, RP's preposition). Both are on the fix list.

**2. The Fable reader's packets 9 to 11.** It did not reread the brief in full after its second context cut, before these packets. p911.py
and chk.py: 39 rows, the same fields as packets 1 to 8, the same verdict words, three evidence entries or more on every row with claim, verse and
words, entries as long as before (22 to 25 words against 19 to 26). No open sentence end was marked in any packet, so none needed a ruling.

**3. Church claims.** church_all.py reads all 6,855 sentences and skips none, credit lines included. 56 hold a word such as church, tradition,
father or a tradition's name. The ones not on the fix list are Bible wording, cue names or lexicon notes; none says what a church teaches.
