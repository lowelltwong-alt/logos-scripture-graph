# Wording that cast doubt on Scripture: public record

This project holds that the Bible is the word of God, entirely true, and the definition of truth. Any wording of ours that says or hints otherwise is treated as a **major issue**. Cases are recorded here. SW-001 is given in full. SW-002 to SW-010 are summaries until they are settled, and each will then show its old and new wording. Entries stay after the fix.

The rules are in [SCRIPTURE_IS_TRUE_RULES.md](SCRIPTURE_IS_TRUE_RULES.md).

The campaign's records were written mainly by AI models made by Anthropic, the Claude family. For some of the wordings below, the model that wrote them is not recorded. "Fable" in this repository is the name of one of those models and says nothing about Scripture.

| Entry | What | Status |
|---|---|---|
| SW-001 | "Legend" and "mythic" used for biblical accounts | Fixed on 2027-01-01 |
| SW-002 to SW-008 | More wordings of the same weight, found by a full search | Found, not yet fixed |
| SW-009 | Milder wordings that can suggest doubt | Found, not yet fixed |
| SW-010 | The same kinds of wording in old working records | Found, records kept as they were |

## SW-001: "legend" and "mythic" used for biblical accounts

- **Found:** 2027-01-01, after the owner asked for disputed passages to be guarded against theories that doubt Scripture.
- **Severity:** major.
- **Where:** six passage records, their copies in the shared lists, and two planning notes.
- **What was wrong:** "Legend" is a label some Bible scholars use for stories about holy men. In plain English it suggests the account is not true. We have found no record of ours that concludes that, but the word should never have been used.
- **How it got in:** The planning notes for 1 and 2 Kings used "prophetic conflict legend" and "prophetic judgment legend", and listed them as sample labels for the writing models to follow. The same wording then appeared in the records. The campaign's model list names Claude Fable 5 as the planning model, and the 2 Kings note says Claude Sonnet models drafted its records from the plan. How the words got into the Ezekiel and Job records is not recorded.
- **Why it was missed:** later reviews checked divisions, verses and evidence. None was asked whether our own words cast doubt on the text. Reviewers had flagged the Ezekiel wording before, and it was not fixed.
- **Effect on the divisions:** none. No division, verse or confidence label rests on these words.
- **Status:** fixed on 2027-01-01 (T988). Another AI model, which did not write the new wording, read every old and new wording first. Every changed field is in `receipts/scripture_wording_SW001_2027-01-01.json`.

| Record | Verses | Was | Now |
|---|---|---|---|
| M8-1Kgs-062 | 1 Kings 13:11-32 | The charge's forward look ends the legend | The charge's forward look ends the account |
| M8-1Kgs-063 | 1 Kings 13:33-34 | Attaching the coda to the old-prophet legend as its application | Attaching the coda to the account of the old prophet as its application |
| M8-1Kgs-063 | 1 Kings 13:33-34 | the register reverts from legend to the annalistic | the register returns from prophetic narrative to the annalistic |
| M8-2Kgs-002 | 2 Kings 1:2-16 | prophetic_judgment_legend | prophetic_judgment_narrative |
| M8-2Kgs-002 | 2 Kings 1:2-16 | starts the prophetic half of the legend at v.3 | starts the prophetic half of the account at v.3 |
| M8-2Kgs-002 | 2 Kings 1:2-16 | one legend's single escalation | one account's single escalation |
| M8-2Kgs-003 | 2 Kings 1:17-18 | split between the legend and the reign notice | split between the judgment account and the reign notice |
| M8-2Kgs-003 | 2 Kings 1:17-18 | Ending the judgment legend at v.17 | Ending the judgment account at v.17 |
| M8-2Kgs-003 | 2 Kings 1:17-18 | the closing convention, not the legend | the closing convention, not the account |
| M8-Ezek-034 | Ezekiel 14:12-23 | the shorter legendary-figure spelling against | the shorter written spelling against |
| M8-Job-034 | Job 9:5-13 | closes on the mythic image | closes on the poetic image |
| M8-Job-034 | Job 9:5-13 | mythic Rahab reference closing the unit | poetic Rahab reference closing the unit |

The planning notes now say "account" or "narrative" in the same places. Earlier wording stays visible in the repository's history.

## The full search

On 2027-01-01 an AI model searched the project's published records, labels, notes, prompts and data files for words that could suggest Scripture is untrue, invented or exaggerated. A second model read the serious and the milder finds again. The search looked for a long list of words. Doubt expressed without any of those words was only read for in a sample, so more cases may turn up. Some files were not searched, and older records were sorted by word pattern and not all read. No division was found that had been moved because of a theory that doubts Scripture.

## SW-002 to SW-008: found, not yet fixed

All are treated as major. New wording has been drafted for each and is waiting for the owner's decision.

| Entry | Where | Our words | What is wrong |
|---|---|---|---|
| SW-002 | M8-Isa-057 (Isaiah 16:13-14), the record and the shared lists | "a known redactional-layering question in the literature"; "distinct scribal or tradent hands" | Treats two sayings that the text gives as Yahweh's own words as the work of later editors. The words also stand in the written reason for the confidence label. |
| SW-003 | M8-Josh-152 (Joshua 4:9), one shared list | "two originally distinct stone-memorial traditions" "later conflated" | The text tells of two sets of stones. Our note suggests one story was made out of two. The quoted words stand in the note that asks for a specialist. The written reason for the confidence label calls the same stones an "unexplained doublet", meaning one story told twice. |
| SW-004 | M8-Isa-124 (Isaiah 38:21-22), one shared list | "between First and Second Isaiah" | Takes for granted the theory that a second author wrote Isaiah 40-66. |
| SW-005 | Daniel 11, a planning file and an older model's list | "an ex eventu historical survey in prophetic dress"; "a dating and prophecy-vs-vaticinium crux" | "Ex eventu" means written after the events. Daniel gives it as prophecy (Daniel 10:1, 14). |
| SW-006 | Jonah, a planning file | "historicity is a live divide" | Leaves open whether Jonah is history. Scripture gives Jonah as a real prophet (2 Kings 14:25), and Jesus speaks of Jonah and Nineveh as real (Matthew 12:39-41). |
| SW-007 | Planning notes of an older model folder for 1 and 2 Kings | "prophetic legend cycles" | The same word as SW-001. |
| SW-008 | `config/ontology/evaluation/use_cases.yaml` | "mythic creatures" | Used for creatures that Scripture names. |

## SW-009: milder wordings, not yet fixed

The search also listed 379 different wordings in the published passages and lists (734 places) and 90 in planning and instruction files. Most are ordinary scholars' words, such as "tale", "etiology", "doublet" or "stands in tension with". They do not say the text is untrue, but a reader can take them that way. New wording has been drafted for each and is waiting for the owner's decision.

## SW-010: old working records

Old working records, such as earlier reviews and model notes, hold the same kinds of wording. They show what was done at the time and are not rewritten. A note that points here is to be added instead.
