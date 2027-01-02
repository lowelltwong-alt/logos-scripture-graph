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
| SW-015 | Most working instructions did not carry the rule at the top | Fixed on 2027-01-02; files that can't change, or can't change alone, have a note that holds the rule |
| SW-016 | "Undecided" and similar words in notes on 163 passages | Fixed on 2027-01-02 |
| SW-017 | "Short story", "tale" and "etiology" as labels in helper files and scripts | Fixed on 2027-01-02 in 5 files; one bound file keeps the label and has a note beside it |
| SW-018 | Labels such as "story" and "frame narration" on 96 passages in 24 books | Fixed on 2027-01-02; there is now a fixed list of plain labels |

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

Some places keep such a word because it is right there, for example "myths" in 1 Timothy 1:4, which is Scripture's own word, or a sentence that refuses a theory. 78 such places are listed with a reason in `.ai/scratch/multi_model_bible_chunking/M8_fable/checks/scripture_wording_places.json`. The same file lists 82 places where a record keeps its own earlier wording as history.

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

On 2027-01-02 the labels in the three scripts were changed, and the research registry got a note beside it (see SW-017). The list of folders above did not name `M7_sol/`. It now has a `WORDING_NOTE.md` too (see SW-017).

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

## SW-015: instructions without the rule

This is a major issue. It was found on 2027-01-01. The rules page was made that day and `AGENTS.md` pointed to it, but most of our working instructions did not carry the rule. Of the 58 instruction files listed for this entry, only `AGENTS.md` named it. None of them had the full rule at the top. A helper who was given one of the others could write notes without ever seeing it. That left the way open for doubtful wording in our notes. We can't show that the missing rule caused any one of the sentences above.

What was done on 2027-01-02:

- The rule stands at the top of 58 instruction files: the entry pages, prompts, commands, skills, review and method briefs, and the rules for dividing the text. The text is the same in each, and is kept in `docs/bible-chunking-campaign/SCRIPTURE_IS_TRUE_RULE_TOP.md`.
- 10 more files and one folder can't change, because other records or tests name their exact bytes. Each of the folders they stand in has a note, `SCRIPTURE_IS_TRUE_READ_FIRST.md`, that holds the rule and says which files it governs.
- Six more files can't change alone. A shared register of decisions or lessons has to change together with them, or GitHub's check treats the change as a release, because of a word in the file's name. They have such a note too, in the same folder or in a folder above. That makes 10 notes in all.
- GitHub's check failed on the first version of this change, because six files may not change alone. They were taken out and have a note instead. No wording in our notes on passages, no division and no rating changed between the two versions.
- A new automatic check, `scripts/validate_scripture_rule_on_instructions.py`, fails when a listed file or note loses the rule, or when a new prompt, command or skill is added without it.

What remains:

- A helper who directly opens one of the files that have a note instead sees the rule only if the note is read too. For the three files about skills, that note stands in `pipelines/`, two or more folders above them.
- The messages sent to helpers in December 2026, and older versions of the instructions, are kept as they were. They don't carry the rule.
- The check proves that the rule is there. It can't prove that a helper obeyed it. New wording is still read for meaning.

The list of files is in `.ai/scratch/multi_model_bible_chunking/M8_fable/checks/scripture_rule_instructions.json`, and the receipt is `.ai/scratch/multi_model_bible_chunking/M8_fable/receipts/scripture_rule_T993_2027-01-02.json`.

## SW-016: "undecided" and similar words in our notes

Some notes said "undecided", "left open" or something similar where they left a point out, or where they did not choose between two or more readings. A few notes also set a critical theory about the date, author or meaning of a book beside Scripture's own word. A reader could take all this as doubt about Scripture itself. The project doesn't mean that. The notes now say what is meant, for example that the point is not discussed there or can be read in more than one way. For 12 passages in Isaiah and the Psalms, the new wording also names a place in the New Testament that speaks to the point. For 18 passages in Luke, "owner question" meant a question about our own grading method, and the notes now say so.

369 places were changed on 2027-01-02, for 163 passages: 168 in the passages' own notes, 180 in the shared lists, which partly repeat those notes, and 21 in planning notes. No verse, division or confidence label changes. Every old and new wording, with its place, is in `.ai/scratch/multi_model_bible_chunking/M8_fable/receipts/scripture_wording_T993_2027-01-02_LIST.md`. Other notes still use words such as "left open" or "open question". They were read and kept on purpose, for the reasons given below. Each look was a search for words, and the last one still found sentences that the earlier ones had missed. A sentence that says the same in other words may still have been missed.

The new wordings were read in two rounds. All the readers were AI helpers. In each round the reader had not written the wordings.

In the first round a second reader read 56 different wordings, each next to the old sentence and its passage. That reader accepted 35 as written, corrected 21, and proposed 49 further corrections of the same kind in other places. Another reader then read the finished list. The five notes named in that reader's findings were put right.

In the second round we searched the live notes for words such as "open", "unresolved" and "undecided", and read all 612 sentences found. Of these, 500 stay as they are. They speak of our own division, rating, method or records, or of an honest difference in manuscripts, hard words or faithful readers, or they use the word in its everyday sense. The other 112 were changed. A different reader then checked 116 wordings, accepted 101 and corrected 15. Of those 15 faults, one was serious: the new note on Acts 13:48 said that a point was not discussed, although the same note discusses it. That reader also named three more wordings, which stand in 10 places, and these were put right too.

After those two rounds we looked once more. We read 68 more sentences with similar wording and 71 places that speak of authorship, date, sources or critical theories, and then searched the notes for more of the same kind. We put right 8 notes with similar wording, in 15 places, and 12 notes that set a critical theory about date, author or meaning beside Scripture's own word, or left such a question without an answer, in 25 places. Where Scripture itself speaks to the point, these notes now give its word first. Where such a theory is still named, they say that it decides nothing, or that it is only reported and not relied on. The notes on two passages from the earlier rounds were also improved. A different reader then checked these last wordings, notes and public sentences, accepted 26 and corrected 9.

## SW-017: "short story" and "tale" as labels in helper files and scripts

This is a major issue. It was found on 2027-01-02. Some of our own helper files and scripts gave true accounts a label that is used for made-up writing. Ruth was called a "short story", and the accounts in Daniel were called "court tales". A list for the Gospels said "miracle story". Two scripts used "etiology" for Esther 9, 1 Samuel 5-6 and 2 Kings 17. That word is often used for a story made up to explain a custom or a name. All these accounts are true.

Our automatic wording check did not find these labels, because it does not read these files. It also did not know the label "short story". SW-010 had already listed the three scripts and the research registry as holding "milder wordings", but we left them as they were. That was our mistake.

14 labels in 5 files were changed on 2027-01-02:

| File | About | Old | New |
|---|---|---|---|
| `.ai/control/bible_book_literature_prompt_hints.yaml` | Ruth | [short_story, dialogue, genealogy] | [narrative, dialogue, genealogy] |
| `docs/chunking/LITERARY_POLICIES.md` | the Gospels | parable, miracle story, discourse unit | parable, miracle account, discourse unit |
| `scripts/augment_sol_candidate_literary_metadata.py` | Ruth | short_story_with_dialogue_and_genealogy | narrative_with_dialogue_and_genealogy |
| `scripts/augment_sol_candidate_literary_metadata.py` | Daniel 1-6 | else "court_tale"), "Aramaic court tale or symbolic vision cycle" | else "court_narrative"), "Aramaic court account or symbolic vision cycle" |
| `scripts/augment_sol_candidate_literary_metadata.py` | Daniel 2 | Dan 2 dream report/interpreted court tale | Dan 2 dream report and its interpretation at court |
| `scripts/augment_sol_candidate_literary_metadata.py` | Esther 9 | Esth 9 festival etiology and chronology | Esth 9 account of how the feast began, and chronology |
| `scripts/refine_dan_2_7_aramaic_wave.py` | Daniel 2 | dream_report_and_court_tale | dream_report_and_court_narrative |
| `scripts/refine_dan_2_7_aramaic_wave.py` | Daniel 3 | court_tale_with_hymnic_insert | court_narrative_with_hymn |
| `scripts/refine_dan_2_7_aramaic_wave.py` | Daniel 5 | banquet_sign_and_judgment_tale | banquet_sign_and_judgment_narrative |
| `scripts/refine_dan_2_7_aramaic_wave.py` | Daniel 6 | court_plot_and_lions_tale | court_plot_and_lions_narrative |
| `scripts/refine_dan_2_7_aramaic_wave.py` | Daniel 2-7 | court-tale frames, dream reports, hymnic inserts, | court-narrative frames, dream reports, hymns, |
| `scripts/build_historical_books_candidate_chunks.py` | 1 Samuel 5-6 | etiological_narrative+ritual | narrative+ritual |
| `scripts/build_historical_books_candidate_chunks.py` | 2 Samuel 8-10 | royal_annals+court_story | royal_annals+court_narrative |
| `scripts/build_historical_books_candidate_chunks.py` | 2 Kings 17 | "deportation_formula","etiology"] | "deportation_formula","reason_for_exile"] |

The three scripts were written for an older trial. The passage files they wrote are in the older folder `.ai/scratch/multi_model_bible_chunking/M7_sol/`. 54 files there still use "tale" or "etiology" as labels, for example "court tale" for Daniel. They are kept as history. That folder had no note about this. On 2027-01-02 a note was added, `.ai/scratch/multi_model_bible_chunking/M7_sol/WORDING_NOTE.md`. It also says how to read the word "historicity" in 321 files there, which mostly say that they do not decide it, and the words "mythic" and "myth/history" in 36 files. Scripture is not myth. What Scripture tells as an event did happen.

What remains:

- `.ai/control/bible_wide_chunking_research_registry.yaml` still asks "How should court tales, visions, interpretation speeches, and time-symbol passages be separated?" Other records name the exact bytes of that file, so it can't change by itself. The note beside it, `.ai/control/SCRIPTURE_IS_TRUE_READ_FIRST.md`, says to read "court accounts". It should be corrected when those records are next renewed.
- `scripts/annotate_remaining_scaffold_review_holds.py` keeps the word "tale" in a list of words it searches for. It gives no passage that label.
- Older model folders, and the dated handoff and lesson of T521, keep their wording as history (see SW-010). Every folder of an earlier trial in which a search for these words found doubtful wording now has a note.

The new check `scripts/validate_scripture_rule_on_instructions.py` now also fails when one of these labels, or "legend", "myth", "folklore" or "fable", stands in a listed instruction file, a bound file, a note beside one, or one of the two planning files for kinds of writing. It allows only exact places that it names: a sentence that forbids the words, the name of the AI model Fable, and the one label above. With a capital, "Fable" is not caught outside the two planning files, because it is also that model's name.

## SW-018: labels for kinds of writing that did not fit Scripture

This is a major issue. It was found on 2027-01-02. For each passage we record what kind of writing it is. Until then there was no fixed list, and the labels were written freely. Some were borrowed from schools of study that doubt Scripture. The rule at the top of our instructions named only 14 labels as examples, and nothing checked whether a label was one of them.

The most common fault was the word "story". It stood in the labels of 38 passages, in one of them as "backstory". 36 of these passages tell of real events, such as the healing at the temple gate in Acts 3 and the raising of the synagogue ruler's daughter in Mark 5. These things happened. The other two passages hold what Jesus tells: the parable of the great supper (Luke 14:15-24), and the rich man and Lazarus (Luke 16:19-31), on which faithful readers differ whether it is a parable. Stronger words, such as "legend", stood in earlier labels and were taken out on 2027-01-01 (see SW-001). None was left. One label in 2 Samuel 14 said "fictional", for the words that Joab put in the woman's mouth. It now says just that.

On 2027-01-02 108 labels were changed, on 96 passages in 24 books:

| Word in the old label | Labels with the word | Not counted in a row above | Now | Why |
|---|---|---|---|---|
| story | 38 | 38 | account, miracle or the plain name of what is told | Many people hear "made up" in it |
| apocalyptic | 16 | 16 | prophecy, prophetic or vision | many use it for visions that they hold to be invented |
| epilogue | 18 | 18 | closing words or closing notice | it can hint at a second, later writer |
| frame, frame narration, motto / frame quotation, chronicle-frame, parable_with_frame | 14 | 9 | opening words, closing words, or a plain name for what stands there | it can hint that someone else put these lines around the text |
| pronouncement | 9 | 7 | saying of Jesus, or account with a saying of Jesus | it comes from a school that sorts the Gospels into fixed forms and often doubts them |
| appendix, insert | 6 | 6 | a plain name, such as closing oracle, report or entry | it can hint that the lines were added later |
| heroic | 3 | 3 | battle or mighty men | it belongs to made-up poems about heroes |
| midrash | 2 | 2 | exposition | many use it for a free retelling |
| wager | 2 | 2 | accusation | Satan accuses Job. The text shows no bet |
| epiphany | 2 | 2 | transfiguration | the text shows the Lord transfigured |
| editorial | 1 | 1 | opening words: the heading of the book | it takes it for granted that an editor added the line |
| composite, tradition, satire, fictional | 4 | 4 | a plain name for each | the reason stands with each label in the full list |

A label can hold more than one of these words. The third column counts each label once, so it adds up to 108. Four more labels, the last row of the table, were changed for reasons of their own, for example "the Jacob tradition" in Hosea 12, which is now "the Jacob account". Every old and new label is in `.ai/scratch/multi_model_bible_chunking/M8_fable/receipts/scripture_labels_T994_2027-01-02_LIST.md`, with the reason.

There is now a fixed list of 32 plain labels, [PLAIN_LABELS.md](PLAIN_LABELS.md). Each label is a word that Scripture uses, or a kind that the text plainly shows. The rule at the top of our instructions now points to it.

Do not use these words as a label for Scripture:

| Don't write | Write | Why |
|---|---|---|
| tale | account | It suggests something made up. |
| legend | account | It says the events grew in the telling. |
| myth | account | Scripture warns against myths (1 Timothy 1:4). Keep the word only when quoting Scripture. |
| saga | account or narrative | It treats the passage as old family lore. |
| etiology | account, then "gives the reason for the name" | It is often used to say the event was made up to explain a name or custom. |
| novella | narrative | It means a work of fiction. |
| court tale | account at the king's court | It files Daniel, Esther or Joseph with fiction. |
| short story | account | It means a work of fiction. |
| power story | miracle | The term is often used of wonders held to be invented. Acts 19:11 says God did these. |
| folklore | account | It says the people, not God, are the source. |
| epic | narrative, song or poem | It files the passage with legends of heroes. |
| story | account | Many hear "made up". Write "account" wherever the passage tells of something that happened. |
| fable | account (for Judges 9:7-15 write speech, or parable) | It says the events are made up. Keep only when quoting Scripture. |
| prophecy after the event (ex eventu) | prophecy | It denies that God told it beforehand. |
| pseudonymous, pseudepigraphal (of a Bible book) | name the writer Scripture gives | It says the name is false. |
| fictional | what the text says, such as "speech: the case Joab put in the woman's mouth" (2 Samuel 14:3) | It says the events are made up. |
| editorial, redactional | heading, explanation or the writer's note | They take it for granted that others changed the text afterwards. |

Where faithful readers differ, the label stays neutral and we say that they differ:

- Luke 16:19-31: the text does not call it a parable, and readers differ on whether it is one. The label is "teaching: Jesus tells of the rich man and Lazarus". All of it is true teaching from the Lord.
- Ecclesiastes 1:1-2 and 12:8-14: readers differ on whether the Preacher speaks of himself here or another inspired writer presents him. The labels are "opening words" and "closing words".
- Revelation: readers differ on when and how parts are fulfilled. The plain labels are "vision" and "prophecy".
- The new page names three more: the Song of Songs, the days of Genesis 1, and Jonah and Job.

What remains:

- A second AI model read every label change. No person outside the project has read them.
- The 66 books were searched for labels that can cast doubt, not for labels that are plain but missing from the list. Such labels may still stand.
- 18 of the 96 changed labels for the kind of writing don't use one of the 32 words on the list. A label counts as using a word of the list when that word, or its plural, stands anywhere in it; "prophetic" alone does not count. Those 18 labels describe what stands there, for example "opening words", "closing words" or "taunt". The other 12 changed labels are short names of a second kind, such as "closing_words", which the list does not cover.
- The planning notes and the dated completion receipts of Ecclesiastes and Revelation keep the old unit labels "frame_narration" and "epilogue_exchange". New work uses the new list.
- The automatic wording check does not look for the word "story", because the word also has an everyday sense. A reader has to catch it in a new label.

Two places were taken off the list of exceptions for the wording check, because the label "fictional" is gone. 78 exceptions remain.

## The automatic check

`scripts/validate_scripture_wording.py` runs with the repository's other checks. It reads the published passages, the shared lists, the planning notes, the word lists and the public pages, and it fails when it finds one of a long list of words and labels. It finds words, not meaning, so a reader from another AI model also checks new wording before it is published.

On 2027-01-02 eight rules were added to it for "later addition", "displaced" and "reconstructed" wording, with planted examples that it must catch and ordinary sentences that it must let pass. Two listed places in the Joshua planning note were taken off the list, because their sentences are reworded.

On 2027-01-02 a second check was added beside it, `scripts/validate_scripture_rule_on_instructions.py`. It checks that our working instructions carry the rule at the top, or have a note that holds it (see SW-015), and don't use labels such as "short story" for Scripture (see SW-017).
