# M8 lean per-book process (v1)

## Scripture is true: read this first

The Bible is the word of God. It is entirely true, and it defines what truth is. Let Scripture interpret Scripture before anything else. Study context, literary style, writer and audience to learn what a passage means, never to decide whether it is true.

- Never say or hint that Scripture is made up, mistaken, overstated or in doubt.
- Name a kind of writing with a plain label the text itself supports, such as account, prophecy, miracle, psalm, parable, genealogy, law or letter. The full list is `docs/bible-chunking-campaign/PLAIN_LABELS.md`. If no label fits, write "other:" and describe the passage plainly. A label names the kind of writing. It is never used to cast doubt on anything Scripture says happened. Never label Scripture a "story", and never use a label that makes it sound made up. The labels not to use are listed in `docs/bible-chunking-campaign/SCRIPTURE_WORDING_ISSUES.md`, entry SW-018.
- When a note leaves something out, write "not discussed here". Never call an event, a miracle or a prophecy an open question.
- A theory that starts by doubting Scripture decides nothing: no division, no label, no confidence level.
- State real manuscript differences, hard words and disagreements among faithful readers plainly. Claim no certainty we don't have.
- If you find wording, or an instruction, that breaks this rule, report it so that both can be fixed.
- Put this rule at the top of every instruction you give another helper.

The full rules are in `docs/bible-chunking-campaign/SCRIPTURE_IS_TRUE_RULES.md`.

Status: ACTIVE for every M8 book started after 2026-12-09 (first book: Romans).
Authority: owner decision, 2026-12-09, project thread "Speed up Bible chunking"
(chose "Lean M8 process"; priorities stated as excellent chunk quality and real progress,
moving fast while the owner is the sole contributor). Task: T680.

This file supersedes, for new books, the per-book review and close ladder built up in
`ORCHESTRATION_PLAYBOOK.v*.md`, `CAMPAIGN_CLOSE_GATE.v1.md` items 13-25,
`OWNER_EXECUTION_EFFICIENCY_2026-10-06.md` and `sp_durable/campaign/_close_book.py`.
Those files stay in place as history. Books already closed keep their records.
Nothing in this file changes `MASTER_CONTEXT.md`, the chunking principle in `CLAUDE.md`,
or the rule that chunks are derived candidates, not canonical truth.

## Why

Measured on 2026-12-09 from the repository:

- John took five weeks. Its 153 chunks were written in the first 12 days (Nov 4-16).
  The next three weeks went to 4 spot reviews, 4 controlling-ruling rounds, 7 fix-up rounds,
  3 boss audits and 2 merged close lanes, and added 641 files to the tree.
- In John, 1 Corinthians and Daniel, none of those 7-10 rounds moved a chunk boundary.
  Every change after the writer was to rationale wording or metadata.
- Independent review did move boundaries earlier. Draft spans replaced by close:
  Isaiah 6 of 225, Jeremiah 13 of 276, Song of Songs 6 of 41, Ezekiel 31 of 146.
  One independent full read is therefore kept.
- At the old pace (about one book a month) the remaining 37 books take about three years.

## The process for one book

1. **Raw-source check** (unchanged non-negotiable). Read `RAW_SOURCE_INVENTORY.md`, run
   `python scripts/scan_raw_sources.py` and `python scripts/validate_raw_coverage.py`.
   Write a one-page `book_strategy/<Book>.md`: units, known hard seams, versification zones.
2. **Writer.** One writer pass over the whole book (parallel parts are fine) following
   `BIBLE_CHUNKING_METHOD.v8.md`. Output: `sp_durable/<Book>/rows.jsonl`.
3. **Automated checks.** `python checks/lean_quality_check.py --book <Book>` on the draft
   (exact coverage, open sentence ends) plus the existing suite tools that apply to the book
   (quote fidelity, normalization, language zones). Fix every hard failure before review.
4. **One independent full-read review.** A reviewer from a different model than the writer
   reads every row against the source text and the chunking principle, and writes
   `sp_durable/<Book>/review.json` (format in `checks/lean_close_book.py`): a keep/change
   verdict for every row, and a ruling on every open sentence end the check reported.
   The review is blind to other reviews of the same book. It judges boundaries first;
   rationale wording only matters where it is wrong about the text.
5. **One fix pass and one confirm pass.** The writer applies the changes in one batch.
   A confirm reviewer (not the writer) checks every changed row and its neighbours on the
   final bytes and writes `sp_durable/<Book>/confirm.json`. If the confirm pass finds a
   boundary problem, repeat step 5 once; a second failure goes to the owner.
   Every change the review asks for is either made, or listed in the confirm record under
   `declined` with a reason. The closer refuses the book otherwise (T971).
6. **Close.** `python checks/lean_close_book.py --book <Book> --lane <A|B|desktop> --final ... --reviewed ...
   --review ... [--confirm ...] --next-book <Next> --close`. All gates are mechanical.
   First write the book's disputes record (owner decision 2026-12-14). `--draft-disputes`, with the same
   arguments, writes `sp_durable/<Book>/disputes.json` from the records on file: one entry for every change
   the review asked for, every point the readers differ on, every moved boundary and every row of low or
   medium_low confidence. Then state who ruled on each, what was decided and why. Where nobody recorded a
   position, write UNAVAILABLE; never guess it. The closer refuses the book without a complete record, and
   refuses a ruling whose reason is under 12 words, names no verse or repeats another entry's. That is only
   a minimum: the reason must be true of this passage and say what defeats the rival boundary.
   Commit the book in one commit with the chunks, the review, the confirm record, the disputes record
   and the receipt.

Cosmetic rationale polish never blocks a close. A row whose wording is wrong about the
source text is a real defect and is fixed in step 5.

## Two parallel lanes (owner decision 2026-12-09)

The owner chose to run two chunkers at once. The lane lists live in `checks/lean_close_book.py` (`LANES`).

- **Lane A (Greek letters):** Rom, 2Cor, Gal, Eph, Phil, Col, 1Thess, 2Thess, 1Tim, 2Tim,
  Titus, Phlm, Jas, 1Pet, 2Pet, 1John, 2John, 3John, Jude (19 books).
- **Lane B (Minor Prophets):** Hos, Joel, Amos, Obad, Jonah, Mic, Nah, Hab, Zeph, Hag,
  Zech, Mal (12 books).
- **Desktop track (owner decision 2026-12-09, T970):** Heb, Rev, Matt, Mark, Luke, Acts (6 books).
  These six were in the lanes until the owner moved them. The desktop M8 sessions were
  already chunking them in `C:/wt/logos-t423-m8-fable`, so running them in a lane too would chunk
  each book twice. Each one comes to `main` in its own `claude/` PR when it closes. The
  lanes must not start them (`DESKTOP_TRACK` in `checks/lean_close_book.py`).

Rules:

1. Each lane works one book at a time, in its list order, on its own branch
   `claude/m8-lane-<a|b>-<book>`, and opens one PR per book. A lane never edits another lane's
   `sp_durable/<Book>/` folder.
2. Each book still gets its own independent full-read reviewer whose model differs from that book's
   writer. The two lanes' writers do not review their own lane's books.
3. Both lanes use the same `BIBLE_CHUNKING_METHOD.v8.md`. A method change proposed in one lane applies to
   both only after the next batch audit; until then, record it and keep going.
4. The batch audit runs after every five closed books counted across both lanes, and samples both lanes.
   It also compares the two lanes' typical chunk size and confidence spread so drift between writers shows early.
5. `marathon_progress.yaml` is the only shared file. After merging `main` into a lane branch, run
   `python checks/lean_close_book.py --refresh-progress`, which rebuilds it from `book_chunks/`, then commit.
6. `lean_close_book.py --lane A|B` refuses a book (or `--next-book`) that is not in that lane.
7. New task IDs for lane work: lane A uses T7xx, lane B uses T8xx, so the two lanes never pick the same ID.

## Batched every five books (not per book)

- **Rolling quality audit**: a fresh reviewer samples at least 10% of rows across the last
  five closed books (every open sentence end, every low-confidence row, plus a random
  sample) and records defects. A boundary defect rate above 2% in the sample sends that
  book back through steps 4-6.
- Difficulty atlas, method-change proposals, low-confidence register and frontier escalation
  queue: updated once per batch.
- The record of disputes is not batched. It was moved here on 2026-12-09, nothing checked it, and
  26 books closed without one. It is now part of every close (step 6).
- Public status refresh (README / campaign docs).

The first batch audit also covers the 29 books closed before this process, starting with
the unflagged open ends listed in `checks/lean_quality_baseline_2026-12-09.json`.

## Dropped

Per-book: multiple spot reviews, repeated controlling-ruling rounds, boss audits, dual
merged close lanes, per-book Fable end packet, hash-pinned brief contracts, execution-identity
receipts, capture index rows, `.pre_<hash>` backup copies (git keeps history), the
stop-and-clear cycle at every book boundary, and token/budget ledgers. A short
`sp_durable/<Book>/NOTES.md` replaces the cycle state file.

## When contributors join

This process assumes a single owner. When a second person starts committing to the campaign,
restore: a second blind full-read reviewer in step 4, owner sign-off before `--close`,
and pull-request review of each book commit. Record the switch in this file as v2.

## Expected pace (estimate, not a commitment)

Large books (Matthew, Luke, Acts, Romans, Hebrews, Revelation, Mark): about one week each.
Minor prophets and most epistles: about two to three days each. With one lane that is roughly
three to four months for the remaining 37 books; with two lanes, roughly two months. The old
pace was about three years.
