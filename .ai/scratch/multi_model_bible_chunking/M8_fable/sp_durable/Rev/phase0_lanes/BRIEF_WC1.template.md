# REVELATION CLOSE - LANE WC1: ONE BLIND CONFIRM OF A BYTE FIX IN TWO ROWS (Fable checker, OW-40, OW-42)

Attempt `rev_close_webfix_confirm_wc1_a1`. Two rows of Revelation's reviewed book had one field, `device_notes`, changed
by a byte fix. The rows are 20:11-20:15 (`W9-006`, line 83 of each book file) and 21:5-21:8 (`W9-008`, line 85). Both the
book before the fix and the book after it are pinned below. Under OW-40 a late byte fix gets ONE blind confirm lane, and under
OW-42 checkers are Fable. You are that lane. You see the rows and the witnesses; you are not told the reasons for the change.
Try to refute it.

Your method:
1. **The diff.** Read line 83 and line 85 of both book files. Measure, with a short script, every field that differs
   between the two versions of each row, and every other line that differs. List each changed span of text, with its old
   and new words, sliced by code.
2. **Each changed span against its witness.** Where new text quotes English words, slice that verse from the WEB file by
   chapter and verse. Are the quoted words exactly the WEB's words, in order, and is the cited verse the verse they stand
   in? Where new text gives Greek words, slice the cited verse from the RP file. Are the Greek words exactly RP's, letter
   and accent for accent?
3. **The quotation conventions.** The suite member pinned below, `check_web_quotes.py`, encodes the conventions. Copy the
   two book files into your mirror, run the member on each, and report its flags for lines 83 and 85: before and after.
   Read the member's code for what each flag means; do not take the meaning from this brief.
4. **Nothing else.** No word of either row outside the changed spans may differ, and no other row of the book.
5. **Per change:** give each changed row a verdict, `holds` or `refuted`, with what you measured. Then give one overall
   verdict, `CONFIRMED` (every change holds and nothing else changed) or `REFUTED`.

`SP` below is `{{SP}}`. `M8` is `{{M8}}`. Your output directory, `OUT`, is `{{OUT}}`.

{{EFFICIENCY}}

## Your authority, and what is not yours (OW-11, OW-36, OW-42)

You write in `OUT`, and nowhere else. You never:
- commit, push, merge, clean or prune;
- run git;
- write receipts or touch any registry;
- modify, re-serialise, re-generate or run any pinned file in SP.

Copy pinned files into `OUT\mirror\` and run tools only there. Set `PYTHONUTF8=1` for anything that prints Greek. Never
retype Greek or WEB text: slice it by code. Never print a whole book file: print the two lines' fields and short slices.

## Budget

About 25 tool calls.

## Pinned inputs

{{PINS}}

## Outputs: write early, rewrite at every stage (E-29), digest after the final write

1. **`OUT\final_message.md`**, at most 12 lines. Give the verdict, each row's verdict, and the member's flags before and
   after.
2. **`OUT\confirm_WC1.json`** with these keys:
   - `attempt_id`, `lane` ("WC1"), `model`, `book` ("Rev"), `step` ("the one blind confirm of a late byte fix, OW-40");
   - `rows_files`: a list of `{path, sha256}`, one for each book file as you measured it;
   - `diff`: `{listed, unlisted}`. `listed` is each changed span (row id, field, old, new). `unlisted` is every difference
     outside those spans: an empty list if there is none;
   - `per_change`: one entry per changed row, `{id, verses, verdict, measured}`, where `id` is `V6` for `W9-006` and `V7`
     for `W9-008`;
   - `member_flags`: the member's flags for lines 83 and 85, before and after;
   - `verdict`;
   - `unresolved_uncertainty` (a list; each item `{what, why_it_matters}`);
   - `what_i_did_not_check`.

## E-19

Never run any existence check, listing, glob or recursive search outside your mirror. Every path you need is written
here: open each by that exact path. State in your final message that you ran no listing and no glob outside your mirror.
