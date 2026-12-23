# Checks on the rows after the fix pass (orchestrator, 2026-12-21)

Rows: review/r1/fix_out_v2/rows_fixed.jsonl (4464980a9ae3). The same scripts as on the reviewed rows, one folder up; only statements that were
not in the reviewed rows were read again.

- place_statements_new.txt: 43 new statements about where, or how often, a word stands. None wrong. The script's flags are other books' verses,
  verse ranges and number words.
- edition_statements_new.txt: 32 new statements that name an edition. None wrong. Two flags, 11:8 and 14:14, are false alarms: the row itself says
  which word is second, or missing.
- paragraph_statements.txt: 12 new statements about paragraph marks. None wrong.
- ch_new.txt: 43 sentences with a church, school or teacher word before and after. None is new.
- changed_sentences.txt: every changed sentence beside its old one. All were read. The word lists show as lists of numbers.
- The plan names every reading that the rows now call divided and credit to it (book_strategy_Mark.md, lines 207, 209 and 400).

Limit: these checks test what a row says about the text. Whether the text supports a boundary is for the confirm reader.
