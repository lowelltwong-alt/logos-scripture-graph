# Task Handoff

## Task

- task_id: T994
- title: M8: a fixed list of plain labels for kinds of writing, and 108 doubtful labels changed
- phase: phase_4
- status: complete_pending_merge

## Agent

- agent_name: claude
- mode: build
- stage: final
- updated_at: 2027-01-02T16:20:25Z
- handoff_id: a123900680c189f6

## Files read

- The passage files of the 24 books, the whole-Bible list, the instruction files, the list of exceptions, the public wording record and the rules page.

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
- `.ai/handoffs/T994/handoff.md`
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
- `.ai/scratch/multi_model_bible_chunking/M8_fable/LEAN_BOOK_PROCESS.v1.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/METHOD_PROPOSER_BRIEF.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/ORCHESTRATION_PLAYBOOK.v7.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/RESUME_ADDENDUM_OW15_OW17.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/RESUME_PROMPT_CURRENT.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/SCRIPTURE_IS_TRUE_READ_FIRST.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/1Chr/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/1Kgs/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/2Cor/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/2Kgs/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/2Sam/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/2Thess/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Acts/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Dan/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Eccl/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Esth/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Exod/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Heb/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Hos/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Isa/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Job/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/John/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Josh/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Judg/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Lev/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Luke/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Mark/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Matt/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Neh/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Rev/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/checks/scripture_wording_places.json`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/receipts/scripture_labels_T994_2027-01-02.json`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/receipts/scripture_labels_T994_2027-01-02_LIST.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/campaign/HARDNESS_BATCH_BRIEF.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/campaign/SCRIPTURE_IS_TRUE_READ_FIRST.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/campaign/TOKEN_ECONOMY_HANDOFF_PROMPT.v1.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/campaign/disputes_tools/DISPUTES_FIX_BRIEF.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/campaign/disputes_tools/DISPUTES_WRITER_BRIEF.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/whole_bible_chunk_map.jsonl`
- `.ai/scratch/multi_model_bible_chunking/MARATHON_PLAYBOOK.md`
- `.ai/scratch/multi_model_bible_chunking/SCRIPTURE_IS_TRUE_READ_FIRST.md`
- `.ai/scratch/multi_model_bible_chunking/redteam/README.md`
- `.ai/tasks/T994.task.yaml`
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
- `data/candidate/source_catalog/master_download_list/CODEX_PROMPT.md`
- `data/candidate/source_catalog/master_download_list/GROK_PROMPT.md`
- `docs/bible-chunking-campaign/HARD_QUESTION_STANDARD.md`
- `docs/bible-chunking-campaign/PLAIN_LABELS.md`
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
- `scripts/validate_scripture_rule_on_instructions.py`

## Decisions made

- `docs/bible-chunking-campaign/PLAIN_LABELS.md` is new. It lists 32 plain labels, such as account, prophecy, miracle, psalm, parable and law. For each it gives the meaning and a verse. It also names words that need care, and passages on which faithful readers differ.
- 108 labels on 96 passages in 24 books are changed to plain ones. 38 of them used the word "story", one of them as "backstory". 36 of those stood on accounts of real events. The other two stood on what Jesus tells: the parable of the great supper, and the rich man and Lazarus, on which faithful readers differ whether it is a parable. The whole-Bible list repeats 49 of the 108 labels and is changed with them.
- The rule at the top of our working instructions has a new line on labels. It gives examples and points to the full list. The line before it named only 14 labels and no list. The new line stands in the rule's own file, in 58 instruction files and in 10 notes. Nothing else in those files changes.
- `scripts/validate_scripture_rule_on_instructions.py` now expects the new text of the rule. Nothing else in the check changes.
- Two places come off the list of exceptions for the wording check, because the label they allowed, on the words of the wise woman of Tekoa in 2 Samuel 14, is changed. 78 exceptions and 82 places of kept history remain.
- The public record gets entry SW-018 in `docs/bible-chunking-campaign/SCRIPTURE_WORDING_ISSUES.md`. It says what was wrong, which words not to use and what to write instead.
- No verse, division, confidence label or passage count changes. Five stored check codes are renewed, because they are made from the whole record of a passage, labels included.

## Validation run

- On a full copy of `main` as it stands after update T993 with this change: the rule check read 68 instruction files and notes and found no fault. Its own tests and the wording check's tests pass.
- The wording check on the same copy: no doubtful wording found outside the 160 listed places, and no listed place without its text. No phrase of seven words newly stands in ten or more notes of one book, in any of the 66 books.
- A separate script compared every passage record with its earlier text, field by field. Only the 108 labels differ, and the check code of five records. No verse range, division, confidence label or order changed. The whole-Bible list differs in 39 rows, and each new value is the same as in the passage file.
- In each of the 58 instruction files, the 10 notes and the rule's own file, only the text of the rule differs.
- The package was built twice, and both builds are the same byte for byte. Every file that is not in the list of changed files is the same as before.
- The checks for the 24 books with changed labels: 169 before and 169 after. 41 pass before and 41 pass now, and the same 128 fail in both. These checks were made for a book while it is being divided, and the ones that fail also failed before this change. The review check of seven books (1 Chronicles, 2 Samuel, Esther, Exodus, Judges, Leviticus and Nehemiah), which failed before, now also names eight older review records, because those records hold the check codes of the earlier labels.
- The repository's own checks (`scripts/validate_all.py`): 132 of 136 pass, the same as before. The same four fail, in a copy without git and without some record folders.
- The whole test suite: 191 of 237 test files pass, the same as before. The same 46 fail, in a copy without git and without generated data.
- The list of changed files was checked against GitHub's rules for files that may not change alone. None of the changed files is one of them.

## Known risks

- All labels were proposed by an AI model. A second model read every label change next to its passage. No person outside the project has read them.
- The passages were searched for labels that can cast doubt on Scripture. The 66 books were not searched for labels that are plain but missing from the list. Such labels may still stand.
- 18 of the 96 changed labels for the kind of writing don't use one of the 32 words on the list. A label counts as using a word of the list when that word, or its plural, stands anywhere in it; "prophetic" alone does not count. Those 18 labels describe what stands there, for example "opening words", "closing words" or "taunt". The other 12 changed labels are short names of a second kind, such as "closing_words", which the list does not cover.
- The labels on the new page are ours. They help to name what a passage is. They add nothing to Scripture.
- The older review records of M8-1Chr-048, M8-2Sam-136, M8-2Sam-139, M8-Esth-043, M8-Exod-078, M8-Judg-087, M8-Lev-140, M8-Matt-211, M8-Neh-033 and Mark W2-012 name the exact text that was reviewed, with the old label. They are kept, so their codes no longer match. Dated receipts also name the earlier bytes of some changed files, and a dated record of corrected check codes names two of the earlier codes.
- The dated completion receipts of Ecclesiastes and Revelation count some passages under the old unit labels. The planning notes of these two books still name them too. They are kept as they were.
- The wording check is not loosened and gets no exception. It does not look for the word "story", so a new label with that word must be caught by a reader.

## Open questions

- None for this task.

## Next agent instruction

Merge this pull request once its checks pass.
