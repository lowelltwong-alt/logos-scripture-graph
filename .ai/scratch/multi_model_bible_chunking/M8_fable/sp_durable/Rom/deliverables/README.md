# Atlas rows and sidecar for Romans (close-gate item 22)

Candidate-only, non-authorizing research. Nothing here merges into the shared atlas feed; merging is the owner's act,
and these tools never open the shared feed.

| file | what it is |
|---|---|
| `book_params.v1.json` | everything about the book: names, paths, digests, expected counts, word lists, id epochs |
| `gen_atlas_rows.py` | builds the two atlas files; holds no book name, path, digest or count |
| `atlas_candidate_feed_rows.jsonl` | one row per final row graded `low` or `medium_low`, in the 16 shared-feed fields |
| `Rom_atlas_dimensions.v1.jsonl` | a header, one `unit` per final row, one `open_question` per question, one `linkage` per pair |
| `gen_sidecars.py` | builds `../sidecar_src_rom.jsonl` and `Rom_sidecar_derivation.v1.jsonl` |
| `check_atlas_rows.py` | re-measures without importing a generator; writes `atlas_rows_check.v1.json` |

## Run

    python -B gen_atlas_rows.py   [--params F] [--book-root D] [--out-root D] [--check]
    python -B gen_sidecars.py     [--params F] [--book-root D] [--out-root D] [--check]
    python -B check_atlas_rows.py [--params F] [--book-root D] [--out-root D] [--check]

Both roots default to the parent of this directory. Run them in that order. `--check` rebuilds, compares bytes, writes
nothing and ends with `MATCH`. Every input is opened by a path the parameter file names and is refused if its digest
moved. There is no clock, no randomness and no directory scan.

## Read this before using a record

- **Measured, dependency and judged are separate blocks.** A judged value (`atlas_hardness`, a blast-radius class, a
  treatment statement) is assigned by a printed rule; no one re-read the passage to produce it. No packet rates risk, so
  `risk_rating` is left out and says so.
- **Row ids have epochs.** The first fix-up merged or split rows in W1, W3 and W9 and the parts were renumbered, so
  `W3-004` in a lens file, in a second ruling and in the final rows can be three different passages. Each packet carries
  an `epoch`, and ids are resolved by verses. Check E1 tests each assignment against the spans a packet writes beside
  its ids. Finding ids such as `L1-W3-004` are never read as row ids.
- **Contested** means that exactly one blind lane raised a defect on the unit. These lanes write findings, not a verdict
  per row, so the raw lane results are kept beside it.
- **Both faces of the seam** means presence of a counted device family at the last verse before and the first verse
  after. Presence is not strength. Edition paragraph marks are recorded apart and are not devices.
- **Answerable from the witnesses** (the two Greek witnesses and the English) is given only where a packet states a
  limit or the onset seam has devices on both faces. Elsewhere it is `left_out`.
- **A linkage is co-mention only.** It asserts no similarity. `named_as` shows the id or the seam that named each unit.
- **`real_distinction` rests on silence in most pairs**: the two rows are recorded differently and neither the
  whole-book ruling nor an open item names the pair as like. The `basis` field says so each time.
- **Questions whose `kind` is `end_review_entry_not_in_the_routed_list`** were listed for the end review by their author
  and are not in the routed items. They include the strategy's own open questions.

## A later book

Write a new `book_params.v1.json` and change no script. Fill in: names and output paths; `inputs` with digests;
`expected_counts` from that book's own bytes; `patterns` (row id, English verse markers, witness script); `id_epochs`,
one list of row files per numbering, and each packet's `epoch`; `devices` and `marks` keys of that book's inventory;
`treatment_ruling` (the whole-book ruling's passage on like rows, cut by exact markers); `named_divergences` (each with
an exact anchor in a packet); and the word lists. Then read every question filed `one_unit` or `several_units`, and
every feed sentence, before accepting the lists: both were corrected that way for this book.
