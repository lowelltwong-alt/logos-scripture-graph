# rev_writer_tooling_w0a1_a1#e1 (claude-fable-5-2, blind Fable CHECKER by running, OW-42): check of lane W0
Verdict: **not_fit**, on the brief's rule that no DEFECT may stand. 10 DEFECT entries: 7 with an exact one-line correction (7 finds, all in `_validate_writer_part_rev.py`), 3 for the BOSS's judgement. Everything W0 reported re-ran as reported.
Inputs: the brief (371e5c98...) and the contract MATCH; all 55 pinned inputs MATCH; 42 mirrored byte-exact.
Harness (mirror, 1 run): 143 cases (107 must-fail, 36 must-pass), 0 failed. W0's counts agree.
My rows: 225 row files, 786 rows. Must-fail 128 of 128 failed on their arm; must-pass 82 of 82 passed; 15 probes, 10 of them unexpected.
Per arm, unexpected results: C11 1, C13 1, C6 2, C8 2, C12 1, C3 1, C5 2. Every other arm (SCHEMA, TILING, SEAMS, C1, C2, C4, C7, C9, C10, C14, C15, WRB, E-01, the T1B, T3B and FXB arms): none.
D1 (C5): an onset warrant quoting only clause words that RP's remainder also holds passes, in Greek and in English. D2 (C6): a sign verse at a row's first or last verse counts as listed by the row's own span field. D3 (C3): any later RP quotation in device_notes counts as the speaker's signal.
D4: FXB-F02 reads "extent not measured" as a denial, so a C11-compliant sentence with another book's chapter:verse is always RED. D5: "Inside" and "Mid-verse" at a sentence head fail T3B-4 (case). D6: a single-quoted WEB run passes C13 and needs no attribution line.
Judgement: D2b (any mention lists a sign verse), D7 (C12 passes on the word rival and the row's own first verse), D8 (W0's ngram7 BLOCKER confirmed on my own 14-row fixture: 11 of 29 offending grams are attribution-line grams; the template still says to cure every HARD failure).
Builder dry run, W1-W10: all ten clean. Per part: 0 placeholders; 34 of 34 pins equal disk and my brief's table; 19 bindings, each an exact line of its ruling; exactly the part's own departure entries (9 in all); §3, §5, §6 and §8 copies equal the strategy.
Refusals: Rom injected REFUSED (E-65); unknown placeholder REFUSED; ALL or --template without --dry-run REFUSED.
Real brief W6 (W0 built W5): built; equals its dry-run render; _brief_pin_check MATCH (34 pins); _launch_message_check REFUSED in the mirror on "ledger path to verify" only, MATCH when only the ledger path is re-pointed.
Receipts (scratch file in the mirror): launch and landing rows appended. Refused: wrong --expect-before (both scripts), a second launch, a second landing, a foreign attempt id, an unlaunched part, and a recorder beside a builder of other attempt ids or another OUT root.
Deviations (four as W0's or forced by the same cause, stated in the JSON): three unpinned-to-copy files copied byte-exact; one import stub; the re-pointed message for the receipt runs; scratch trees for the recorder guard.
Not verified: the corrections in a running validator (not run; each find is unique and the patched text parses); the port against Romans' files, which I did not read; an install into SP.
w0_check_w0a1.json sha256: df33f638f067d2ffacbb974bed58e62d95db83b652b84f6b6d108ae749e24128
E-19: I ran no listing and no glob, and tested no path for existence. The pinned tools I ran keep their own exists() and the pin guard its rglob.
