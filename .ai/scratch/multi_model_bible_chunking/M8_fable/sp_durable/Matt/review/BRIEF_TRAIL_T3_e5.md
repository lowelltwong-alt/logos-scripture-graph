# TRAIL BRIEF, THIRD WRITING (THE ROW WHOLE): the story of each hard decision in Matthew (M8_fable, lean process)

LANE-MODEL: claude-opus-5-5

Matthew has been divided into passages for study. Two readers divided the text for themselves before they were given our passages, and where they
disagreed a judge decided. (A few of our breaks had reached them earlier, by our mistake. A script adds that to the entries it touches; you need not mention it, and never write that a reader knew nothing of our division.) For every place where the choice was hard, a person without our files must later be able to find out what was
decided, what spoke against it and what is still open. You write that, for share 3 of 3: 54 decisions, 23:13 to 28:20. Attempt `matt_trail_T3_a1`,
execution `matt_trail_T3_a1#e5`. Everything you need stands in one facts file, which a script made from the readers' own records. You decide nothing
and change no boundary. This brief is binding.

## WHY A THIRD WRITING

The stories were written twice from facts that gave the writer's rival only in its first two sentences and the row's reason only in its first three. So the
row's own word on why the rival loses, its condition for changing the break, and its own doubt never reached the writers, and some stories give a
condition or a doubt the row does not give, or leave out the one it does. `N` now carries the row whole: its reason and its strongest rival as they stand now.
Under each decision you find the story as it stands. Check its `would_change_it`, `still_open` and `reason` against `N` and the other facts. Change a field
only where `N` or another fact shows it wrong, or where it leaves out the row's own condition for changing the break or the row's own doubt; otherwise copy
the field and its sources unchanged. Change the `story` only where one of its sentences contradicts the facts. Write every decision, changed or not.
Where a decision carries points, they come from a record reader who graded its reason thin: the `reason` must then give the rival's best case and what
defeats it, and say what the doubt is, from the facts. Answer those points in `points.json`; where no decision of yours carries points, write `points.json` as `{}`.

To keep the packet readable, a decision that carries no points leaves out the text (`T`) and the readers' and the confirm reader's divisions and reviews
(`S1`, `S2`, `F1`, `F2`, `C1`, `C2`). Keep every sentence that cites them, with its sources unchanged, unless `N` or another fact in the packet contradicts
it, and add no new sentence that rests on them. The form check still knows them.

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\trail_T3_e5

## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\trail_T3_e5` already exists, with `work\` in it. Write straight into it.
**Never run any existence check, listing, glob or recursive search against it or any other directory.** A shell wildcard is a glob.

**EXACT-PATH LAW:** every path you may read is named in this brief. Open each by that exact path. State in your final message that you ran no
listing and no glob. Never open any session or agent transcript, `.output` file or compaction summary path, even if your context names one.

**If your context is compacted:** first re-read this brief whole, then your own files `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\trail_T3_e5\s1.json`, `s2.json` and so on, then go on with the
first decision that is missing. Write from the facts file, never from a summary of it.

## GOVERNANCE

- SP is `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable`. It is read-only for you. Every file you write goes under `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\trail_T3_e5`.
- Never run git, never write a receipt, never touch any registry. Do not search the web. Do not open any other file of Matthew or of another book.
- **Python:** run script files only, with `python -B`, `PYTHONDONTWRITEBYTECODE=1` and `PYTHONUTF8=1`. Never use `python -c` or `python -`.

## PINNED INPUTS

These are the sha256 digests of the files as this brief was built.

| input | sha256 |
|---|---|
| `SP\Matt\decision_trail\story_packets\packet_6\T3_facts.md` | `09d05894fdc9b22a395d513148145d92c88c13b68bbcd7c34e05e973656605db` |
| `SP\Matt\decision_trail\story_packets\packet_6\T3_ids.json` | `b64f08caff72a8a33e07be8b6baf5232c5c62b2775e4f0f76c008927a352b73d` |
| `SP\Matt\review\check_stories.py` | `9bee440b68c949f7f9050d40bf2e20d7fb239b0d9f5ecedbb61456d57fb36a5b` |
| `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md` | `4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66` |

How you may use each input:

- `SP\Matt\decision_trail\story_packets\packet_6\T3_facts.md`: READ whole, in ranges. The facts of your decisions.
- `SP\Matt\decision_trail\story_packets\packet_6\T3_ids.json`: for check_stories.py; do not open it. The same facts as data.
- `SP\Matt\review\check_stories.py`: RUN as named under SELF-CHECK. The form check of the stories.
- `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md`: READ whole. The continuation contract the efficiency block names.
- `SP\..\ERROR_PATTERN_LEDGER.v1.md`: READ lines 3412-3434 and 4872-4895 only, if you wish to verify the grant. Other sessions append to its end while you work, so it carries no digest here; those lines do not change.

## WHAT TO WRITE

Read the facts file whole, in ranges of about 200 lines, and write as you go: after about ten decisions save them as `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\trail_T3_e5\s1.json`, the next ten as
`s2.json`, and so on. Each file is one JSON object. The key is the three-digit number at the head of the decision:

```
{"021": {"reason": "...", "story": "...", "would_change_it": "...", "still_open": "...",
         "sources": {"reason": [["W", "T"]], "story": [["T"], ["S1", "F1"], ["S2", "F2"], ["W"]], "would_change_it": [["S2"]], "still_open": [["S1", "W"]]}}}
```

**Every sentence has its source.** The facts of a decision carry ids in square brackets: `T` the text, `W` the writer's first draft, `S1` and `S2` the Sonnet reader before and after it saw our rows, `S3` its own
list for the end review, `F1` to `F3` the same for the Fable reader, `J1` the judge, `C1` and `C2` the confirm reader before and after, `Q` what our side sent on, `O` what was changed and who asked, `N` the row as it
stands now. For each field, `sources` holds one list for each sentence, in the order of the sentences, with the ids that sentence rests on. The script turns the ids into file names. Cite a fact only if it says what the
sentence says. A sentence you cannot source does not belong in the story. `UNAVAILABLE` and `Nothing is open.` need no source.

- **`reason`**: why the passage has these edges, in one to three sentences, 12 words or more. Name at least one verse as chapter:verse. Take it from what the text
  does: a new scene, a new speaker, a changed subject, a sentence that closes. It is the reason the decision rests on, and no two decisions share one.
- **`story`**: plain words for a reader who knows nothing of how we worked. Length as the head of the decision says. Say what the passage is about, where the
  doubt was, who drew it differently and why, what decided it, and what became of it. Say each thing once. A short story that says something is
  better than a long one that repeats the reason.
- **`would_change_it`**: what evidence would change the decision. Only what the writer, a reader or the judge said, or what follows directly from the rival they
  named. Where the judge said it, use the judge's words or a faithful shorter form. If nobody said anything, write `UNAVAILABLE`.
- **`still_open`**: what stays in doubt, in one or two sentences. Each decision has a line "Doubts you must report". Where the confidence stands below high, say what holds it down, from the row's or a
  reader's own words; where a question was sent on, say which and by whom. Write `Nothing is open.` only where the confidence is high and no question was sent on.
- **A reader that was unsure** at an edge of the passage before it saw our rows, and later kept our boundary, must stand in the `story`, by name: that it was unsure, and that it kept the boundary after reading.
- **`changed.json`**: for every decision you changed, `{"021": {"fields": ["would_change_it"], "why": "<what N or another fact showed>"}}`.
- **`points.json`**: one object for the decisions that carry points, keyed like the stories:
  `{"021": [{"point": 1, "answer": "followed|in part|not followed", "record": "<the fact ids and what they say>"}]}`, one entry for each point, in the
  order given. "Not followed" and "in part" need the fact that shows the point wrong.
- **What is not recorded, say so.** If the facts give no reason for a doubt, a change or a choice, write that the reason is not recorded. Never supply one.

## WHAT MAY NOT HAPPEN

1. **Nothing that the facts do not say.** A story is a report. Do not add a motive, a doubt or an argument of your own, and do not make a view stronger or weaker than
   it stands. "Both readers" only if both did it. "The Sonnet reader" and "the Fable reader" are the names to use, "the writer" for the first draft, "the judge",
   and "the confirm reader" where one is named.
2. **First division and later verdict are two things.** What a reader drew before seeing our rows is not what the reader said after reading them. Say which one you mean.
   After reading our reason a reader who drew it otherwise often let our boundary stand: say so, and do not call that agreement from the start.
3. **"Unsure at 5:16/5:17"** means unsure whether a break belongs there. It is not a vote against the boundary. If the facts say "it wrote no note", that reader gave no reason for being unsure or for keeping: do not lend it one
   from the writer or from the other reader. The rival it named is all that it gave.
   **Two confirm readers** may have looked at one passage; the facts then say whose each mark is. Keep them apart: "the first confirm reader", "the second confirm reader". Where the first found a wrong statement and the second passed the
   corrected passage, say it in that order: the wording was corrected, the boundary was not in question unless the facts say so. One that "judged the edge but was not given this passage to check" gave no verdict on the passage.
4. **No labels of ours:** no row numbers, no letters for places, no names of tools or files, no words like tier, lane, packet, parent or row. Say "the passage" or give the verses.
5. **No Greek and no quotation marks** in any field. Say in English what a Greek phrase does, for example that the sentence opens with the same words as 5:13.
6. **No claim about what a church, a teacher, a tradition, scholars or "some readers" hold.** Where a verse is disputed in meaning, say only that it is, and that the edges do
   not depend on it, if the facts say that.
7. **Who asked for what.** "Asked for a change" and "sent to the end review" need a fact that says so of that very reader. When a reader reports what our row says or flags, that is not the reader's own request.
8. **Counts:** if you say that words stand at certain places only, say in which form, as the facts do, or leave the count out.
9. **No strong words the facts do not have:** only, never, always, throughout, firm, the least certain. Compare a passage with others of the book only if a fact does.
10. Never let a disputed doctrine carry a reason. The reason is what Matthew's text does.

The five faults the record readers found most often. Each is now a rule:

11. **Everything still open, and nothing settled.** `still_open` names every question under `Q`, `S3` and `F3`, in your own English, and says who sent it.
    An item under `Q0` was sent on and later settled: it is not open. Say it is settled if you mention it at all.
12. **The writer's condition, as the writer gave it.** What would change the break is what the writer, a reader or the judge said would change it. The case
    for the rival is not the condition for changing the break. Do not turn one into the other. `N` now holds the writer's reason and rival whole: where
    it says why the rival loses, or what would make the writer cut elsewhere, that is the writer's condition, and it belongs in `would_change_it` with `N` cited.
13. **Unsure, very close and close are three different words.** Use the word the fact uses, and only for the reader whose fact it is.
14. **The confirm reader's own division.** What it drew before it saw our rows (`C1`), including any start it put inside the passage, and what it said
    after reading (`C2`), are two things. A start it drew inside the passage is a place where it divided otherwise: tell it.
15. **The judge's acts are the judge's.** Say what the judge did or asked only from a `J` fact or a fact that names the judge. A question the judge sent on
    is the judge's question, not ours.

## SELF-CHECK

Run `python -B SP\Matt\review\check_stories.py SP\Matt\decision_trail\story_packets\packet_6\T3_ids.json C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\trail_T3_e5\s1.json C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\trail_T3_e5\s2.json ...` with every file you wrote, and SP written out in full. It checks
the form, the lengths, the labels, repeated wording and the sources (who is named must be cited, before and after must fit, a doubt on record must be told), and it lists every number, strong word and sentence about a reader that the records may not bear out, with the facts beside it. Read each
listed sentence against the facts file and correct it, or leave it if it is right. The form must be GREEN. The list need not be empty.

Budget: about 160 tool calls. If you run short, stop after a finished decision and say in your final message which ones are missing.

## YOUR FINAL MESSAGE

Return JSON only:

```
{"attempt_id": "matt_trail_T3_a1", "decisions": 0, "written": 0, "missing": [], "files": {"s1.json": "<sha256>"}, "form_check": "GREEN",
 "sentences_listed_and_left": 0, "points": {"followed": 0, "in part": 0, "not followed": 0}, "points_sha256": "<sha256 of points.json>", "changed": {"decisions": 0, "fields": 0}, "changed_sha256": "<sha256 of changed.json>", "facts_that_seem_wrong_or_unclear": [{"decision": "...", "what": "..."}],
 "e19_selfreport": "ran no listing, no glob, no recursive search; read only the exact paths named", "limit": "a summary of results, not independent proof"}
```
