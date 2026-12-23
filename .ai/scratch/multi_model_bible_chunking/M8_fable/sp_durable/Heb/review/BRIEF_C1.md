# Hebrews confirm read: lane C1 (execution 1)

LANE-MODEL: claude-sonnet-5-5

The rows of Hebrews were reviewed, and their wording was then changed in one batch. You check that batch. You did not write
the rows or ask for the changes, and you are not told who did or why: judge each change only by the sources. A change that was asked
for can still be wrong, and you should say so when it is. Work to the highest standard you have.

## E-19: paths and folders

- Your OUT directory is `C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_rev\lane_C1`. It already exists. Write your deliverable to `C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_rev\lane_C1\confirm_C1.json` and working files to
  `C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_rev\lane_C1\work\`. Write nowhere else. Never run git, never write a receipt.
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
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_rev\lane_C1

## What you check

The rows divide the letter into reading units, each verse of 1:1 to 13:25 in exactly one row. The Byzantine text (RP) is the primary
witness and SBLGNT the secondary one. 32 changes were made in 24 rows. No row was added, removed, split, merged or moved.

1. **Every change** (32, in `changes_for_confirm.v1.json`, each with its text before and after). For each one:
   - Is the new text true? Check each statement in it against the file that can show it: a count or a shared run by script, a
     statement about the strategy by reading that line of the strategy, a word-meaning by the entry in the layer.
   - Did the change bring in anything false, or drop anything true that the row needs?
   - Was it needed? If the old text was right and the new text is worse, the change was wrong.
   - Is each claim's label right? MEASURED: counted or compared in the files. EXTRACTED: copied from a file. REPORTED: a named source
     that can be opened says so. INFERRED: the writer's own reading of the text. ASSUMED: believed, with no source here. UNAVAILABLE: cannot
     be known from these files. No Old Testament text is here, so no source verse in the Old Testament can be MEASURED.
2. **Every row in `rows_to_check`** (45: the changed rows and the row on each side of each). Read its verses in RP and SBLGNT and
   then the whole row, as it now stands. Is everything in it true, does it agree with itself after the change, and does it still agree
   with its neighbours? Check its quotations, counts and statements of what stands where by script where you can.
3. **The edges of those rows.** They were not changed. If you find one that the text itself shows to be wrong, say so, with the verse
   that shows it and the spans you would put there. It will be settled by a separate ruling, not by you and not by the writer.
4. **The same fault left behind.** For each kind of fault the changes seem to mend, search all 63 rows by script for the
   same thing unmended, and list what you find.

Do not ask for a change of taste. Do not pass a row you think is wrong because the fault is small. Print the rows a few at a time:
the rows file is 369 KB.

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
- The extract files hold every word of their verses in both editions and the lexicon entry of each. They are large: look
  words up by script and print only the lines you need. Never print a whole file.
- RP and SBLGNT carry their own marks. A sign in SBLGNT marks a place where editions vary, not a difference by itself.

## The book's own rules for a row

`book_strategy_Heb.md` is the strategy the rows were written under; its §6 and §8 are binding on them. One sentence of it is
out of date: §8 rule 10 calls every grammatical label INFERRED because no parsed text was staged. It was staged later. A label
copied from the parsed text is REPORTED. Nine rows open at a plan parent start and say so with its parent id: that form is
required, so it is not a fault. By the automated check, no row ends inside a WEB sentence.

## INPUTS (verify each sha256 before use; a mismatch is a hard stop)

| path | sha256 |
|---|---|
| `SP\Heb\review\Heb_rows.v2.jsonl` | `dcbf773589e6491b24de0b1814c64390c6484ba32c1277512eab19c2f1e496ba` |
| `SP\Heb\review\Heb_rows.v1.jsonl` | `d4022e5dbe1fb24764883a5b63ba37a2356222e17dd96d76e5cec20a24380cea` |
| `SP\Heb\review\changes_for_confirm.v1.json` | `6d8ccf75a5fa058fff43b6ae01ea050e2de8d3a9c72425a9eb5d4ec97c133054` |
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
| `C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb\review\extracts\rules_Heb.v1.json` | `83d052b142a092447eb915997bf4e4f840c3c4c63c52510c0f8e675c6e516b0e` |
| `C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb\review\extracts\Heb_extract_P1.v1.jsonl` | `a365a1199858a2159460e684ee9a03d6d2011994f422248082a63ec1aa20f961` |
| `C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb\review\extracts\Heb_extract_P2.v1.jsonl` | `58d295d37227f1db87f4b1cbb2d9a40f48fc1b279ca8eaedee59b69bc3d5888c` |
| `C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb\review\extracts\Heb_extract_P3.v1.jsonl` | `ec1c6d942dff405ac1978586707a48249982bf5f9db918338661adb3bc163421` |
| `C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb\review\extracts\Heb_extract_P4.v1.jsonl` | `6be817a2944518634e1245bf8c18d2b0ae7faa474fcf1e6c1d3705e7d4327b25` |
| `C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb\review\extracts\Heb_extract_P5.v1.jsonl` | `6236a65c5a8c9bbc4a89ffdfa86a4455ad6ffe4f540808c5098bcf84cfadd76b` |
| `C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb\review\extracts\Heb_extract_P6.v1.jsonl` | `93173a3e2cad9a754616f1f09d9d45cd585d3170d51d2563133dc08948a02b66` |
| `C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb\review\extracts\Heb_extract_P7.v1.jsonl` | `a12b6a26a4b587b13a86f6a4782c627c0fed0f066d5c870dd5d1d91777923deb` |
| `C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb\review\extracts\Heb_extract_P8.v1.jsonl` | `7cde6e2ed2c97f8c2e6bd4b5bee219ffc6c88b38c42de6c442d32520c7a37caf` |

What each is for:
- `SP\Heb\review\Heb_rows.v2.jsonl`: READ; the rows as they now stand, one JSON object per line
- `SP\Heb\review\Heb_rows.v1.jsonl`: READ; the rows before the changes
- `SP\Heb\review\changes_for_confirm.v1.json`: READ whole; every change, and the rows to check
- `SP\Heb\Heb_rp.txt`: READ; the primary witness: verse, tab, text
- `SP\Heb\Heb_sbl.txt`: READ; the secondary witness
- `SP\Heb\Heb_web_clean.txt`: READ; the English (WEB)
- `SP\Heb\pmarks_Heb.json`: READ by script; paragraph marks, sign sites and difference verses
- `SP\Heb\heb_device_inventory.json`: READ by script; connectives, vocatives, formulas and quotations, by verse
- `SP\Heb\book_strategy_Heb.md`: READ whole; the strategy the rows were written under
- `SP\Heb\strategy_plan_Heb.json`: READ by script; the plan: parents and parts
- `SP\Heb\lexical\lexical_layer.py`: RUN in place, `verse` and `lemma` only; never `build` or `--selftest`
- `SP\Heb\lexical\MANIFEST.v1.json`: used by the layer; do not print
- `SP\Heb\lexical\heb_words.v1.jsonl`: used by the layer; do not print
- `SP\Heb\lexical\heb_lemmas.v1.jsonl`: used by the layer; do not print
- `C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb\review\extracts\rules_Heb.v1.json`: the source of the rules above
- `C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb\review\extracts\Heb_extract_P1.v1.jsonl`: look up by script; every word of 1:1-2:18, three verses either side, and its lexicon entries
- `C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb\review\extracts\Heb_extract_P2.v1.jsonl`: look up by script; every word of 3:1-4:13, three verses either side, and its lexicon entries
- `C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb\review\extracts\Heb_extract_P3.v1.jsonl`: look up by script; every word of 4:14-7:10, three verses either side, and its lexicon entries
- `C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb\review\extracts\Heb_extract_P4.v1.jsonl`: look up by script; every word of 7:11-8:13, three verses either side, and its lexicon entries
- `C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb\review\extracts\Heb_extract_P5.v1.jsonl`: look up by script; every word of 9:1-10:18, three verses either side, and its lexicon entries
- `C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb\review\extracts\Heb_extract_P6.v1.jsonl`: look up by script; every word of 10:19-10:39, three verses either side, and its lexicon entries
- `C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb\review\extracts\Heb_extract_P7.v1.jsonl`: look up by script; every word of 11:1-12:13, three verses either side, and its lexicon entries
- `C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb\review\extracts\Heb_extract_P8.v1.jsonl`: look up by script; every word of 12:14-13:25, three verses either side, and its lexicon entries

## YOUR DELIVERABLE: `C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_rev\lane_C1\confirm_C1.json`

UTF-8, LF line ends, one JSON object:

```
{"schema": "m8_heb_confirm.v1", "book": "Heb", "lane": "C1", "reviewer_model": "claude-sonnet-5-5",
 "rows_sha256": "dcbf773589e6491b24de0b1814c64390c6484ba32c1277512eab19c2f1e496ba",
 "verdict": "pass|fail",
 "checked_decision_ids": ["<every id of rows_to_check that you checked>"],
 "changes": [{"change": 1, "decision_id": "...", "verdict": "right|wrong", "checked_against": "<file and place, or the script you ran>",
              "note": "<what you found; if wrong, the exact words at fault and the text you would put there>"}],
 "rows": [{"decision_id": "...", "span": "Heb.C.V-Heb.C.V", "verdict": "true|fault", "claims_checked": 0,
           "faults": [{"field": "...", "text": "<exact words>", "why": "...", "fix": "..."}], "edges": "right|wrong", "proposed": [], "note": "..."}],
 "left_behind": [{"decision_id": "...", "field": "...", "text": "<exact words>", "why": "..."}],
 "open_end_rulings": [], "note": "<what you did not check, and anything a later reviewer should settle>"}
```

- One entry in `changes` per change, 32 in all, and one entry in `rows` per row to check, 45 in all, both in order. Save after every
  ten entries, so that a stop loses little.
- `verdict` is `pass` only if every change is right, every row is true, every edge is right and nothing is left behind that is false. Otherwise it is
  `fail`. A fail is a useful answer: do not soften it.
- In your notes write a verse as chapter, colon, verse; write a span as `Heb.C.V-Heb.C.V`.
- Before you finish, check by script that the counts are right, that every id is one of the listed ids, and that every text you quote stands in the
  field you name.

## YOUR FINAL MESSAGE

JSON only: `{"lane": "C1", "deliverable_sha256": "...", "verdict": "pass|fail", "changes_right": 0, "changes_wrong": ["..."],
"rows_true": 0, "rows_with_fault": ["..."], "edges_wrong": ["..."], "left_behind": ["..."], "not_checked": ["..."], "e19_selfreport": "..."}`.
Say plainly what you did not check.
