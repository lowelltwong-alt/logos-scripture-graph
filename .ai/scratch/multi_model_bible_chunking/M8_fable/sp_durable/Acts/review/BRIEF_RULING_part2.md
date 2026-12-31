# RULING BRIEF, SECOND SITTING: the question, the two cases and the rows (M8_fable, lean process, OW-49)

LANE-MODEL: claude-fable-5-2

Attempt `acts_ruling_a1`, execution `acts_ruling_a1#e1`. This brief continues the first one, whose rules on E-19, exact paths, governance, Python
and tools still bind you. Your `FIRST.json` is frozen: never change it.

The case does not say which division is in use now, who argued for which, or how many did. Do not look for it before your ruling is
written, and do not guess at it in your ruling.

**What is wanted.** One ruling on the seam the case names, on the evidence of the text. A close call is a fair answer: say how close, and
set the confidence to match.

**If your context is compacted:** first re-read the first brief and this one whole, by their exact paths, then the text file, then your
`FIRST.json`, then the case file, then `ANSWERS.json` and the rows file if `ANSWERS.json` is written. Nothing else may be used to rebuild.

**From this sitting on you may also RUN the word lookup** `bash C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Acts/writer_lanes/run_py.sh C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Acts/review/word_lookup.py C:/Users/lowel/AppData/Local/Temp/claude/s/390119292798/scratchpad/acts_rv/words_t`
with `verse 21:30`, `word G3014`, `parsed` or `rules` (run `rules` once, before your first claim about a word). Its rules bind you: a lexicon
entry is that lexicon's claim; a count belongs to one edition; where the editions are PARSED DIFFERENTLY, cite both and choose neither.
**Never open the data files behind it**; look words up. You may also read the three editions by script and import the loader, as pinned below.

## PINNED INPUTS FOR THIS SITTING

| input | sha256 |
|---|---|
| `SP\Acts\review\r1\ruling\RULING_case.md` | `1c5ef220451d9fecd205e847582cd500a4b965cf3e9b344b8be5665c1bc79d14` |
| `SP\Acts\review\r1\ruling\RULING_rows.md` | `5a5a7f34d09bfdea24ae84950a1897db8eceff172a03ffd3bffa6c0f95047fdd` |
| `SP\Acts\review\r1\ruling\todo.json` | `be460a7a5ad033d4f7748294f17b86f169fe41b5ba12da48ed1f8d00b7fb951c` |
| `SP\Acts\review\word_lookup.py` | `7f81233a308d8632e859c98d4e95227430d1101f944da1d0a76c95ed8364a4b9` |
| `SP\Acts\Acts_rp.txt` | `ec19d4afc3a3d5b0005afb97d8c3e0d36d25f12f4efa80d5034d5a33a50dbd82` |
| `SP\Acts\Acts_sbl.txt` | `8460ad4a9c9a79e5b68f5fad3b4a3eb961f5fc69fcc4c64f13b2d68911433528` |
| `SP\Acts\Acts_web_clean.txt` | `d7414d13711c5e00a98641491a0802c68c494c6108952864ec226ff8f436da3d` |
| `SP\Acts\tools\acts_lib.py` | `d0c992866785af40e750ee6c5179f91dd8ab7cc5842f995be326b2a0b9a0525c` |

How you may use each input:

- `SP\Acts\review\r1\ruling\RULING_case.md`: READ whole, in step 4. The seam, the case for a cut and for none.
- `SP\Acts\review\r1\ruling\RULING_rows.md`: READ whole, in step 6, after ANSWERS.json is written. The rows in full.
- `SP\Acts\review\r1\ruling\todo.json`: for assemble_ruling.py. The seam.
- `SP\Acts\review\word_lookup.py`: RUN as named above. The word lookup over the extracts listed after this table.
- `SP\Acts\Acts_rp.txt`: READ by script if needed. The RP text, verse by verse.
- `SP\Acts\Acts_sbl.txt`: READ by script if needed. The SBLGNT text.
- `SP\Acts\Acts_web_clean.txt`: READ by script if needed. The World English Bible.
- `SP\Acts\tools\acts_lib.py`: IMPORT if you need it. Loads the three texts.

The word extracts, outside SP. The lookup checks each digest when it opens the file:

| file in `C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_rv\words_t` | sha256 |
|---|---|
| `words.json` | `b138c9546ef9d7c804e1b431ba0dabd4fc548fd30a1a7550d2f929098a4d1302` |
| `T01_words.jsonl` | `75ca3905f9caf139f81eaf7f8ce9600d21348698c9881cfac73ae6d50289992a` |
| `T02_words.jsonl` | `c5c1e79ea1be5aeb9526cf3004bda41cd4ac5256e2b89eec521eb2fd1b0878ac` |
| `T03_words.jsonl` | `b38c111c4edc8d7c4f01231bd8ee7039f9d601abf5144869ffa4d19b50e53c28` |
| `T04_words.jsonl` | `35d433c3145a6351027cfef30569c7d261f7aa64b6808468d547a5eee86d438e` |
| `T05_words.jsonl` | `180a6dc15dbbf165065a3cdf51855866ed97d6337e8662c2e7468b71515abc29` |
| `T06_words.jsonl` | `51b3b879a526072629788999e37b12e4bdf1dfa43624b34734c74f0d140e90c7` |
| `T07_words.jsonl` | `590bdd071a4b84f9937fc3a41d31ef433740b5302bd23ce1f7f4391462f58388` |
| `T08_words.jsonl` | `162433c1c0217f95a1fb63677789a810548369a54af23a8c4ff0e951285a0be9` |
| `T09_words.jsonl` | `b72f0fedffba70e3e418eeaf31e5415dad84801f3ead4b2f3b9eac56ea61e83b` |
| `T10_words.jsonl` | `14eb4bd843ce1c55af20407bc35a1b62c8370f310e4bba6ef405da6b629c45ea` |
| `T11_words.jsonl` | `1c5ef8a78c8cd6b8992c402aadf5d71cdb895d2ea3d5f58b8803c4fc63796309` |
| `T12_words.jsonl` | `c9fcf4eb27a9c060a86308183eccbbbb105f8c02294308eb727321261dfbb939` |

## THE SECOND SITTING

4. **Read `RULING_case.md` whole.** It names the seam, gives the case for a cut and the case for none, the facts of the editions, and the
   places the arguments cite. Open the file itself, never a filtered or shortened copy. What your tools showed you is measured, separately
   for the case, the rows and each of the three texts, and a part-read is sent back.
5. **Rule on the seam**, and write `C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_rv\ruling\ANSWERS.json` as below. The edges the case names are not in dispute.
   - Weigh the signals the text itself gives, as in the first sitting. RP is primary; give the SBLGNT reading where it differs and the
     point rests on it.
   - Let Scripture interpret Scripture: where another verse of Acts shows how a word or a form works, use it, and say how alike the places
     really are.
   - Test each point of each case against its verses before you use it. If a point is false, or cites a place the wrong way, list it in
     `wrong_in_the_arguments`.
   - Say which rule on where a speech's frame and its unit begin you follow.
   - Where the evidence really is even, say so, still choose, and set the confidence to match.
   - If your first division differs from your ruling, say in `decided_by` or `still_open` what moved you.
   - If the text calls for a cut at another verse of the stretch, name it in `other_cuts_seen` with its reason. It is not ruled on here.
   - State no church's, school's or teacher's teaching.
6. **After `ANSWERS.json` is written, open `RULING_rows.md` and read it whole.** Write `C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_rv\ruling\AFTER_ROWS.json`: `{"ruling_changes": false,
   "why": "<one or two sentences>", "wrong_in_the_rows": [{"where": "<verses and field>", "what": "...", "should_say": "..."}]}`. If the
   rows give you a reason from the text that you had not weighed and it changes your ruling, set `ruling_changes` to true, say what
   changed it, and add `"new_rulings"` in the form of `rulings` below. Do not change `ANSWERS.json`. Both stay in the record.

## FINISH

Write `C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_rv\ruling\ANSWERS.json`:

```
{"rulings": [{"seam": "<the seam the case names>", "cut": true, "confidence": "high | medium | medium_low | low",
  "ruling_in_plain_words": "<four to eight plain sentences for a reader who is not a specialist: what was at stake, what each side
   said, what decided it. No seam numbers, no process words.>",
  "decided_by": "<the evidence that decided it, for a specialist>", "best_case_against": "<the strongest case for the other side>",
  "why_it_did_not_win": "...", "what_would_change_it": "...", "still_open": "<or: nothing>",
  "evidence": [{"claim": "<what it shows>", "ref": "C:V", "words": "<words copied from that verse in RP, SBL or WEB>"}],
  "wrong_in_the_arguments": [{"where": "<the case and the point's number>", "what": "...", "should_say": "..."}]}],
 "rule_followed": "<the rule on where a speech's frame and its unit begin, and how it applies here>", "other_cuts_seen": [{"seam": "C:V/C:V", "why": "..."}]}
```

Give three or more pieces of evidence. When `AFTER_ROWS.json` is written too, run, as one line with SP written out in full:
`bash C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Acts/writer_lanes/run_py.sh C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Acts/review/assemble_ruling.py --todo C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Acts/review/r1/ruling/todo.json --out-dir C:/Users/lowel/AppData/Local/Temp/claude/s/390119292798/scratchpad/acts_rv/ruling --model claude-fable-5-2 --step final`.
It checks the form, that `FIRST.json` is unchanged and that every quoted word stands in its verse, and writes `ruling.json`. If it refuses,
correct the file it names and run it again. Do not write or edit `ruling.json` by hand.

Budget: about 30 tool calls for this sitting.

## YOUR FINAL MESSAGE

Return JSON only:

```
{"attempt_id": "acts_ruling_a1", "sitting": 2, "rulings": [{"seam": "...", "cut": true, "confidence": "...", "one_line": "..."}],
 "first_division_matched_the_ruling": true, "changed_after_the_rows": false, "word_lookups": 0,
 "files_read_whole": {"RULING_case.md": "yes | no", "RULING_rows.md": "yes | no"}, "order_kept": "yes | no, and what was opened early",
 "ruling_sha256": "<sha256 of ruling.json, as the checker printed it>", "unresolved_uncertainty": [{"what": "...", "why_it_matters": "..."}],
 "not_checked": ["..."], "e19_selfreport": "ran no listing, no glob, no recursive search; read only the exact paths named",
 "limit": "one judge's reading, not independent proof"}
```
