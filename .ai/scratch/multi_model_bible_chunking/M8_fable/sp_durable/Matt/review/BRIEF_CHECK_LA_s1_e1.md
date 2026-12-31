# Matthew: were 14 open questions really answered, lane LA, run matt_later_answers_LA_a1#e1

LANE-MODEL: claude-sonnet-5-6

Matthew is divided into reading units (now 202). While the division was being tested, blind readers wrote questions for a later review. Afterwards a round of corrections moved some of
the breaks. For 14 of those questions a script has now written a later answer into the record and changed the status from "open" to "settled_in_the_fix_pass". You did not write that
script. You read old and new for each and say whether the division as it stands now really answers the question that was asked. A question wrongly called settled is lost: nobody will look at
it again. A question that stays open only costs the later review a minute. So look for what is still unanswered and say it plainly. If a question is fully answered, say that just as plainly.
Work to the highest standard you have.

## E-19: paths and folders

- `SP` below means `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable`.
- Your OUT directory is `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\check_LA_s1_e1`. It already exists, and so does `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\check_LA_s1_e1\work\`. Write your deliverable to `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\check_LA_s1_e1\check_LA_s1.json`. Write nowhere else. Never run git, never write a receipt.
- Never run an existence check, a listing, a glob or a recursive search. Every path you need is written here; open each by that exact path.
- Everything under SP is READ ONLY.
- If your context is compacted, re-read this whole brief first, then go on.

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\check_LA_s1_e1

## Budget: 8 tool calls, one pass

Use one call to verify the digests of the parts, one to read each part whole (send these in the same message), one to write the deliverable and one to take its digest. Everything needed for
the judgment stands in the parts. Open no other file of this project: what you opened is measured.

## How you read (a script measures it when you land)

1. Read these files whole, once each, with the Read tool, from the first line to the last:
   1. `SP\Matt\decision_trail\readers\LA\packet\sitting_1_part_1.md`
   2. `SP\Matt\decision_trail\readers\LA\packet\sitting_1_part_2.md`
2. Do not filter, cut, sample or shorten them.
3. When you land, a script counts every line of 25 characters or more of the files in what your tool results showed you. Under 99% the run is refused whole and goes to another reader.

## What an item is

It starts `### <id> | <question id> | asked at <verse>`. QUESTION is the reader's own text, whole. DIVISION THEN and DIVISION NOW are the units over the same verses, before and after the
corrections. CORRECTION is the change that was made, with its reason and the strongest case against it. OLD RECORD and NEW RECORD show the two things that differ. After them stand the verses.

For each item answer two things, apart from each other.

**A. Is every statement of the new later answer true?** Check each break it says was removed or made, each passage it says stands there now, the batch and item it names, and what it says about
the question itself, against DIVISION THEN, DIVISION NOW, CORRECTION and QUESTION.

**B. Does the division as it stands now answer the question that was asked?** First write down everything the question asks or puts forward; some ask more than one thing. Then say for each
whether it is settled by the change.
- `yes`: the change decides everything the question asks. It need not decide it the way the reader proposed: a question of the form "one unit or two?" is answered once the units have been
  changed on that very point.
- `only_in_part`: the change decides some of it, and something the question asks is still undecided. Say exactly what is left.
- `no`: the change does not decide what is asked.

Whether you would have divided the text that way yourself is not asked. A remark that is only background to the question, and not a thing it asks, is not something left over; say so where you
meet one. Make no claim about what any church, tradition or group holds.

## INPUTS (verify each part's sha256 before use; a mismatch is a hard stop)

| input | sha256 |
|---|---|
| `SP\Matt\decision_trail\readers\LA\packet\sitting_1_part_1.md` | `4a1ca9b8f39f769134f9411f9292b8b1e9f6747a62e3fc58ae5da716e5bae139` |
| `SP\Matt\decision_trail\readers\LA\packet\sitting_1_part_2.md` | `60dce2c77298d28c72516a6e05cc5575d8ada2966a2758a899d2de162dc80c79` |
| `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md` | `4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66` |

What each is for (all READ ONLY):

- `SP\Matt\decision_trail\readers\LA\packet\sitting_1_part_1.md`: questions, old and new record, the division then and now, and the verses: read it whole.
- `SP\Matt\decision_trail\readers\LA\packet\sitting_1_part_2.md`: questions, old and new record, the division then and now, and the verses: read it whole.
- `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md`: the continuation contract; open it only if your context is compacted.

`SP\..\ERROR_PATTERN_LEDGER.v1.md`: lines 3412-3434 and 4872-4895 hold the grant; the check does not need them. Other sessions append to its end while you work, so it carries no digest here; those lines do not change.

## YOUR DELIVERABLE: `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\check_LA_s1_e1\check_LA_s1.json`

One entry for every item, L001 to L014, in order:

```
{"lane": "LA", "sitting": 1, "book": "Matt", "reviewer_model": "claude-sonnet-5-6", "parts_sha256": ["<as verified>"],
 "items": [{"id": "L001", "question_id": "<as printed>", "asked": ["<each thing the question asks, in a few words>"], "facts": "true|false", "words": "<exact words of the later answer at fault, or empty>",
            "answered": "yes|only_in_part|no", "left": "<what is still undecided, or empty>", "why": "<what the paper shows, with the verses>"}],
 "note": "<what you did not check, and anything a later reader should know>"}
```

## YOUR FINAL MESSAGE

JSON only: `{"lane": "LA", "sitting": 1, "deliverable_sha256": "...", "counts": {"yes": 0, "only_in_part": 0, "no": 0, "facts_false": 0},
"only_in_part": ["<ids>"], "no": ["<ids>"], "facts_false": ["<ids>"], "e19_selfreport": "<say that you ran no listing and no glob>", "limit": "a summary of results, not independent proof"}`
