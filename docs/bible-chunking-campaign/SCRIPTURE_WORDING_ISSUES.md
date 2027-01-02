# Wording that cast doubt on Scripture: public record

This project holds that the Bible is the word of God, entirely true, and the definition of truth. Any wording of ours that says or hints otherwise is treated as a **major issue**. Cases are recorded here. Entries stay after the fix.

The rules are in [SCRIPTURE_IS_TRUE_RULES.md](SCRIPTURE_IS_TRUE_RULES.md).

The campaign's records were written mainly by AI models made by Anthropic, the Claude family. For some of the wordings below, the model that wrote them is not recorded. "Fable" in this repository is the name of one of those models and says nothing about Scripture.

| Entry | What | Status |
|---|---|---|
| SW-001 | "Legend" and "mythic" used for biblical accounts | Fixed on 2027-01-01 |
| SW-002, SW-003, SW-004, SW-008 | More wordings of the same weight, found by a full search | Fixed on 2027-01-01 |
| SW-005, SW-006, SW-007 | Wordings of the same weight in old working records | Corrected by a note on 2027-01-01; the old files are kept unchanged |
| SW-009 | Milder wordings that can suggest doubt | Fixed on 2027-01-01 in the records in use |
| SW-010 | The same kinds of wording in old working records | Notes added on 2027-01-01; the old files are kept unchanged |
| SW-011 | Verses called a later addition, moved from their place, or remade | Fixed on 2027-01-02 |
| SW-012 | The same, in an earlier wording of Hosea 6:7-7:2 kept inside a passage in use | Fixed on 2027-01-02, with a note |
| SW-013 | The same, in three planning notes | Fixed on 2027-01-02 |
| SW-014 | The same, in old working records | Corrected by a note on 2027-01-02; the old files are kept unchanged |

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

## SW-002, SW-003, SW-004 and SW-008: fixed

All are treated as major. They were fixed on 2027-01-01 (T989).

| Entry | Where | Was | Now | What was wrong |
|---|---|---|---|---|
| SW-002 | M8-Isa-057 (Isaiah 16:13-14), the record and the shared lists | "a known redactional-layering question in the literature" | "is left open by this row; both verses present Yahweh's own words" | Treated two sayings that the text gives as Yahweh's own words as the work of later editors. The words also stood in the written reason for the confidence label. |
| SW-002 | the same | "carry distinct scribal or tradent hands" | "differ only in the time of speaking; both verses present Yahweh's own words, spoken at two times" | The same. |
| SW-003 | M8-Josh-152 (Joshua 4:9), one shared list | "two originally distinct stone-memorial traditions" "later conflated" | "the text tells of two sets of stones, one carried to the lodging place and one set up in the Jordan" | Suggested that one story was made out of two. |
| SW-003 | the same | "an unexplained doublet" | "two distinct memorials of the same crossing, and the text states no separate purpose for those in the Jordan" | "Doublet" means one story told twice. This stood in the written reason for the confidence label. |
| SW-004 | M8-Isa-124 (Isaiah 38:21-22), one shared list | "between First and Second Isaiah" | "between Isaiah 1-39 and Isaiah 40-66" | Took for granted the theory that a second author wrote Isaiah 40-66. |
| SW-008 | `config/ontology/evaluation/use_cases.yaml` | "mythic creatures" | "the great creatures named in Scripture" | Used for creatures that Scripture names. |

In Isaiah 16:13-14 and Joshua 4:9 such a wording stood in the written reason for the confidence label. In Isaiah 30:6-7 and 38:21-22 it stood in the note that asks for a specialist. For Isaiah 30:6-7 the old words were "might indicate compositional layering or redactional insertion", which suggested that a later editor put the verses there. They now read "affects where this unit should begin". All four are reworded. The four labels are unchanged for now. Fresh readers are to look at them again after January 4, 2027.

## SW-005, SW-006 and SW-007: corrected by a note

All are treated as major. They stand in old working records, which show what was done at the time and are not rewritten. A `WORDING_NOTE.md` file in each folder now says that the wording was wrong and what is right.

| Entry | Where | Our words | What is right |
|---|---|---|---|
| SW-005 | Daniel 11, a planning file and an older model's list | "an ex eventu historical survey in prophetic dress"; "a dating and prophecy-vs-vaticinium crux" | "Ex eventu" means written after the events. Daniel 11 is prophecy, given to Daniel before the events (Daniel 10:1, 14). |
| SW-006 | Jonah, a planning file | "historicity is a live divide" | The line reported how churches differ, but it left open whether Jonah is history. It is. Scripture gives Jonah as a real prophet (2 Kings 14:25), and Jesus speaks of Jonah and Nineveh as real (Matthew 12:39-41). |
| SW-007 | Planning notes of an older model folder for 1 and 2 Kings | "prophetic legend cycles" | The same word as SW-001. These are accounts of what the prophets said and did. |

## SW-009: milder wordings

The search also listed 379 different wordings in the published passages and lists (734 places) and 90 in planning and instruction files. Most are ordinary scholars' words, such as "tale", "etiology", "doublet" or "stands in tension with". They do not say the text is untrue, but a reader can take them that way.

On 2027-01-01 (T989) the wording was changed in 248 passages in 35 books, 14 planning notes and two word lists. This count includes the fixes above. Ten labels were renamed, for example "miracle_story" to "miracle_account". A few wordings that the search had missed were changed too. In the word list for outside evidence, the value "challenges" now records a person's claim with its source. It is never our finding that Scripture is untrue.

Every old and new wording is in `.ai/scratch/multi_model_bible_chunking/M8_fable/receipts/scripture_wording_T989_2027-01-01_LIST.md`. Claude Sonnet 5.6, which did not write the new wording, read the old and new wordings. What it questioned was changed or settled. No person has read them.

Some places keep such a word because it is right there, for example "myths" in 1 Timothy 1:4, which is Scripture's own word, or a sentence that refuses a theory. 80 such places are listed with a reason in `.ai/scratch/multi_model_bible_chunking/M8_fable/checks/scripture_wording_places.json`. The same file lists 82 places where a record keeps its own earlier wording as history.

## SW-010: old working records

Old working records, such as earlier reviews and model notes, hold the same kinds of wording. They show what was done at the time and are not rewritten. The search by word pattern finds them in 79 files. On 2027-01-01 a `WORDING_NOTE.md` file was added in these folders under `.ai/scratch/multi_model_bible_chunking/`:

- `M1_cursor/` (3 files)
- `M2_claude_sonnet5/` (6 files)
- `M3_claude_frontier/` (11 files)
- `M6_fable5/` (12 files)
- `M8_fable/reviews/` (14 files)
- `M8_fable/sp_durable/` (20 files)

These 13 other files hold a few milder wordings and have no note beside them:

- `.ai/context/agent_work/WHOLE_BIBLE_CHUNKING_RISK_ATLAS_PILOT.md`
- `.ai/context/recommendations/ADJUDICATION-orchestrator-skill-registry.md`
- `.ai/context/recommendations/CLAUDE-orchestrator-skill-registry-design.md`
- `.ai/control/bible_wide_chunking_research_registry.yaml`
- `.ai/handoffs/T521_literary_scaffold_audit/handoff.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/method_change_proposals.v1.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/model_quality_summary.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/retro_scans/2026-08-31_owner_warning/report.v1.json`
- `.digital-asset/lessons/t521_dan_2_7_aramaic_wave.yaml`
- `docs/architecture/RELATIONSHIP_TO_GOVERNANCE_REPO.md`
- `scripts/augment_sol_candidate_literary_metadata.py`
- `scripts/build_historical_books_candidate_chunks.py`
- `scripts/refine_dan_2_7_aramaic_wave.py`

## SW-011 to SW-014: "later addition" and "displaced"

These are major issues. They were found on 2027-01-01, after the full search described above. That search did not look for this family of words, and the automatic check did not know it either, so it passed them.

The notes said or hinted that some verses were added later, or had been moved from their proper place. Apart from the note on 1 Samuel 13:1, which cites a footnote about Greek manuscripts, none of them gave evidence from the Hebrew or Greek text. No division of a passage was decided by them. Where a note weighs another division, it now gives that division and the reasons in the text.

| Entry | Where | Was | Now | What was wrong |
|---|---|---|---|---|
| SW-011 | M8-Hos-043 (Hosea 6:7-7:7) | "may be an addition" | "At 6:11 Judah is addressed by name, as at 6:4" | Suggested, without evidence, that God's word to Judah was added later. |
| SW-011 | M8-Joel-012 (Joel 3:4-8) | "often judged a prose expansion" | "speaks here to Tyre, Sidon and all the regions of Philistia by name" | Repeated an unchecked opinion that these words of the LORD were added as the book grew. |
| SW-011 | M8-Ps-148 (Psalm 51:18-19) | "a later liturgical addition" | "David's prayer for himself can run straight on into his prayer for the city" | Left open that the end of David's psalm is not David's. |
| SW-011 | M8-Job-108 (Job 27:13-23) | "displaced Zophar material" | "both are Job's words under the heading at 27:1" | Named as the chief alternative that these words are not Job's, though the text gives them to Job. |
| SW-011 | M8-Job-128 (Job 31:38-40) | "displaced from its rhetorical position" | "the series of 'if' oaths resumes at 31:38" | Raised the idea that the verses had been moved, though it rejected it. |
| SW-011 | M8-Josh-049 (Joshua 8:30-35) | "chronologically displaced material" | "Joshua's altar on Mount Ebal is a new act at a new place" | Presented the order of the account as an open question. |
| SW-011 | M8-1Sam-067 (1 Samuel 13:1) | "a doubly reconstructed verse" | "two numerals are in question in this verse, not one" | Made a question about two numerals sound as if the verse had been made up again. |
| SW-011 | M8-2Sam-104 (2 Samuel 17:23) | "a deliberately displaced epilogue" | "its own epilogue" | Suggested that the notice does not stand in its own place. |
| SW-011 | M8-1Tim-020 (1 Timothy 6:17-19) | "displaced from 6:9-10" | "returns to the theme of riches in 6:9-10" | Suggested that Paul's words had been moved. |
| SW-012 | M8-Hos-017, kept inside M8-Hos-043 (Hosea 6:11) | "often judged an addition" | "At 6:11 Judah is addressed by name, as at 6:4" | The same as in the passage in use. A note beside it says that the sentence was replaced. |
| SW-013 | `book_strategy/Job.md` (Job 31:38-40) | "which some call 'misplaced'" | "read where it stands" | The same as in the passage it plans. |
| SW-013 | `book_strategy/Joel.md` (Joel 3:4-8) | "often read as a prose insertion" | "the LORD turns to Tyre and Sidon by name" | The same as in the passage it plans. |
| SW-013 | `book_strategy/Josh.md` (Joshua 8:30-35) | "the displaced-material hypothesis" | "The unit is kept where the received text places it" | The same as in the passage it plans. |
| SW-013 | `book_strategy/Josh.md` (Joshua 24:2-13) | "a source-critical framework" | "a reviewer who gives more weight to its topical joints" | The same as in the passage it plans. |

SW-014: all 1,342 readable files in the M8 folder were searched with the eight new rules. Eight old working records hold this kind of wording. They are kept unchanged, and each has a note in its folder. Five had no note before: two in `.ai/scratch/multi_model_bible_chunking/M8_fable/receipts/baselines/` and three in `.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/campaign/`, on Hosea 6:11, Job 27:13-23, Job 31:38-40 and Psalm 51:18-19. Three were in folders with a note, which now names them: `.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/campaign/hardness_batch_02.json` (Haggai 1:15 and John 1:1-18), `.ai/scratch/multi_model_bible_chunking/M8_fable/reviews/1Sam/review_packets.jsonl` (1 Samuel 13:1) and `.ai/scratch/multi_model_bible_chunking/M8_fable/reviews/Gen/review_packets.jsonl` (Genesis 11:1-9). Receipts that quote the old wording to show what was replaced are not counted.

The complete old and new texts are in `.ai/scratch/multi_model_bible_chunking/M8_fable/receipts/scripture_wording_T992_2027-01-02_LIST.md`.

What was not checked: some Greek and Dead Sea Scroll copies are said to place Joshua 8:30-35 elsewhere, and we have not compared them ourselves. At 1 Samuel 13:1 we rely on the footnote of the World English Bible for what the Greek manuscripts read. The new wordings were written by one AI model and read by another. No person has read them.

## The automatic check

`scripts/validate_scripture_wording.py` runs with the repository's other checks. It reads the published passages, the shared lists, the planning notes, the word lists and the public pages, and it fails when it finds one of a long list of words and labels. It finds words, not meaning, so a reader from another AI model also checks new wording before it is published.

On 2027-01-02 eight rules were added to it for "later addition", "displaced" and "reconstructed" wording, with planted examples that it must catch and ordinary sentences that it must let pass. Two listed places in the Joshua planning note were taken off the list, because their sentences are reworded.
