# M8 lean per-book process (v1)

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
6. **Close.** `python checks/lean_close_book.py --book <Book> --final ... --reviewed ...
   --review ... [--confirm ...] --next-book <Next> --close`. Six gates, all mechanical.
   Commit the book in one commit with the chunks, the review, the confirm record and the receipt.

Cosmetic rationale polish never blocks a close. A row whose wording is wrong about the
source text is a real defect and is fixed in step 5.

## Batched every five books (not per book)

- **Rolling quality audit**: a fresh reviewer samples at least 10% of rows across the last
  five closed books (every open sentence end, every low-confidence row, plus a random
  sample) and records defects. A boundary defect rate above 2% in the sample sends that
  book back through steps 4-6.
- Scholar-facing transparency record, difficulty atlas, method-change proposals,
  low-confidence register and frontier escalation queue: updated once per batch.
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
Minor prophets and most epistles: about two to three days each. That is roughly three to
four months for the remaining 37 books, compared with about three years at the old pace.
