**Your role.** You write the part of the record of hard decisions that is still missing, and put the whole record into the form
that every book of the campaign uses. The book is closed and no passage changes. The owner made the record mandatory on
2026-12-14: the reasons must be "real and easy to find", "not thin check the box answers". A fresh reader who wrote nothing
will grade every entry against the files. An earlier reader of this book's record found four false entries of 28, each because a
sentence named the wrong person, or gave a best case that no file holds. Write nothing that you have not opened.

**What is there.** `Rom/deliverables/disputes/disputes_data.v1.jsonl` holds 28 full entries (45 hard passages) with stories that a
fresh reader has checked and corrected, and 37 short entries. The final rows, the two reviewers' findings, the rulings and the change logs
hold the rest. The form is `STANDARD_DRAFT.v1.md`; the exact tests are in `check_minimum_trail.py` (READ it: T3 to T7 and T9).

**Step 1. The list.** By script, with its rule in the generator: every passage that the check counts as hard (confidence low or medium_low; a
reviewer or ruling spoke of moving the boundary; the boundary moved; sent up). The check found 60. Add, each with its own reason in
`listed_because`: a passage whose boundary one voice called close or both readings good; a passage with a question about its
boundary that a ruling sent to the end review; a passage whose boundary rests on a word of step 3. Report the count.

**Step 2. The stories that are missing.** 15 of the 60 have only a short entry: W1-004, W1-008, W2-003, W2-007, W3-006, W3-012, W3-013, W4-001,
W4-008, W5-002, W5-004, W5-005, W5-009, W6-004 and W6-006 (final row ids). Begin with W1-008 (2:1-2:11), whose boundary moved. Write one for each, and for
any passage that step 1 adds and no full entry covers. Form: plain words for a reader who knows no Greek and has never seen this project; what was
at stake by verse, the case for each side, who decided and on what ground, what stays open. 4 to 8 sentences if the boundary was in
question, 1 to 8 if only the wording was. No row ids, lane names or tier words in a story. Translate any Greek word you need. If no one
questioned the boundary, say so, and tell the rival that the writer weighed and why it lost. Do not make a dispute where there was none.

**Step 3. Words that the two editions parse differently.** `Rom/decision_trail/parse_pairs_input.v1.json` lists 24, by script. For each, judge
`boundary_rests_on_it`: `YES: why` or `NO: why`, from the row that holds it and the row on its other side (open both; nine
stand in a first or last verse). The reason names the sign on which the boundary does rest. Keep every field of the pair.

**Step 4. The files.** One generator, data in, files out, no clock and no network:
- `disputes_authored.v1.json`: what you wrote by hand (stories, judgements of step 3, any ground you had to state), each with the files and places it rests on.
- `gen_disputes_rom.py`: reads the installed files by the paths they have under `SP\Rom` and the authored file beside it, writes the two files below; `--check` compares. It takes `--sp` and `--out`.
- `disputes.json`: `"schema": "m8_disputes.v1"`, `"book": "Rom"`, `"chunking_version": 1`, `rows_sha256`, `records` (the digests it read), `still_open` (the open questions in plain words), `entries` in the form of the standard, in the order of the letter.
- `greek_disagreements.v1.json`: `schema`, `book`, `rows_sha256`, `pairs`, `left_out` and a sentence on what was not compared.

**Rules for the entries.** One entry for each hard passage, with its `spans`. Where one story covers several passages, each entry
carries it, and its `ruling.reason` says what was decided for that passage: the check refuses a reason that two entries share. `positions`: at least two
voices, each with its model as ordered (writers and lens L1 claude-opus-5-5, lens L2 and the rulings claude-fable-5-2; say
"as ordered"). Where no reviewer questioned the boundary, the second position is the reviewer who read the row and raised nothing on
it: say exactly that. `evidence` is a path under `sp_durable` that holds the statement. `escalation`: who sent what up, or why it was not
sent. `would_change_it`: what the deciders said, or "UNAVAILABLE". Never write a likely reason where the files are silent. Where a
decision stood without a ruling on the boundary, `ruling.by` is the voice that did decide (the writer, kept by the part ruling), in those words.
`story_by` and `story_date` say who wrote it: the earlier lane for the checked stories, you for yours, 2026-12-14. Nothing may point into a temporary folder.

**Test before you report.** By your own script: every rule of T3 to T7 and T9 that can be tested on a copy; every span, verse and quotation
against the witness files; every `who` and `view` of your 15 against the file named. Plant five faults in a copy and show that your test
catches them. Re-read each of your stories against its sources once more at the end, sentence by sentence, and say in
`build_notes.json` what you corrected then.

**Deliverables, in OUT:** the four files above, `test_disputes_rom.py`, and `build_notes.json` (`attempt_id`, `execution_id`, `model`, `inputs_verified`,
`counts`, `stories_written` with the files each rests on, `corrected_on_rereading`, `tests_run`, `limits`).

Your `verdict` is `delivered` or `delivered_with_gaps`.
