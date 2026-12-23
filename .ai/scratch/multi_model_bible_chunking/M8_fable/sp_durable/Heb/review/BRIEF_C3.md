# Hebrews confirm read: lane C3 (execution 1)

LANE-MODEL: claude-sonnet-5-5

The rows of Hebrews were reviewed, and the wording of some was then changed. You judge the changed rows and their neighbours in their final form, against the text
itself. You did not write the rows or ask for the changes, and you are not told who did or why: judge only by the sources. A change that was asked
for can still be wrong, and you should say so when it is. Work to the highest standard you have.

## E-19: paths and folders

- Your OUT directory is `C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_rev\lane_C3`. It already exists. Write your deliverable to `C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_rev\lane_C3\confirm_C3.json` and working files to
  `C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_rev\lane_C3\work\`. Write nowhere else. Never run git, never write a receipt.
- Every path you may read is in the table under INPUTS. Open each by that exact path. No directory listing, no glob, no
  search of folders. The rows name other files of this campaign: do not open those. State in your final message that you ran none.
- Never open a session or agent transcript, an `.output` file or a compaction summary, even your own. If your context is
  compacted, re-read this whole brief first, then your own files under OUT, and go on from the last saved entry.
- Run Python with `python -B` and with `PYTHONDONTWRITEBYTECODE=1`, `PYTHONUTF8=1` set. Of the inputs you may run only
  `SP\Heb\lexical\lexical_layer.py`, its `verse` and `lemma` commands. Everything else is READ ONLY.
- SP is `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable`.

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_rev\lane_C3

## What you judge

The rows divide the letter into reading units, each verse of 1:1 to 13:25 in exactly one row. The Byzantine text (RP) is the primary
witness and SBLGNT the secondary one. You judge 45 rows, in 11 groups. 41 changes were made in 24 of them; no row was added, removed,
split, merged or moved.

## HOW YOU READ: this order, group by group

For each group NN from 01 to 11:

1. **Read `GNN_text.md` whole, with the Read tool.** It holds every verse of the group in RP, SBLGNT and WEB, each as running text, with the whole
   passage before the group and the whole passage after it. Read the Greek itself in both editions, and the English.
2. **Judge every edge from that text alone,** before you know what the row says for it. For each passage: does the thought turn where it
   opens, and is it finished where it closes? What in the Greek shows it (connective, address, change of subject, repeated word, quotation, the close of an argument)?
   Where else could the edge stand, and why is that better or worse? Do RP and SBLGNT differ in the first or last verse in a way that bears on it?
   Save this as `OUT\work\edges_GNN.json`: one entry per row, with `decision_id`, `opening` and `closing`, each
   `{"verdict": "right|close|wrong", "from_the_text": "<your reason, quoting the Greek words that show it>", "best_rival": "<the other place, or none>"}`.
   `close` means that the edge is defensible and another is nearly as good.
3. **Only then read `GNN_rows.md` whole, with the Read tool.** It holds each of those rows, every field as it now stands, and each change as
   before and after text. Judge every row and every change (below). Save `OUT\work\rows_GNN.json`. If the row's reasons change your
   judgement of an edge, keep the file from step 2 as it is, give the new judgement in this one, and say what changed your mind.
4. Go on to the next group.

**Your reading is measured.** When you finish, what your tools returned to you is compared with the packets piece by piece: the rows, the RP
text, the SBLGNT text and the English each on its own. If any of the four is under 99%, or if a group's rows were opened before its edges were saved, the record is refused.
What you write about your reading counts for nothing in this. So:
- Open each packet with the Read tool, by its exact path, with no offset and no limit. If a tool shows only part of a file, read the rest before you judge.
- A script may count and compare. It never takes the place of reading: do not print a packet through a filter, and do not judge a passage from a search result.
- Say "read" only of what was on your screen in full. If you did not read something, say so: that is a useful answer.
- If your context is compacted, re-read this brief, then go on with the first group that has no saved `rows_GNN.json`, from its text packet.

## What to check in each row

- **The whole row, as it now stands.** Is everything in it true to the verses you have just read? Does it agree with itself, and with its neighbours? Are the words it
  quotes in the verse it names, in the edition it names? Check counts and statements of what stands where by script.
- **Every change in it.** Is the new text true? Did it bring in anything false, or drop anything true that the row needs? If the old text was right
  and the new text is worse, the change was wrong. A statement about the strategy: read that line of the strategy. A word-meaning: the entry in the layer.
- **Its labels.** MEASURED: counted or compared in the files. EXTRACTED: copied from a file. REPORTED: a named source that can be opened says so.
  INFERRED: the writer's own reading of the text. ASSUMED: believed, with no source here. UNAVAILABLE: cannot be known from these files. No Old Testament text is
  here, so no source verse in the Old Testament can be MEASURED.
- **Its confidence word.** Does it fit how close you found the edges to be? Say so in the row's note if not.

Sort every fault by `kind`: `false` (a statement that the text or a file shows to be untrue), `label` (the statement stands but its evidence label is the
wrong one) or `wording` (true, but a reader would be misled). Do not ask for a change of taste, and do not pass a fault because it is small.

An edge you find **wrong** is the most important thing you can report: give the verse that shows it and the spans you would put there. It will be settled by a separate ruling,
not by you and not by the writer. Do not soften it, and do not go looking for one that the text does not show.

## Rules of use for the word evidence

- REPORTED: for the RP (Byzantine) text, each word's Strong's number, parse code, lemma and decode; for SBLGNT, each word's lemma, parse code and decode, except the vocative case of 9 words (ASSUMED).
- REPORTED: the lexicon entries (Abbott-Smith, TBESG, LSJ). What a lexicon says is that lexicon's claim, never a measurement, and a gloss is the named lexicon's, not the layer's. Period usage: LSJ only.
- MEASURED: the pairing of each word with its twin in the other edition (4796 pairs), and the RP text's New Testament concordance by Strong's number (first parse only).
- INFERRED: an SBLGNT word's Strong's number, and the entries and glosses reached through it; 1 RP decodes made by a suffix rule; 1467 Hebrew links made by a form; 67 LexicalIndex links (with their BDB entries) under a lettered Hebrew number. An INFERRED link may point a reader to an entry; alone it carries no boundary and no meaning claim.
- INFERRED: the attachment of 5 Abbott-Smith entries joined to a word by spelling alone (key K_AS_LEMMA_UNNUMBERED, link_tier INFERRED here). Their text is REPORTED; never cite the attachment as REPORTED.
- REPORTED: Hebrew links by a number that the lexicon itself names (1561). Where ambiguous_by_letter is true, the homonym is not chosen. An 'other_letter' entry (30 links) is not the lettered word's own entry.
- Each link's own tier, key and aug_relation fields are the authority over any summary sentence, this list included.
- Where the two editions parse an identical form differently, cite both parsings, say they disagree, and choose neither (19 pairs differ in case, gender or number and 0 more in person or mood; 1 of them rest on an ASSUMED SBLGNT vocative). Each is marked editions_parse_differently and listed in the header. Before a claim rests on a word's case, gender or number, read both. A different tense or voice label is the two schemes' naming, not a disagreement.
- A lemma that differs between the editions (159 pairs) is an editor's convention, never a textual difference.
- An INFERRED link, a contested number (34 SBLGNT words) or an UNRESOLVED field is never the word's meaning. Whoever chooses between contested candidates says the choice is their own reading.
- What the layer leaves undecoded stays undecoded: RP COND-K (1), RP HEB (3), RP N-APN-S (1).
- A concordance total belongs to one edition and is never 'the word's New Testament count'. Only RP's is given, as the RP text's. SBLGNT total unreliable: words linked only through the RP text are left out (36 rows of this book show it).
- For counts in this book use RP. Cite an SBLGNT count only where no contested words stand beside it (30 rows have them). Never conclude from counts that the two texts differ: compare the texts.
- Papyri, Moulton-Milligan and Old Testament usage counts are UNAVAILABLE. An absent Hebrew link does not mean 'no Hebrew background' (303 named items are unresolved).
- Look a word up with the layer's `verse` or `lemma` command and print only the lines you need.
- RP and SBLGNT carry their own marks. A sign in SBLGNT marks a place where editions vary, not a difference by itself.

## The book's own rules for a row

`book_strategy_Heb.md` is the strategy the rows were written under; its §6 and §8 are binding on them. One sentence of it is
out of date: §8 rule 10 calls every grammatical label INFERRED because no parsed text was staged. It was staged later. A label
copied from the parsed text is REPORTED. Nine rows open at a plan parent start and say so with its parent id: that form is
required, so it is not a fault. By the automated check, no row ends inside a WEB sentence.

## INPUTS (verify each sha256 before use; a mismatch is a hard stop)

| path | sha256 |
|---|---|
| `SP\Heb\review\Heb_rows.v3.jsonl` | `0802c0936c8821d4b8924785a934a42a41b9ce283ce18638f53fef9bda5b08a8` |
| `SP\Heb\review\changes_C3.v1.json` | `eec7ae7a9dfd959012fb88190ac90077cf9d94a88bb29bebf39872050f16e446` |
| `SP\Heb\review\packets_C3\G01_text.md` | `25782245f910783f470989a3f59da77bdf0bd79b810f68d6de7be442685d26d4` |
| `SP\Heb\review\packets_C3\G01_rows.md` | `bab122a4c0603cfb18024b54a5e097e4c8e3dbbca689c1fac4358e2e01956b59` |
| `SP\Heb\review\packets_C3\G02_text.md` | `75f859ccfbab065e2226ae3c197ffe99fe6001fb9ce0bfd73878180947fc97f9` |
| `SP\Heb\review\packets_C3\G02_rows.md` | `3cd4cb9c8f7ed0756f4ddb0165d4e8bcae16dfaa620363eac06486d5f44c52dd` |
| `SP\Heb\review\packets_C3\G03_text.md` | `3a5a5d771b0a2290be646a08f7b74545692fe80ad5a64405b0949f81a2d3455f` |
| `SP\Heb\review\packets_C3\G03_rows.md` | `21deae65b7dde3652c2e2b7769b166e8cc64658acfb1dc1418ecffc3051e6747` |
| `SP\Heb\review\packets_C3\G04_text.md` | `f877445f05c4f367c346ce22a4c4ab3623b52527f5b6ed1500fd894a5e2ee690` |
| `SP\Heb\review\packets_C3\G04_rows.md` | `62f2ef2dcb5491ca35079ffefea8232418676856052df3f56a3d2236c2632975` |
| `SP\Heb\review\packets_C3\G05_text.md` | `c355c460994f7475870287c4d85878c8e88bfbc923c5d2d4b872d8aa6761d9c5` |
| `SP\Heb\review\packets_C3\G05_rows.md` | `db874a952e32ed02b16b8b169edd93ec7e81b1baa12edb6f12db5ada6fcb9f00` |
| `SP\Heb\review\packets_C3\G06_text.md` | `638c5de334706e1a071755e037d6e899c490c14b702ad4ae8e0e0335689de243` |
| `SP\Heb\review\packets_C3\G06_rows.md` | `3e947d707b2cfd392e778fe95f0722d133cca61aec4eb4183ff451dc35ccfa0e` |
| `SP\Heb\review\packets_C3\G07_text.md` | `ce81032544832bc6f66c7dba03810a4bbab986605a7f7b7938d0210ea35462eb` |
| `SP\Heb\review\packets_C3\G07_rows.md` | `8d11d4777122406cafb375742f102ab83e848246f89a5c11b941af395b5bd244` |
| `SP\Heb\review\packets_C3\G08_text.md` | `87b4ffdef03e58b5d31c572bab13c263b986cb5c336cbed2b5861cf1a2d9c8e8` |
| `SP\Heb\review\packets_C3\G08_rows.md` | `baf9b1fae5e00e47f7602548848d0ea197bb96ee9538cd77f38d9386ad2fb922` |
| `SP\Heb\review\packets_C3\G09_text.md` | `3d2f270a0ea850f982f8d31a4da5ba73426ff2d52e333f99fac617578d68165d` |
| `SP\Heb\review\packets_C3\G09_rows.md` | `ddc9397aa1fead42ad0615588fbe711cc9e249bdac66f93a12dcdf16ea97570a` |
| `SP\Heb\review\packets_C3\G10_text.md` | `cfb232a55d1285a9126012e65244b7d50bf1f04fcacc37ef356706029e590a6d` |
| `SP\Heb\review\packets_C3\G10_rows.md` | `7cfaef4169bef03c183eaeaf2b2e1ac7863b43dd1d94fb8a2ff9d6ac08a5fd50` |
| `SP\Heb\review\packets_C3\G11_text.md` | `9b36d479d3f6550f541cdd1b36a9acf3ca6c3d225d22cf7eeffd22e5a733fcc5` |
| `SP\Heb\review\packets_C3\G11_rows.md` | `04dd455dc29a5bdd467c48e940a24db3ecc6fa1c0c205a5d26186d531e764ac3` |
| `SP\Heb\Heb_rp.txt` | `cb6f72f12f679352b26e883006f85c81b3716862abe7c79862642273e294e5de` |
| `SP\Heb\Heb_sbl.txt` | `ba30390e17c5cc6fabe15988fefcc51448dbaa5db1e4550ef666e4270edb9549` |
| `SP\Heb\Heb_web_clean.txt` | `17ab516dd5c533526ad698d0b4a188762bf53d027f13018dcb882ecceae29192` |
| `SP\Heb\pmarks_Heb.json` | `b1d6463b015c6891f4120e5faf591dd436259ff7ba72392816386fbea659cdd5` |
| `SP\Heb\heb_device_inventory.json` | `acd73b676f69ab2d9fa2ecb4f86fb33d75b63dc4dff4ef5fc7749f137d2bb8e4` |
| `SP\Heb\book_strategy_Heb.md` | `55e387f234b94b2e02aff8f2c9caf777b728fc8b19858959e03bc7b8135f09f3` |
| `SP\Heb\strategy_plan_Heb.json` | `a22a988aaa3cfbc3dd263003c12b862f86ee87a46bfc4a58009d05a95ae48197` |
| `SP\Heb\lexical\lexical_layer.py` | `ccbc3d5c8934bd92cc00d505f6653fc297009c2556464c30ff6260e225f0ca29` |
| `SP\Heb\lexical\MANIFEST.v1.json` | `45bd80b1f98d5b7ef93cba766a742e15130d4e55c81d89b53dba71a0990c370f` |
| `SP\Heb\lexical\heb_words.v1.jsonl` | `e19d7438a9133691b6f9c2955431900b968814b20315f4db05bf286e1d06dc36` |
| `SP\Heb\lexical\heb_lemmas.v1.jsonl` | `584806916ba810e834bdf0d722d7310acdeef0751d32c2f1b1a4e30c35bc741d` |

What each is for:
- `SP\Heb\review\Heb_rows.v3.jsonl`: the rows as they now stand, one JSON object per line; for scripts, since the packets hold the ones you judge
- `SP\Heb\review\changes_C3.v1.json`: for scripts: every change, the rows to judge, and the groups
- `SP\Heb\review\packets_C3\G01_text.md`: READ WHOLE with the Read tool, step 1
- `SP\Heb\review\packets_C3\G01_rows.md`: READ WHOLE with the Read tool, step 3, after that group's edges are saved
- `SP\Heb\review\packets_C3\G02_text.md`: READ WHOLE with the Read tool, step 1
- `SP\Heb\review\packets_C3\G02_rows.md`: READ WHOLE with the Read tool, step 3, after that group's edges are saved
- `SP\Heb\review\packets_C3\G03_text.md`: READ WHOLE with the Read tool, step 1
- `SP\Heb\review\packets_C3\G03_rows.md`: READ WHOLE with the Read tool, step 3, after that group's edges are saved
- `SP\Heb\review\packets_C3\G04_text.md`: READ WHOLE with the Read tool, step 1
- `SP\Heb\review\packets_C3\G04_rows.md`: READ WHOLE with the Read tool, step 3, after that group's edges are saved
- `SP\Heb\review\packets_C3\G05_text.md`: READ WHOLE with the Read tool, step 1
- `SP\Heb\review\packets_C3\G05_rows.md`: READ WHOLE with the Read tool, step 3, after that group's edges are saved
- `SP\Heb\review\packets_C3\G06_text.md`: READ WHOLE with the Read tool, step 1
- `SP\Heb\review\packets_C3\G06_rows.md`: READ WHOLE with the Read tool, step 3, after that group's edges are saved
- `SP\Heb\review\packets_C3\G07_text.md`: READ WHOLE with the Read tool, step 1
- `SP\Heb\review\packets_C3\G07_rows.md`: READ WHOLE with the Read tool, step 3, after that group's edges are saved
- `SP\Heb\review\packets_C3\G08_text.md`: READ WHOLE with the Read tool, step 1
- `SP\Heb\review\packets_C3\G08_rows.md`: READ WHOLE with the Read tool, step 3, after that group's edges are saved
- `SP\Heb\review\packets_C3\G09_text.md`: READ WHOLE with the Read tool, step 1
- `SP\Heb\review\packets_C3\G09_rows.md`: READ WHOLE with the Read tool, step 3, after that group's edges are saved
- `SP\Heb\review\packets_C3\G10_text.md`: READ WHOLE with the Read tool, step 1
- `SP\Heb\review\packets_C3\G10_rows.md`: READ WHOLE with the Read tool, step 3, after that group's edges are saved
- `SP\Heb\review\packets_C3\G11_text.md`: READ WHOLE with the Read tool, step 1
- `SP\Heb\review\packets_C3\G11_rows.md`: READ WHOLE with the Read tool, step 3, after that group's edges are saved
- `SP\Heb\Heb_rp.txt`: for scripts; the primary witness: verse, tab, text
- `SP\Heb\Heb_sbl.txt`: for scripts; the secondary witness
- `SP\Heb\Heb_web_clean.txt`: for scripts; the English (WEB)
- `SP\Heb\pmarks_Heb.json`: for scripts; paragraph marks, sign sites and difference verses
- `SP\Heb\heb_device_inventory.json`: for scripts; connectives, vocatives, formulas and quotations, by verse
- `SP\Heb\book_strategy_Heb.md`: READ its lines 165-170 (§6) and 190-206 (§8), and any other line only when a row you are judging cites it
- `SP\Heb\strategy_plan_Heb.json`: for scripts; the plan: parents and parts
- `SP\Heb\lexical\lexical_layer.py`: RUN in place, `--book Heb verse C.V` and `--book Heb lemma WORD` only; never `build` or `--selftest`
- `SP\Heb\lexical\MANIFEST.v1.json`: used by the layer; do not print
- `SP\Heb\lexical\heb_words.v1.jsonl`: used by the layer; do not print
- `SP\Heb\lexical\heb_lemmas.v1.jsonl`: used by the layer; do not print

## YOUR DELIVERABLE: `C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_rev\lane_C3\confirm_C3.json`

UTF-8, LF line ends, one JSON object, put together by script from your `edges_GNN.json` and `rows_GNN.json` files:

```
{"schema": "m8_heb_confirm.v2", "book": "Heb", "lane": "C3", "reviewer_model": "claude-sonnet-5-5",
 "rows_sha256": "0802c0936c8821d4b8924785a934a42a41b9ce283ce18638f53fef9bda5b08a8",
 "verdict": "pass|fail",
 "checked_decision_ids": ["<every id you judged>"],
 "changes": [{"change": 1, "decision_id": "...", "verdict": "right|wrong", "checked_against": "<file and place, or the script you ran>",
              "note": "<what you found; if wrong, the exact words at fault and the text you would put there>"}],
 "rows": [{"decision_id": "...", "span": "Heb.C.V-Heb.C.V", "verdict": "true|fault", "claims_checked": 0,
           "faults": [{"field": "...", "text": "<exact words>", "kind": "false|label|wording", "why": "...", "fix": "..."}],
           "edge_from_text": {"opening": {"verdict": "right|close|wrong", "from_the_text": "...", "best_rival": "..."}, "closing": {"verdict": "...", "from_the_text": "...", "best_rival": "..."}},
           "edges": "right|wrong", "edge_mind_changed": "<empty, or what in the row changed it>", "proposed": [], "note": "..."}],
 "open_end_rulings": [], "not_read": ["<anything you were given and did not read whole>"], "note": "<what you did not check, and anything a later reviewer should settle>"}
```

- One entry in `changes` per change, 41 in all, and one entry in `rows` per row, 45 in all, both in packet order. `edge_from_text` is copied unchanged from step 2.
- `edges` is `wrong` only if you hold that the edge should move; then `proposed` holds the spans you would put there. A close call that you would leave is `right`.
- `verdict` is `pass` only if every change is right, every row is true and every edge is right. Otherwise it is `fail`. A fail is a useful answer: do not soften it.
- In your notes write a verse as chapter, colon, verse; write a span as `Heb.C.V-Heb.C.V`.
- Before you finish, check by script that the counts are right, that every id is one of the listed ids, and that every text you quote as a fault stands in the
  field you name.

## YOUR FINAL MESSAGE

JSON only: `{"lane": "C3", "deliverable_sha256": "...", "verdict": "pass|fail", "changes_right": 0, "changes_wrong": ["..."],
"rows_true": 0, "rows_with_fault": ["..."], "edges_wrong": ["..."], "edges_close": ["..."], "not_read": ["..."], "not_checked": ["..."], "e19_selfreport": "..."}`.
Say plainly what you did not check.
