# Acts judge, seam 21:39/21:40 (rows 120 and 121): the papers and the scan

By the Acts session, 2026-12-21, 21:38Z. Built in scratch and not yet installed. Files: `C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_p0\judge\trial\` (folders `ruling\` and `show\`, plus `scan.json`, `scan_matt.json` and `scan_mark.txt`). The kit is in `...\acts_p0\judge\kit\Acts\`.

## Design (yours: Matthew's and Luke's judges, one judge in two sittings)

- **Sitting 1.** The judge's own division of **21:24-22:25**, from `RULING_text.md` (21:20-22:26, Greek in small letters, no rows) and `RULING_rules.md` (strategy §3 and §6). `FIRST.json` is frozen by `assemble_ruling.py --step first`, which takes `todo_first.json`. That file holds the stretch and nothing else. The first brief names no seam, no case and no rows file. It allows no word lookup and no whole edition, because both show the editions' capitals; they come with the second brief.
- **Sitting 2** (a continue message to the same agent, with its own brief and digest). It covers:
  - `RULING_case.md`: the seam, five points for a cut and five for none, unnamed and in no meaningful order. Every quotation in it is checked by script against its verse.
  - Facts: the RP and WEB paragraph marks, and the places of G2010 and G4377 counted in the word layer.
  - The places cited, given in full.
  - `ANSWERS.json`.
  - Then `RULING_rows.md`, which holds strategy §2 rule 4 verbatim without its source note, and rows 119-122. Then `AFTER_ROWS.json`.
  - `assemble_ruling.py --step final` refuses if `FIRST.json` changed after it was frozen, then writes `ruling.json`.
- I wrote the ten points myself. Read `ruling\RULING_case.md` (6 KB) if you want to check that they are fair.

## What the judge reads before its division

| Paper | Bytes |
|---|---|
| Launch message | 3,152 |
| First brief | 9,062 |
| Method lines 171-210 | 2,524 |
| RULING_rules.md | 12,926 |
| RULING_text.md (47 verses) | 31,511 |
| todo_first.json | 244 |
| Continuation contract | 2,387 |
| Ledger lines OW-48 and OW-49 | 6,910 |

## Scans (all three PASS)

1. **`scan_ruling_papers.py`** is new. It uses the functions of Acts' readers' scan and found **0 faults**.
   - No paper names a place inside 21:20-22:26, except the two bare ranges.
   - The brief, message and todo contain no seam written with a slash.
   - There is no context mark of the readers' kind, no count of rows or seams, no model name in the rules or the text, and none of the case's words.
   - The text file has 47 bare verse heads, each verse once and in order, with three texts under each.
   - The Greek is the edition letter for letter, only in small letters. This was checked against `acts_lib`, not against the builder.
   - The WEB is the edition except for opening marks left out at 22:6, 22:9, 22:12, 22:17 and 22:21. These are the same five places as the readers' REPEATS list.
   - **Ends, in verses from our nearest break:**

     | End | Verses |
     |---|---|
     | Shown verses, start | 3 |
     | Shown verses, end | 3 |
     | Stretch, start | 3 |
     | Stretch, end | 4 |

   - 7 of our breaks lie inside the stretch.
2. **Matthew's `check_not_shown_any_book.v2.py --small-letters`**, run with the brief and the message: PASS, 0 errors, 7 breaks to find.
3. **Mark's `shown_breaks_any_book.py`**, with the rules file also passed as a brief.
   - Context and pages show nothing.
   - The rules name 3 of our breaks elsewhere in the book: 2:47/3:1, 26:32/27:1 (by "27:1-28:16") and 28:16/28:17. All three are far from the stretch, and none is one of its 7.

**Listed but not refused:** the rules name 42 places outside the shown verses, for example 24:1-21, 27:1-44, 2:37-41 and 5:39/5:40. These are the strategy's own §3 and §6 lines about other places.

The text file says: "Divide 21:24-22:25 yourself ... The verses before and after are there for the context only. The stretch may begin or end in the middle of a unit." The brief says the judge is "the judge of one question about how a stretch of Acts is divided", without saying where.

## Mended while building

1. **Model names in the rules.** The strategy's rules carried two source notes naming the model that wrote them ("working answer, claude-opus-5-5, grader_fallback (OW-25); not Fable's ruling"). They are removed by script and marked `[source note left out]`, and the head of the file says so. Luke's rules have no such notes. The script refuses if the notes are not exactly the two it was written for.
2. **The apostrophe.** The builder had swapped the editions' apostrophe ʼ (U+02BC) for ’ (U+2019) in the verses, so 6 SBLGNT verses differed from the edition. The verses now keep the edition's own mark. The swap remains only inside the quotation matching.
3. **An over-broad guard.** A guard of mine refused a general sentence of the strategy ("a disputed passage is a disclosure object"). It now checks for terms that name the seam itself.

## Checker test

`fake_judge.py`: PASS, 13 of 13. Two good answers pass (no cut, and a cut, with their spans). Eleven broken answers are refused, among them a final step without a frozen first, and a `FIRST.json` changed after freezing.

## Next

1. Install the kit, create-only through the guard.
2. Rebuild the packet in M8 and compare it byte for byte with the trial.
3. Build the briefs, read usage, memory and disk, and run the gate last.
4. Launch Fable.

At 21:38Z memory was 5.1 GB and disk 4.3 GB.
