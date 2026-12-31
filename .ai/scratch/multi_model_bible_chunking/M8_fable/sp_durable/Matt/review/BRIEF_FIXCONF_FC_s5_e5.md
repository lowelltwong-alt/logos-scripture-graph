# Matthew: confirm the changed parts of the decision record, lane FC, sitting 5 of 5 (execution matt_fixconf_FC_a1#e5)

LANE-MODEL: claude-sonnet-5-6

Matthew was divided into 202 reading units, and for every hard decision a record was kept: who argued what, what was decided and why, and a short plain story
of it. Readers of that record found faults, and the session that ran the work (ORCH, an Opus model) then changed parts of it. You confirm two of those changed
parts, both fields of a unit. You did not write them. You are not told what was wrong before, what the old words were or why each part was changed: judge each part
only against the lines it rests on. A person who trusts a false record is worse off than one with no
record, so look for what is wrong and say it plainly. Work to the highest standard you have.

## E-19: paths and folders

- Your OUT directory is `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\fixconf_FC_s5_e5`. It already exists, and so does `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\fixconf_FC_s5_e5\work\`. Write your deliverable to `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\fixconf_FC_s5_e5\confirm_FC_s5.json` and working
  files (your notes, your own small scripts) to `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\fixconf_FC_s5_e5\work\`. Write nowhere else. Never run git, never write a receipt.
- Never run an existence check, a listing, a glob or a recursive search. Every path you need is written here; open each by that exact path.
- If your context is compacted, re-read this whole brief first, then your own files under OUT, and go on from the last saved item.
- Everything under SP is READ ONLY. You may run scripts of your own saved in `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\fixconf_FC_s5_e5\work\`.
- Budget: about 30 tool calls. Write your deliverable in as few writes as you can; save it midway only if your context runs low.

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\fixconf_FC_s5_e5

## How you read (a script measures it when you land)

1. Read each of these 1 files whole, once, with the Read tool, from its first line to its last, in this order. Do not skip a range and do not read part of a file:
   1. `SP\Matt\decision_trail\readers\fixconf\packets.s5.v1\sitting_5_part_1.md`
2. Do not filter, cut, sample or shorten them: no head, tail, cut, sed, grep or awk on them, no script of your own that prints part of them.
3. When you land, a script counts every line of 25 characters or more of these files in what your tool results showed you. Under 99% the sitting is refused whole and
   goes to another reader; nothing is patched by hand.
4. Where an item cannot be judged from its own lines, look it up in the files under INPUTS, after reading the part, in as few calls as you can (your own script may
   print the verses or marks you need from them).
5. Open no other file of this project. This reading counts only if you judged from your part and the files under INPUTS, and what you opened is measured.

## What each item is

Each item starts `### <id> | passage <number> | <where>`. NOW is the part as it stands in the record; WITNESS is the lines it rests on, taken by script from the filed files.
- **R** items: a field of a final unit (a row), whole. WITNESS is the RP, SBLGNT and WEB lines of the verses it names (at most ten verses). Is each statement of the field
  true of the text? A statement the verse lines cannot settle (an edition's paragraph marks) may be checked in the files under INPUTS; otherwise say `cannot_tell`.

## Verdicts

- `true`: NOW says only what WITNESS shows, and leaves out nothing in WITNESS that bears on the passage's decision.
- `false`: a statement in NOW is not borne out by WITNESS, or WITNESS contradicts it. Quote the exact words.
- `incomplete`: nothing false, but something in WITNESS that bears on the decision is left out. Say what.
- `cannot_tell`: neither WITNESS nor the files under INPUTS settle it. Say what is missing.

Do not ask for a change of taste in the writing. Do not pass a statement you think is wrong because it is small. Make no claim about what any church, tradition or group
holds unless a saved source in INPUTS says it.

## INPUTS (verify each sha256 before use; a mismatch is a hard stop)

| input | sha256 |
|---|---|
| `SP\Matt\decision_trail\readers\fixconf\packets.s5.v1\sitting_5_part_1.md` | `d3524d8a9d2822c9689508608f65e39e8a5ba897641dcd46c9f0e0357a73a9de` |
| `SP\Matt\Matt_rp.txt` | `50e87dd71b1e57f8e75d31f8371ef3f80abb5f06b8f6963627389da3aef058d5` |
| `SP\Matt\Matt_sbl.txt` | `b51e48969a81c1a56ffb3941f942077cae97a7df7b32dd5401782df4bdbea3ba` |
| `SP\Matt\Matt_web_clean.txt` | `0db80bcfa610432c6faa481e7a4d909b142597fb60ef10ce78bc7dc3d998059d` |
| `SP\Matt\pmarks_Matt.json` | `726fe68dd45ff6569276e5eb84cd8d33f555a4150a39f8db7e3c64641a2340fa` |
| `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md` | `4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66` |

What each is for (all READ ONLY):

- `SP\Matt\decision_trail\readers\fixconf\packets.s5.v1\sitting_5_part_1.md`: part 1 of your sitting: read it whole.
- `SP\Matt\Matt_rp.txt`: RP, the primary witness.
- `SP\Matt\Matt_sbl.txt`: SBLGNT.
- `SP\Matt\Matt_web_clean.txt`: the WEB, with its paragraph marks.
- `SP\Matt\pmarks_Matt.json`: where each edition begins a paragraph, taken by script from the editions.
- `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md`: the continuation contract.

`SP\..\ERROR_PATTERN_LEDGER.v1.md`: READ lines 3412-3434 and 4872-4895 only, if you wish to verify the grant. Other sessions append to its end while you work, so it carries no digest here; those lines do not change.

## YOUR DELIVERABLE: `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\fixconf_FC_s5_e5\confirm_FC_s5.json`

```
{"lane": "FC", "sitting": 5, "book": "Matt", "reviewer_model": "claude-sonnet-5-6", "parts_sha256": ["<as verified, in order>"],
 "items": [{"id": "<R001 ...>", "verdict": "true|false|incomplete|cannot_tell", "words": "<exact words of NOW at fault, or empty>", "why": "<what the witness or the file shows, with the place>"}],
 "verdict": "pass|fail", "note": "<what you did not check, and anything a later reader should know>"}
```

- One object in `items` for each of the 2 items of your parts, in the order printed: R003 to R005.
- `verdict` is `pass` only if every item is `true`.

## YOUR FINAL MESSAGE

JSON only: `{"lane": "FC", "sitting": 5, "deliverable_sha256": "...", "verdict": "pass|fail", "counts": {"true": 0, "false": 0, "incomplete": 0, "cannot_tell": 0},
"false": ["<ids>"], "incomplete": ["<ids>"], "cannot_tell": ["<ids>"], "e19_selfreport": "<say that you ran no listing and no glob>", "limit": "a summary of results, not independent proof"}`
