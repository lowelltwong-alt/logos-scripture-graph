# Task Handoff

## Task

- task_id: T993
- title: M8: put the Scripture-is-true rule at the top of the working instructions, and check that it stays there
- phase: phase_4
- status: complete_pending_merge

## Agent

- agent_name: claude
- mode: build
- stage: final
- updated_at: 2027-01-02T15:00:16Z
- handoff_id: caa9f262e1a0be09

## Files read

- The instruction files, the records that name files by check code, the checks that read the list of changed files, the public wording record, the rules page and the repository's check list.

## Files changed

- `.ai/README.md`
- `.ai/audits/NO_CONTEXT_REVIEW_PROTOCOL.md`
- `.ai/control/METHODOLOGY_UPDATE_RULES.md`
- `.ai/control/PROJECT_CONTEXT.md`
- `.ai/control/PROJECT_STATUS.md`
- `.ai/control/SCRIPTURE_IS_TRUE_READ_FIRST.md`
- `.ai/control/bible_book_literature_prompt_hints.yaml`
- `.ai/control/handoff_ledger.jsonl`
- `.ai/control/roadmap_events.jsonl`
- `.ai/handoffs/AGENT_ROUTING_GUIDE.md`
- `.ai/handoffs/CONNECTION_DISCOVERY_AGENT.md`
- `.ai/handoffs/T993/handoff.md`
- `.ai/prompts/SCRIPTURE_IS_TRUE_READ_FIRST.md`
- `.ai/prompts/architecture_review_prompt.md`
- `.ai/prompts/chunking_review_prompt.md`
- `.ai/prompts/claude_weekly_architecture_chunking_audit_prompt.md`
- `.ai/prompts/codex_daily_prep_review_prompt.md`
- `.ai/prompts/multi_model_whole_bible_chunking_delta_compare_prompt.md`
- `.ai/prompts/multi_model_whole_bible_chunking_marathon_prompt.md`
- `.ai/prompts/multi_model_whole_bible_chunking_postfix_audit_prompt.md`
- `.ai/prompts/multi_model_whole_bible_chunking_redteam_premortem_prompt.md`
- `.ai/prompts/scratch_layer_claude_audit_prompt.md`
- `.ai/prompts/scratch_layer_codex_integrator_prompt.md`
- `.ai/prompts/scratch_layer_gemini_crosscheck_prompt.md`
- `.ai/prompts/scratch_layer_hostile_redteam_prompt.md`
- `.ai/prompts/t465_mark16_frontier_specialist_review_prompt.md`
- `.ai/prompts/t473_semantic_pilot_critic.md`
- `.ai/prompts/t473_semantic_pilot_proposer.md`
- `.ai/prompts/t475_independent_audit_prompt.md`
- `.ai/scratch/multi_model_bible_chunking/M7_sol/WORDING_NOTE.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/LEAN_BOOK_PROCESS.v1.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/METHOD_PROPOSER_BRIEF.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/ORCHESTRATION_PLAYBOOK.v7.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/RESUME_ADDENDUM_OW15_OW17.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/RESUME_PROMPT_CURRENT.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/SCRIPTURE_IS_TRUE_READ_FIRST.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/atlas_candidate_feed.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/1Chr/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/1Cor/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/1Pet/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/1Sam/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/2Cor/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Acts/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Dan/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Eccl/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Ezek/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Gen/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Hab/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Heb/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Hos/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Isa/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Jer/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Joel/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/John/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Jonah/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Josh/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Lam/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Luke/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Mark/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Matt/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Mic/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Obad/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Prov/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Ps/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Rev/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Song/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Zeph/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_strategy/Dan.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_strategy/Ezek.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_strategy/Jer.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_strategy/John.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_strategy/Josh.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_strategy/Mark.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_strategy/Matt.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_strategy/Rev.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/checks/scripture_rule_instructions.json`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/frontier_escalation_queue.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/low_confidence_register.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/receipts/scripture_rule_T993_2027-01-02.json`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/receipts/scripture_wording_T993_2027-01-02_LIST.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/campaign/HARDNESS_BATCH_BRIEF.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/campaign/SCRIPTURE_IS_TRUE_READ_FIRST.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/campaign/TOKEN_ECONOMY_HANDOFF_PROMPT.v1.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/campaign/disputes_tools/DISPUTES_FIX_BRIEF.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/campaign/disputes_tools/DISPUTES_WRITER_BRIEF.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/whole_bible_chunk_map.jsonl`
- `.ai/scratch/multi_model_bible_chunking/MARATHON_PLAYBOOK.md`
- `.ai/scratch/multi_model_bible_chunking/SCRIPTURE_IS_TRUE_READ_FIRST.md`
- `.ai/scratch/multi_model_bible_chunking/redteam/README.md`
- `.ai/tasks/T993.task.yaml`
- `.ai/workflows/chunking-skill-supply-chain.workflow.md`
- `.cursor/commands/chunking-preflight.md`
- `.cursor/commands/codex-prompt-pack-review.md`
- `.cursor/commands/codex-review-packet.md`
- `.cursor/commands/frontier-escalation-packet.md`
- `.cursor/commands/low-risk-chunking-candidate.md`
- `.cursor/commands/next-book-or-stop.md`
- `.cursor/commands/review-packet-batch.md`
- `.cursor/commands/verse-ledger-batch.md`
- `.cursor/rules/logos-scripture-low-risk-chunking.mdc`
- `.cursor/rules/logos-scripture-parallel-verse-research.mdc`
- `AGENTS.md`
- `CLAUDE.md`
- `HANDOFF_PROTOCOL.md`
- `ROADMAP_STATE.yaml`
- `SCRIPTURE_IS_TRUE_READ_FIRST.md`
- `config/agents/families/scripture-first-biblical-chunking/SCRIPTURE_IS_TRUE_READ_FIRST.md`
- `data/candidate/original_language_evidence/pilots/T1320_anchor_and_verify/calibration/briefs/greek.md`
- `data/candidate/original_language_evidence/pilots/T1320_anchor_and_verify/calibration/briefs/hebrew.md`
- `data/candidate/original_language_evidence/pilots/T1320_anchor_and_verify/tools/make_calibration_briefs.py`
- `data/candidate/source_catalog/master_download_list/CODEX_PROMPT.md`
- `data/candidate/source_catalog/master_download_list/GROK_PROMPT.md`
- `docs/bible-chunking-campaign/HARD_QUESTION_STANDARD.md`
- `docs/bible-chunking-campaign/SCRIPTURE_IS_TRUE_RULE_TOP.md`
- `docs/bible-chunking-campaign/SCRIPTURE_WORDING_ISSUES.md`
- `docs/chunking/CHUNKING_RULES.md`
- `docs/chunking/LITERARY_POLICIES.md`
- `docs/governance/SCRIPTURE_IS_TRUE_READ_FIRST.md`
- `docs/governance/T521_EXTERNAL_CONVERGENCE_HANDOFF_PROMPT.md`
- `docs/governance/WHOLE_BIBLE_B01_REPLAY_RUNBOOK.md`
- `docs/methodology/SCRIPTURE_IS_TRUE_READ_FIRST.md`
- `docs/patches/web_usfm_patch_2a/CODEX_PROMPT_PATCH_2A_WEB_USFM_FEATURE_EXTRACTION.txt`
- `pipelines/SCRIPTURE_IS_TRUE_READ_FIRST.md`
- `scripts/augment_sol_candidate_literary_metadata.py`
- `scripts/build_historical_books_candidate_chunks.py`
- `scripts/refine_dan_2_7_aramaic_wave.py`
- `scripts/validate_all.py`
- `scripts/validate_scripture_rule_on_instructions.py`
- `tests/test_validate_scripture_rule_on_instructions.py`

## Decisions made

- 58 instruction files now open with the same short rule: entry pages, prompts, commands, skills, review and method briefs, and the rules for dividing the text. Nothing else in those files changes, apart from two labels named below.
- 10 files and one folder can't change, because other records or tests name their exact bytes. A note beside them, `SCRIPTURE_IS_TRUE_READ_FIRST.md`, holds the rule and names them.
- Six more files can't change alone. A shared register of decisions or lessons has to change together with them, or GitHub's check treats the change as a release, because of a word in the file's name. They have such a note too, in the same folder or in a folder above. That makes 10 notes in all.
- GitHub's check failed on the first version of this change, because six files may not change alone. They were taken out and have a note instead. No wording in our notes on passages, no division and no rating changed between the two versions.
- A new check, `scripts/validate_scripture_rule_on_instructions.py`, fails when a listed file or note loses the rule, or when a new prompt, command or skill is added without it. It runs with the repository's other checks.
- The script that makes the two calibration briefs of T1320 now puts the rule first, so that it still makes exactly those two files. The readers of that finished trial were sent the briefs without the rule.
- 369 places in our notes that said "undecided", "not decided", "left open" or something similar, or that set a critical theory beside Scripture's own word, are reworded, for 163 passages. They now say what is meant, for example that the point is not discussed there or can be read in more than one way. For 12 passages in Isaiah and the Psalms, the new wording also names a place in the New Testament that speaks to the point.
- 14 labels in 5 files are replaced with plain ones (2 instruction files and three older scripts). They called Ruth a "short story" and the accounts in Daniel "court tales", or used "miracle story" or "etiology". These accounts are true. Our wording check had not found the labels, because it does not read those files. The new check now looks for them in the listed instructions.
- The older folder `M7_sol` still holds such labels in 54 files. They are kept as history, and a note, `.ai/scratch/multi_model_bible_chunking/M7_sol/WORDING_NOTE.md`, now says how to read them.
- The public record gets entries SW-015, SW-016 and SW-017 in `docs/bible-chunking-campaign/SCRIPTURE_WORDING_ISSUES.md`.
- No verse, division, confidence label or passage count changes.

## Validation run

- On a full copy of `main` at bbff2771c0c3 (which holds update T992) with this change: the new check read 68 instruction files and notes and found no fault. Its own 200 tests pass, including planted faults that it has to catch, such as a label "short story" or "court_tale" in an instruction.
- The stricter wording check on the same copy: no doubtful wording found outside the 162 listed places. No phrase of seven words newly stands in ten or more notes of one book, in any of the 66 books.
- Every one of the 58 instruction files was compared with its earlier text. Only the rule was added, apart from the reworded places and labels named above.
- The 369 reworded places stand in 295 rows and 8 planning notes. In each row only the named field differs. No verse range, division, confidence label or order changed.
- No test or check code depends on the old labels, or on the exact bytes of the files that held them, apart from the one file named above. Older model folders hold some of the same labels as history, and each of those folders has a note about it.
- All 7,324 files were searched for the 204 old wordings. Of these, 10 short ones, such as "is left open", still stand in other notes, in sentences that were read and kept. The rest are found only in the kept earlier text of a passage and in dated records of earlier changes.
- All files were also searched for check codes of the changed rows and files. None of the 344 stored codes in the whole-Bible list belongs to a changed row, so none needed renewing. The older records that name earlier bytes are given above.
- The script for the two calibration briefs was run in its old and new form. Each makes exactly its two files.
- The checks for the 31 books with changed passages: 211 before and 211 after. 38 pass in both, and the same 173 fail in both. These checks were made for a book while it is being divided, and they already failed for reasons that have nothing to do with this change. Two of the failing checks, both for 1 Samuel, have new error lines for the older review records of M8-1Sam-019 and M8-1Sam-173, which name the earlier text.
- The repository's own checks (`scripts/validate_all.py`): 135 before and 136 after. 131 passed before and 132 pass now. The one more is the new check. The same four fail in both, in a copy without git and without some record folders.
- The whole test suite: 236 test files before and 237 after. 190 passed before and 191 pass now. The one more is the new check's tests. The same 46 fail in both, in a copy without git and without generated data.
- An early draft also put the rule in `AI_FRONT_DOOR.md` and before the opening line of a YAML file. Two checks failed because of that, so the first file has a note beside it and the second carries the rule after its opening line.
- The list of changed files was checked against GitHub's rules for files that may not change alone. None of the changed files is one of them. The six files that were taken out are the same as on `main`, byte for byte.
- All these results, the full runs included, come from the final wording of this change.

## Known risks

- A helper who directly opens one of the files that have a note instead sees the rule only if the note is read too.
- `.ai/control/bible_wide_chunking_research_registry.yaml` still uses the label "court tales" in one question. Other records name its exact bytes, so it can't change by itself. The note beside it says to read "court accounts".
- The new check proves that the rule is there. It can't prove that a helper obeyed it.
- An instruction kept outside the watched folders is found only if someone adds it to the list.
- The messages sent to helpers in December 2026, and older versions of the instructions, are kept as they were and don't carry the rule.
- The wording check is not loosened and gets no exception. The rule itself avoids the words the check forbids, because the check does not allow them even in a rule against them.
- The new wordings were read in two rounds. All the readers were AI helpers. In each round the reader had not written the wordings. In the first round a second reader read 56 different wordings, each next to the old sentence and its passage. That reader accepted 35 as written, corrected 21, and proposed 49 further corrections of the same kind in other places. Another reader then read the finished list. The five notes named in that reader's findings were put right.
- In the second round we searched the live notes for words such as "open", "unresolved" and "undecided", and read all 612 sentences found. Of these, 500 stay as they are. They speak of our own division, rating, method or records, or of an honest difference in manuscripts, hard words or faithful readers, or they use the word in its everyday sense. The other 112 were changed. A different reader then checked 116 wordings, accepted 101 and corrected 15. Of those 15 faults, one was serious: the new note on Acts 13:48 said that a point was not discussed, although the same note discusses it. That reader also named three more wordings, which stand in 10 places, and these were put right too.
- After those two rounds we looked once more. We read 68 more sentences with similar wording and 71 places that speak of authorship, date, sources or critical theories, and then searched the notes for more of the same kind. We put right 8 notes with similar wording, in 15 places, and 12 notes that set a critical theory about date, author or meaning beside Scripture's own word, or left such a question without an answer, in 25 places. Where Scripture itself speaks to the point, these notes now give its word first. Where such a theory is still named, they say that it decides nothing, or that it is only reported and not relied on. The notes on two passages from the earlier rounds were also improved. A different reader then checked these last wordings, notes and public sentences, accepted 26 and corrected 9.
- Each look was a search for words. A sentence that says the same in other words may still have been missed.
- Older review records name the exact earlier text of M8-1Pet-018, M8-1Sam-019, M8-1Sam-173, M8-Acts-156, M8-Eccl-090, M8-Eccl-096, M8-Heb-064, M8-Joel-015, M8-Ps-543, M8-Ps-545, M8-Song-039 and Mark W9-015, and dated receipts and comparison lists name the earlier bytes of some of the changed files. They are kept, because they record what was reviewed, so their codes no longer match. Many older rows were already like that.

## Open questions

- None for this task.

## Next agent instruction

Merge this pull request once its checks pass.
